"""Collect pinned upstream runtime sources without installing or executing them."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
from pathlib import Path
import subprocess
import tarfile
import tomllib

ROOT = Path(__file__).resolve().parents[1]
ORT = "fab30a46491a40f5e4c968b80e8a59acbbb91b53"
NATIVE = {
    "flatbuffers": ("https://github.com/google/flatbuffers/archive/refs/tags/v25.12.19.tar.gz", "f81c3162b1046fe8b84b9a0dbdd383e24fdbcf88583b9cb6028f90d04d90696a"),
    "onnxruntime": (f"https://github.com/microsoft/onnxruntime/archive/{ORT}.tar.gz",
                    "b5e568e990dd07f9f8a48277baeded007db338156d0f2c6fc1e75de4340b0a68"),
    "libsndfile": ("https://github.com/libsndfile/libsndfile/archive/refs/tags/1.2.2.tar.gz",
                   "ffe12ef8add3eaca876f04087734e6e8e029350082f3251f565fa9da55b52121"),
}


def inventory():
    items = dict(NATIVE)
    for p in tomllib.loads((ROOT / "uv.lock").read_text())["package"]:
        if p["name"] == "echolaut-phoneme-api" or p["name"] in NATIVE:
            continue
        item = p["sdist"]
        items[p["name"]] = (item["url"], item["hash"].removeprefix("sha256:"))
    return items


def verify(item, download=False):
    url, expected = item
    dest = ROOT / "dist/deps" / url.split("/")[-1]
    if download and not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["curl", "-fsSL", "--retry", "2", "-o", dest, url], check=True)
    with dest.open("rb") as f:
        if file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"Source digest mismatch: {dest.name}")
    return dest


def bundle(path):
    with tarfile.open(path, "x") as archive:
        for name, spec in sorted(inventory().items()):
            src = verify(spec)
            info = tarfile.TarInfo(f"{name}/{src.name}")
            info.size = src.stat().st_size
            with src.open("rb") as f:
                archive.addfile(info, f)
        archive.add(ROOT / "DEPENDENCIES.md", "DEPENDENCIES.md", filter=anonymize)


def anonymize(info):
    info.uid = info.gid = 0
    info.uname = info.gname = ""
    return info


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda spec: verify(spec, True), inventory().values()))
