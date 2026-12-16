"""Build release archives from pinned inputs. Never push or upload."""
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

if __package__:
    from .german import german_assets
else:
    from german import german_assets

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("api.py core/worker.py core/alignment.py DEPENDENCIES.md scripts/dependencies.py scripts/german.py scripts/package.py scripts/export_koel.py "
           "core/german/worker.py core/german/alignment.py GERMAN.md APACHE-2.0.txt "
           "runtimes/german/pyproject.toml runtimes/german/uv.lock tests/test_core.py LICENSE README.md NOTICE.md MODEL_CARD.md Dockerfile .dockerignore "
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
    out = dist / "v0.2.0"
    out.mkdir(parents=True)
    german_assets(out)
    source_zip(out / "source.zip")
    hashes = [f"{digest(p)}  {p.name}\n" for p in sorted(out.iterdir())]
    (out / "SHA256SUMS").write_text("".join(hashes))


if __name__ == "__main__":
    package()
