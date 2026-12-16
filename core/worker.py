"""One offline inference in the model's own Python environment."""
import json
import os
from pathlib import Path
import sys

def decode_koel(ids, vocab, blank, rate, timed):
    import numpy as np

    # The pinned XLSR convolution advances 320 samples per frame. Its
    # 400-sample receptive field puts the first frame center at sample 199.5.
    starts = np.flatnonzero(np.r_[True, ids[1:] != ids[:-1]])
    tokens = []
    for start, end in zip(starts, [*starts[1:], len(ids)], strict=True):
        token = ids[start]
        if token != blank:
            midpoint = ((start + end - 1) * 160 + 199.5) / rate
            tokens.append((vocab[token], midpoint) if timed else vocab[token])
    return tokens


def koel_onnx(path, weights, timed=False):
    import numpy as np
    import onnxruntime as ort
    import soundfile

    wave, rate = soundfile.read(path, dtype="float32")
    if rate != 16000 or wave.ndim != 1:
        raise ValueError("Expected normalized mono 16 kHz audio")
    config = json.loads((weights / "inference.json").read_text())
    if config["normalize"]:
        wave = (wave - wave.mean()) / np.sqrt(wave.var() + 1e-7)
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    options.enable_cpu_mem_arena = False
    options.add_session_config_entry("session.disable_prepacking", "1")
    session = ort.InferenceSession(str(weights / "model.onnx"), sess_options=options,
                                   providers=["CPUExecutionProvider"])
    logits, = session.run(["logits"], {"samples": wave[None, :]})
    ids = logits[0].argmax(axis=-1)
    vocab = {i: token for token, i in json.loads((weights / "vocab.json").read_text()).items()}
    return decode_koel(ids, vocab, config["blank"], rate, timed)


def koel(path, timed=False):
    weights = Path(os.environ["ECHOLAUT_KOEL_MODEL"])
    if (weights / "model.onnx").is_file():
        return koel_onnx(path, weights, timed)

    import soundfile
    import torch
    from transformers import AutoModelForCTC, Wav2Vec2FeatureExtractor

    torch.set_num_threads(3)
    model = AutoModelForCTC.from_pretrained(weights, local_files_only=True).eval()
    extractor = Wav2Vec2FeatureExtractor.from_pretrained(weights, local_files_only=True)
    vocab = {i: token for token, i in json.loads((weights / "vocab.json").read_text()).items()}
    wave, rate = soundfile.read(path, dtype="float32")
    if rate != 16000 or wave.ndim != 1:
        raise ValueError("Expected normalized mono 16 kHz audio")
    with torch.inference_mode():
        logits = model(**extractor(wave, sampling_rate=rate, return_tensors="pt")).logits
    ids = logits[0].argmax(dim=-1).numpy()
    return decode_koel(ids, vocab, model.config.pad_token_id, rate, timed)


if __name__ == "__main__":
    def offline(event, args):
        if event in {"socket.connect", "socket.getaddrinfo"}:
            raise RuntimeError("English scoring requires locally installed model weights")

    sys.addaudithook(offline)
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    mode, audio_path = sys.argv[1:]
    if mode not in ("koel", "koel_timed"):
        sys.exit("Expected koel or koel_timed")
    result = koel(audio_path, timed=mode == "koel_timed")
    print(json.dumps(result, allow_nan=False))
