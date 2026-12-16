"""Optional HTTP interface for the offline command-line recognizer."""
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

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse

from core.alignment import align, ignored, koel_ipa

RELEASE = "https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.1.0"
ROOT = Path(__file__).resolve().parent
LIMIT = 16_000 * 2 * 30 + 4096
capacity = threading.BoundedSemaphore(1)
app = FastAPI(title="EchoLaut Phoneme API", version="0.1.0",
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
    path = os.getenv("ECHOLAUT_KOEL_MODEL")
    if not path or not all((Path(path) / f).is_file() for f in ("model.onnx", "inference.json", "vocab.json")):
        raise HTTPException(503, "ONNX bundle missing")
    return {"ready": True, "source": RELEASE, "program_zip": "/source"}


def recognize(data):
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
            result = subprocess.run([sys.executable, ROOT / "core/worker.py", "koel_timed", path],
                                    input="", capture_output=True, check=True, text=True, timeout=45)
            return json.loads(result.stdout)
        except (subprocess.SubprocessError, ValueError, OSError):
            raise HTTPException(503, "Inference unavailable") from None


@app.post("/v1/phonemes", openapi_extra={"requestBody": {"required": True, "content": {
    "audio/wav": {"schema": {"type": "string", "format": "binary"}}}}})
async def phonemes(request: Request, reference: str = ""):
    """Optional reference is a space-separated sequence of ARPAbet phones."""
    phones = reference.split()
    if len(phones) > 128 or any(p not in koel_ipa.values() for p in phones):
        raise HTTPException(422, "Expected up to 128 supported ARPAbet phones")
    if request.headers.get("content-type", "").split(";")[0] != "audio/wav":
        raise HTTPException(415, "Send audio/wav")
    health()
    if not capacity.acquire(blocking=False):
        raise HTTPException(429, "Worker busy")
    try:
        data = bytearray()
        async for chunk in request.stream():
            if len(data) + len(chunk) > LIMIT:
                raise HTTPException(413, "Audio too large")
            data.extend(chunk)
        tokens = await run_in_threadpool(recognize, data)
        events = [{"ipa": t, "time": sec, "arpabet": koel_ipa.get(t)}
                  for t, sec in tokens if t not in ignored]
        output = {"phonemes": events, "source": RELEASE, "program_zip": "/source"}
        if phones:
            slots, _ = align([[phones]], [p["arpabet"] or "?" for p in events])
            output["alignment"] = [
                {"phone": p, "indices": sorted(j for j in slots[0, i] if j is not None),
                 "may_be_deleted": None in slots[0, i]} for i, p in enumerate(phones)]
        return output
    finally:
        capacity.release()
