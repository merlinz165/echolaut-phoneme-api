# EchoLaut Phoneme API · 0.2.0

Copyright 2026 EchoLaut contributors. Program licensed under the GNU Affero General Public License version 3. See LICENSE. Distributed without warranty to the extent allowed by law.

## Attribution and changes

Koel Labs published [XLSR English 01](https://huggingface.co/KoelLabs/xlsr-english-01/tree/67d248e15989203d3538ae04e8d2cf44f5b3edad) under AGPL-3.0. See the unmodified upstream model card, including authors, datasets and citation, in MODEL_CARD.md (README.md in original.tar). [Training research](https://github.com/KoelLabs/ML) and [base model](https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft) are maintained upstream. No training or fine-tuning was undertaken here.

EchoLaut's conversion pipeline (2026-12-03, production INT8 snapshot verified 2026-12-16) wraps the logits, exports ONNX opset 17 with dynamic sequence length and applies dynamic signed INT8 quantization to MatMul and Gemm. It preserves the vocabulary and records normalization, blank ID and revision. The original weights remain unchanged in original.tar. The derived bundle is offered under AGPL-3.0. Quantized inference can differ from floating-point inference.

On 2026-12-16 EchoLaut extracted the offline CLI, decoder, IPA mappings, minimum-cost alignment and conversion script from revision fb97e62697dce71f4787fa43bc61126dcfe5a17b. The CLI now accepts only Koel modes. Added an independent HTTP adapter, tests, packaging and documentation. No affiliation with or endorsement by Koel Labs is implied.

German support was added on 2026-12-16. See [German source and licensing](GERMAN.md) for the OpenPronounce adapter, Apache-licensed checkpoint and third-party notices.

## Source and redistribution

[Project](https://github.com/merlinz165/echolaut-phoneme-api) · [Release assets](https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.2.0). Obtain source.zip, openpronounce-source.tar, wav2vec2.tar and SHA256SUMS. The [English assets](https://github.com/merlinz165/echolaut-phoneme-api/releases/tag/v0.1.0) original.tar, int8.tar and dependencies.tar remain unchanged. The API also serves its program source at /source. Keep the license, attribution and change notices with copies. Mark further modifications and dates. Provide remote users prominent, no-charge access to the corresponding source of your running modified version. See LICENSE sections 1, 4–6, 10 and 13.

See [dependency inventory](DEPENDENCIES.md) for source links and versions. Dependencies retain their licenses. The runtime lock records package versions, hashes and source URLs where available. Key projects include [ONNX Runtime](https://github.com/microsoft/onnxruntime) (MIT), [NumPy](https://github.com/numpy/numpy) (BSD), [SoundFile](https://github.com/bastibe/python-soundfile) (BSD), [libsndfile](https://github.com/libsndfile/libsndfile) (LGPL), [FastAPI](https://github.com/fastapi/fastapi) (MIT) and [Uvicorn](https://github.com/encode/uvicorn) (BSD). The export stage uses [PyTorch](https://github.com/pytorch/pytorch), [Transformers](https://github.com/huggingface/transformers) and [ONNX](https://github.com/onnx/onnx). Review notices and source obligations for any binaries or libraries distributed with a build. Release archives do not include a container image.
