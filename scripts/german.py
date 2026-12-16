"""Reproduce the German release without copying test suites or local files."""
from hashlib import sha256, file_digest
from io import BytesIO
from pathlib import Path
import json
import shutil
import tarfile
import tomllib
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
REVISION = "ae45363bf3413b374fecd9dc8bc1df0e24c3b7f4"
REPO = "facebook/wav2vec2-lv-60-espeak-cv-ft"
PACKAGE = "d37a4dcbf4742b95d0944f7a1fe16b367edce88e51238e6de345a28012aa2c35"
MODEL = {
    "config.json": "4609fb49b7e1d28aecb2840da1926c40bd915bc6f1120a940afacf7159bbfb13",
    "vocab.json": "d732ab2456c0c017930001dc9af0b41b3b93d25b2eb9740bf9d925508d7d87d0",
    "pytorch_model.bin": "3173bde9e9ce490fa0f989e413c42f25bc1820c020adc1e6b9b87025b3cfcc5e",
    "README.md": "81a55816a87034bcf0828d6181fa88abad32a0cbfcebc2ebc8b336664b69ba60",
    "preprocessor_config.json": "a2254a5b58f72cd4de3632f8eee64f3f098b7c1402128d2f419e7d00ae13e335"
}


def verified(path, url, expected):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=120) as src, path.open("xb") as dst:
            shutil.copyfileobj(src, dst)
    with path.open("rb") as f:
        if path.is_symlink() or file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"Digest mismatch: {path.name}")
    return path


def checkpoint():
    for name, digest in MODEL.items():
        verified(ROOT / "dist/wav2vec2" / name,
                 f"https://huggingface.co/{REPO}/resolve/{REVISION}/{name}", digest)


def add_bytes(archive, name, data):
    entry = tarfile.TarInfo(name)
    entry.size = len(data)
    archive.addfile(entry, BytesIO(data))


def openpronounce(out):
    packages = tomllib.loads((ROOT / "runtimes/german/uv.lock").read_text())["package"]
    spec = next(p for p in packages if p["name"] == "openpronounce")["sdist"]
    path = verified(ROOT / "dist/openpronounce-1.1.0.tar.gz", spec["url"], spec["hash"][7:])
    files = {}
    keep = {"LICENSE", "LICENSE-MIT-0.x", "NOTICE", "README.md", "pyproject.toml", "setup.cfg"}
    with tarfile.open(path) as src:
        for entry in src:
            if not entry.isfile():
                continue
            name = entry.name.split("/", 1)[1]
            if name in keep or name.startswith("openpronounce/"):
                files[name] = src.extractfile(entry).read()
    hashes = {k: sha256(v).hexdigest() for k, v in files.items() if k.startswith("openpronounce/")}
    if not keep.issubset(files) or sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest() != PACKAGE:
        raise ValueError("Unexpected upstream source contents")
    with tarfile.open(out / "openpronounce-source.tar", "x") as archive:
        for name, data in sorted(files.items()):
            add_bytes(archive, "openpronounce-1.1.0/" + name, data)
        add_bytes(archive, "openpronounce-1.1.0/PACKAGING.md", (ROOT / "GERMAN.md").read_bytes())


def german_assets(out):
    checkpoint()
    openpronounce(out)
    with tarfile.open(out / "wav2vec2.tar", "x") as archive:
        for name in MODEL:
            path = ROOT / "dist/wav2vec2" / name
            info = tarfile.TarInfo("wav2vec2/" + name)
            info.size = path.stat().st_size
            with path.open("rb") as f:
                archive.addfile(info, f)
        for name in ("APACHE-2.0.txt", "GERMAN.md"):
            add_bytes(archive, "wav2vec2/" + name, (ROOT / name).read_bytes())


if __name__ == "__main__":
    checkpoint()
