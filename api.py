"""Optional HTTP interface for the offline command-line recognizer."""
import base64
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import wave
from scripts.package import source_zip

from fastapi import FastAPI, Header, HTTPException, Request, Response
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse

from core.german.alignment import matching_word_ipa
from core.alignment import align, ignored, koel_ipa

RELEASE = "https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.2.0"
ROOT = Path(__file__).resolve().parent
LIMIT = 16_000 * 2 * 30 + 4096
capacity = threading.BoundedSemaphore(1)
app = FastAPI(title="EchoLaut Phoneme API", version="0.2.0",
              description=f"[Source, weights and dependencies]({RELEASE}) · [Program ZIP](/source) · [AGPL-3.0](/license) · [Model information](/model)")


@app.get("/license")
def license_text():
    return FileResponse(ROOT / "LICENSE", media_type="text/plain")


@app.get("/model")
def model():
    return FileResponse(ROOT / "NOTICE.md", media_type="text/plain")


@app.get("/source")
def source():
    data = io.BytesIO()
    source_zip(data)
    return Response(data.getvalue(), media_type="application/zip", headers={
        "Content-Disposition": 'attachment; filename="echolaut-phoneme-api.zip"'})


@app.get("/health")
def health():
    languages = available()
    if not languages:
        raise HTTPException(503, "No model installed")
    return {"ready": True, "languages": languages, "source": RELEASE, "program_zip": "/source"}


def available():
    languages = []
    path = os.getenv("ECHOLAUT_KOEL_MODEL")
    if path and all((Path(path) / f).is_file() for f in ("model.onnx", "inference.json", "vocab.json")):
        languages.append("en")
    path = os.getenv("OPENPRONOUNCE_PHONEME_MODEL")
    python = os.getenv("ECHOLAUT_GERMAN_WAV2VEC2_PYTHON", "")
    if path and os.access(python, os.X_OK) and all(
        (Path(path) / f).is_file() for f in ("pytorch_model.bin", "config.json", "preprocessor_config.json", "vocab.json")
    ):
        languages.append("de")
    return languages


@app.get("/v1/languages")
def languages():
    return {"languages": available(), "source": RELEASE}


def recognize(data, german_text=None):
    try:
        with wave.open(io.BytesIO(data)) as wav:
            n = wav.getnframes()
            if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (16000, 1, 2):
                raise ValueError
            if not 1600 <= n <= 480000 or len(wav.readframes(n)) != n * 2:
                raise ValueError
    except (wave.Error, EOFError, ValueError):
        raise HTTPException(422, "Expected 0.1–30 s mono 16 kHz PCM16 WAV") from None
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "audio.wav"
        path.write_bytes(data)
        try:
            command = [sys.executable, ROOT / "core/worker.py", "koel_timed", path]
            if german_text is not None:
                command = [os.environ["ECHOLAUT_GERMAN_WAV2VEC2_PYTHON"],
                           ROOT / "core/german/worker.py", "wav2vec2", path]
            result = subprocess.run(command, input=german_text or "", capture_output=True,
                                    check=True, text=True, timeout=90 if german_text else 45)
            return json.loads(result.stdout)
        except (subprocess.SubprocessError, ValueError, OSError):
            raise HTTPException(503, "Inference unavailable") from None


WAV = {"requestBody": {"required": True, "content": {
    "audio/wav": {"schema": {"type": "string", "format": "binary"}}}}}


async def infer(request, language, text=None):
    if request.headers.get("content-type", "").split(";")[0] != "audio/wav":
        raise HTTPException(415, "Send audio/wav")
    if language not in available():
        raise HTTPException(503, "Language unavailable")
    if not capacity.acquire(blocking=False):
        raise HTTPException(429, "Worker busy")
    try:
        data = bytearray()
        async for chunk in request.stream():
            if len(data) + len(chunk) > LIMIT:
                raise HTTPException(413, "Audio too large")
            data.extend(chunk)
        return await run_in_threadpool(recognize, data, text)
    finally:
        capacity.release()


@app.post("/v1/de/phonemes", openapi_extra=WAV)
async def german(request: Request, x_reference_base64: str = Header(default="")):
    """Pass the UTF-8 reference in a base64 header to keep it out of query logs."""
    try:
        text = base64.b64decode(x_reference_base64, validate=True).decode().strip()
    except (ValueError, UnicodeError):
        raise HTTPException(422, "Invalid reference encoding") from None
    if not text or len(text) > 512 or not text.isprintable() or text.startswith("-"):
        raise HTTPException(422, "Expected a short German reference")
    words = await infer(request, "de", text)
    for word in words:
        word["matches"] = not word["missing"] and matching_word_ipa(
            "".join(word["expected"]), "".join(word["actual"]))
    return {"words": words, "source": RELEASE, "program_zip": "/source"}


@app.post("/v1/phonemes", openapi_extra=WAV)
async def phonemes(request: Request, reference: str = ""):
    """Optional reference is a space-separated sequence of ARPAbet phones."""
    phones = reference.split()
    if len(phones) > 128 or any(p not in koel_ipa.values() for p in phones):
        raise HTTPException(422, "Expected up to 128 supported ARPAbet phones")
    tokens = await infer(request, "en")
    events = [{"ipa": t, "time": sec, "arpabet": koel_ipa.get(t)}
              for t, sec in tokens if t not in ignored]
    output = {"phonemes": events, "source": RELEASE, "program_zip": "/source"}
    if phones:
        slots, _ = align([[phones]], [p["arpabet"] or "?" for p in events])
        output["alignment"] = [
            {"phone": p, "indices": sorted(j for j in slots[0, i] if j is not None),
             "may_be_deleted": None in slots[0, i]} for i, p in enumerate(phones)]
    return output
