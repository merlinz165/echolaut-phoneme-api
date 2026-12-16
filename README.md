# EchoLaut Phoneme API

Run Koel Labs XLSR English 01 on CPU. The offline CLI emits IPA tokens or token midpoints. The optional HTTP server aligns observations to an explicit ARPAbet sequence. There is no account, text dictionary or pronunciation score.

[AGPL-3.0](LICENSE) · [Model card](MODEL_CARD.md) · [Changes and source](NOTICE.md)

## Run with a release bundle

Download all five matching assets from [Releases](https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.1.0) into a clean directory. Verify before extracting. In the source checkout, use Python 3.12 and uv.

```sh
shasum -a 256 -c SHA256SUMS
tar -xf int8.tar
export ECHOLAUT_KOEL_MODEL="$PWD/int8"
uv sync --frozen
uv run --frozen python core/worker.py koel_timed example.wav
uv run --frozen python -m uvicorn api:app --host 127.0.0.1
```

Use mono 16 kHz WAV. CLI mode `koel` returns strings and `koel_timed` returns pairs of IPA and seconds. Use trusted local files. For the original checkpoint, extract original.tar and point the CLI to original with torch 2.8.0 and transformers 4.57.3 installed (uv run --with torch==2.8.0 --with transformers==4.57.3). The HTTP server expects the ONNX bundle.

```sh
curl -f -H 'Content-Type: audio/wav' --data-binary @example.wav \
  'http://127.0.0.1:8000/v1/phonemes?reference=HH%20AH%20L%20OW'
```

Send raw PCM16 WAV, 0.1–30 seconds. Omit reference for transcription only. Use up to 128 space-separated, unstressed ARPAbet phones from core/alignment.py. Time is the midpoint in seconds. Null ARPAbet means unmapped. Each alignment lists zero-based observation indices across all optimal paths. A possible deletion means an optimal path skips that reference phone. Avoid sensitive data in query strings.

See /docs, /health (bundle presence), /license, /model and /source. Each server process runs one inference at a time (429 when busy). Bind locally or add request timeouts and rate limits at an ingress. Keep source access public.

## Docker and offline conversion

```sh
docker build --target api -t phoneme-api .
docker run --rm -p 127.0.0.1:8000:8000 -v "$ECHOLAUT_KOEL_MODEL:/models:ro" phoneme-api
```

To rebuild entirely from the supplied checkpoint without a Hub token, extract original.tar and run from the project root with a fresh output directory name.

```sh
uv run --no-project --python 3.12 --with torch==2.8.0 --with transformers==4.57.3 \
  --with onnx==1.19.1 --with onnxruntime==1.23.2 python -c \
  'from pathlib import Path; from tempfile import TemporaryDirectory; import shutil; from scripts.export_koel import export
with TemporaryDirectory() as d:
    shutil.copytree("original", d, dirs_exist_ok=True)
    export(d, Path("rebuilt"))'
```

Alternatively build the bundled image with a Hugging Face account authorized for the model. Pass HF_TOKEN as a BuildKit secret using `docker build --target bundled --secret id=hf_token,env=HF_TOKEN -t phoneme-bundled .`. Never include the token in an image, archive or Git. Export and runtime ONNX Runtime versions intentionally differ. Hardware and library differences may affect binary hashes.

## Test and release

Run `uv run --frozen python -m unittest discover -s tests`. For a release, stage the seven upstream files in dist/original and the four export outputs in dist/production. Run `uv run --frozen python scripts/dependencies.py` and then `uv run --frozen python scripts/package.py` with no existing dist/v0.1.0. The packager pins the actual production snapshot. A different build requires a new release and reviewed hashes. Check inference against the running version and compare the deployed model digest. Publish all five assets together under an immutable version. Provide any additional covered dependency sources and local changes alongside them. Link that version prominently from every client exposing the service, including anonymous access. The /source ZIP covers this program only. It excludes weights, credentials, recordings and installed libraries.
