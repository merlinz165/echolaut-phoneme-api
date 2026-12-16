"""Build release archives offline from staged files. Never push or upload."""
import hashlib
import json
from pathlib import Path
import tarfile
from zipfile import ZipFile, ZIP_DEFLATED

if __package__:
    from .dependencies import bundle
else:
    from dependencies import bundle

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("api.py core/worker.py core/alignment.py DEPENDENCIES.md scripts/dependencies.py scripts/package.py scripts/export_koel.py "
           "tests/test_core.py LICENSE README.md NOTICE.md MODEL_CARD.md Dockerfile .dockerignore "
           ".gitignore pyproject.toml uv.lock").split()


def source_zip(destination):
    with ZipFile(destination, "w", ZIP_DEFLATED) as z:
        for name in SOURCES:
            path = ROOT / name
            if path.resolve() != path:
                raise ValueError(name)
            z.write(path, name)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def package():
    dist = ROOT / "dist"
    original = dist / "original"
    converted = dist / "production"
    if digest(converted / "model.onnx") != "6b0d3ff2104c6eec4e58978007fd89093e7c246fc5a671174f2709b516de7803":
        raise ValueError("Expected the verified production model")
    if digest(converted / "inference.json") != "9868bf43248533f93c48331647c9565ad7440dd9714fed832ae08155238f051c":
        raise ValueError("Unexpected inference configuration")
    metadata = json.loads((converted / "inference.json").read_text())
    if metadata["revision"] != "67d248e15989203d3538ae04e8d2cf44f5b3edad" or metadata["source"] != "KoelLabs/xlsr-english-01":
        raise ValueError("Unexpected revision")
    if digest(original / "model.safetensors") != "b657c0cfec7f8eea35ed025d1ad7b3375e7f44ad748499371b7d0ae83ec8463c":
        raise ValueError("Unexpected checkpoint")
    for name in ("config.json", "preprocessor_config.json", "vocab.json", "special_tokens_map.json", "tokenizer_config.json"):
        if digest(original / name) != EXPECTED[name]:
            raise ValueError(name)
    if digest(converted / "vocab.json") != EXPECTED["vocab.json"]:
        raise ValueError("Vocabulary mismatch")
    for card in (original / "README.md", converted / "MODEL_CARD.md", ROOT / "MODEL_CARD.md"):
        if digest(card) != EXPECTED["README.md"]:
            raise ValueError("Original model card required")
    out = dist / "v0.1.0"
    out.mkdir()
    bundle(out / "dependencies.tar")
    source_zip(out / "source.zip")
    for folder, files in ((original, [*EXPECTED, "model.safetensors"]),
                          (converted, ["inference.json", "model.onnx", "vocab.json", "MODEL_CARD.md"])):
        label = "original" if folder == original else "int8"
        with tarfile.open(out / (label + ".tar"), "w", dereference=True) as tar:
            for path in [folder / f for f in files] + [ROOT / "LICENSE", ROOT / "NOTICE.md"]:
                if not path.is_file() or path.is_symlink():
                    raise ValueError(path.name)
                info = tar.gettarinfo(str(path), arcname=label + "/" + path.name)
                info.uid = info.gid = 0
                info.uname = info.gname = ""
                with path.open("rb") as f:
                    tar.addfile(info, f)
    hashes = [f"{digest(p)}  {p.name}\n" for p in sorted(out.iterdir())]
    (out / "SHA256SUMS").write_text("".join(hashes))


EXPECTED = {
    "README.md": "e0018148b4ab0408a2305c0e4f38cc7cdd27905e23ec8d4abb55aee81f2a0db9",
    "config.json": "f8f9f09906ec24db8061757c3fa9e3da855fc3cc27cded412ae79e51573fc79c",
    "preprocessor_config.json": "f724fdad65341e79bd9741888fe4e8ce1bb2e7b44fc8216c28c591afb1e202f4",
    "special_tokens_map.json": "f9562779623742b0cf29dd06839dae511dabd438459dcfb1e6f6314e0972a895",
    "tokenizer_config.json": "38f0a73a9109eaaf065dbbf656566dcd52a7594626e1a59e067187ca32d471dc",
    "vocab.json": "fd57eee7096d839f96cbbd51c402da09748996af3f6c45bfdab722e758301dd4",
}

if __name__ == "__main__":
    package()
