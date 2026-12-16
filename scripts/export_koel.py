"""Build the offline CPU bundle from the access-controlled upstream release."""
import json
from pathlib import Path
import shutil
import tempfile

import torch
from huggingface_hub import snapshot_download
from onnxruntime.quantization import QuantType, quantize_dynamic
from transformers import AutoModelForCTC, Wav2Vec2FeatureExtractor


MODEL = "KoelLabs/xlsr-english-01"
REVISION = "67d248e15989203d3538ae04e8d2cf44f5b3edad"
def export(work, output):
    output.mkdir()
    network = AutoModelForCTC.from_pretrained(work, local_files_only=True, attn_implementation="eager").eval()
    extractor = Wav2Vec2FeatureExtractor.from_pretrained(work, local_files_only=True)
    if extractor.sampling_rate != 16000:
        raise ValueError("Unexpected Koel feature extractor sampling rate")

    class Logits(torch.nn.Module):
        def __init__(self, model):
            super().__init__()
            self.model = model

        def forward(self, samples):
            return self.model(samples).logits

    raw = Path(work) / "model.onnx"
    with torch.inference_mode():
        torch.onnx.export(Logits(network).eval(), torch.zeros(1, 16000), raw,
                          input_names=["samples"], output_names=["logits"], opset_version=17,
                          dynamic_axes={"samples": {1: "samples"}, "logits": {1: "frames"}},
                          dynamo=False)
    quantize_dynamic(raw, output / "model.onnx", weight_type=QuantType.QInt8,
                     op_types_to_quantize=["MatMul", "Gemm"])
    shutil.copyfile(Path(work) / "vocab.json", output / "vocab.json")
    shutil.copyfile(Path(work) / "README.md", output / "MODEL_CARD.md")
    (output / "inference.json").write_text(json.dumps({
        "normalize": extractor.do_normalize, "blank": network.config.pad_token_id,
        "source": MODEL, "revision": REVISION,
    }))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as work:
        snapshot_download(MODEL, revision=REVISION, local_dir=work,
                          token=Path("/run/secrets/hf_token").read_text().strip(),
                          allow_patterns=["config.json", "model.safetensors", "preprocessor_config.json",
                                          "vocab.json", "README.md"])
        export(work, Path("/opt/koel"))
