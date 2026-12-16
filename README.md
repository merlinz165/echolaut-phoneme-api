# EchoLaut Phoneme API

Run English Koel and German OpenPronounce on CPU. Use either independent CLI or the optional HTTP server. [AGPL-3.0](LICENSE) · [Notices](NOTICE.md) · [Dependency sources](DEPENDENCIES.md)

## German and multilingual use

Get [v0.2.0](https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.2.0) and verify the assets with `shasum -a 256 -c SHA256SUMS`. See [German instructions](GERMAN.md) for the CLI, model, attribution and build details.

```sh
tar -xf wav2vec2.tar
docker build --target multilingual -t phoneme-multilingual .
docker run --rm -p 127.0.0.1:8000:8000 -v "$PWD/wav2vec2:/wav2vec2:ro" phoneme-multilingual
```

Mount the English int8 directory at /models to enable both languages. GET /v1/languages lists installed bundles. POST /v1/de/phonemes accepts raw mono PCM16 WAV (16 kHz, 0.1–30 seconds) and a UTF-8 reference of up to 512 printable characters. Encode the reference as base64 in the X-Reference-Base64 header. Avoid logging request headers. Base64 provides no confidentiality. Use TLS outside localhost.

```sh
curl -f -H 'Content-Type: audio/wav' -H "X-Reference-Base64: $(base64 < "$REFERENCE_FILE" | tr -d '\r\n')" --data-binary "@$WAV" http://127.0.0.1:8000/v1/de/phonemes
```

## English

Use the current source checkout and the unchanged original.tar, int8.tar, dependencies.tar and SHA256SUMS from the [English release](https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.1.0). Verify these separately from the German assets. For Python 3.12 and uv, run the following from the source directory.

```sh
grep -E " (original.tar|int8.tar|dependencies.tar)$" SHA256SUMS | shasum -a 256 -c -
tar -xf int8.tar
export ECHOLAUT_KOEL_MODEL="$PWD/int8"
uv sync --frozen
uv run --frozen python core/worker.py koel_timed "$WAV"
uv run --frozen python -m uvicorn api:app --host 127.0.0.1
```

Use mono 16 kHz WAV. CLI mode `koel` returns strings and `koel_timed` returns pairs of IPA and seconds. Use trusted local files. For the original checkpoint, extract original.tar and point the CLI to original with torch 2.8.0 and transformers 4.57.3 installed (uv run --with torch==2.8.0 --with transformers==4.57.3). The HTTP server expects the ONNX bundle.

```sh
curl -f -H 'Content-Type: audio/wav' --data-binary "@$WAV" \
  'http://127.0.0.1:8000/v1/phonemes'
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

## Release

Run `uv run --frozen python -m unittest discover -s tests` and `uv run --frozen python scripts/package.py`. Use a new output directory dist/v0.2.0. Only explicitly listed source files, verified upstream program resources and pinned model files are packaged. Publish all four assets together. Provide prominent access to the matching release, including changes and dependencies, from every network client. The /source endpoint serves the program ZIP and API responses link to the full release.
