# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run one pinned model offline in its own Python environment."""
import json
import os
import sys
import tempfile
import wave
from importlib.metadata import version


def wav2vec2(path, reference):
    if version("openpronounce") != "1.1.0":
        raise RuntimeError("The German phone decoder requires OpenPronounce 1.1.0")
    # Librosa initializes Numba's cache at import time, also in a read-only container.
    os.environ.setdefault("NUMBA_CACHE_DIR", os.path.join(tempfile.gettempdir(), "echolaut-german-numba"))
    import numpy as np
    import torch
    import openpronounce

    torch.set_num_threads(3)
    with wave.open(path, "rb") as wav:
        if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (16000, 1, 2):
            raise ValueError("Expected normalized mono 16 kHz PCM16 audio")
        audio = np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2").astype("float32") / 32768
    result = openpronounce.assess(audio, reference, lang="de", acoustic=False, transcription=False, prosody=False)
    return [
        {"index": w["position"], "word": w["word"], "expected": w["expected"],
         "actual": w["actual"], "missing": bool(w.get("missing"))}
        for w in result["differences"]["words"]
    ]


if __name__ == "__main__":
    def offline(event, args):
        if event in {"socket.connect", "socket.getaddrinfo", "urllib.Request"}:
            raise RuntimeError("German assessment requires locally installed model weights")

    sys.addaudithook(offline)
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1",
                      OPENPRONOUNCE_DEVICE="cpu")
    from contextlib import redirect_stdout

    mode, audio_path = sys.argv[1:]
    if mode != "wav2vec2":
        sys.exit("Expected wav2vec2")
    with redirect_stdout(sys.stderr):
        payload = wav2vec2(audio_path, sys.stdin.read())
    print(json.dumps(payload, allow_nan=False))
