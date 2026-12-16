# German phoneme recognition · v0.2.0

## Sources, attribution and changes

On 2026-12-16 EchoLaut separated the German OpenPronounce invocation from the private scorer, retained the audio conversion and five output fields, and added a standalone CLI, general IPA helpers and an optional HTTP interface. The source of this component is available under GNU AGPL version 3 (see LICENSE). The adapter also permits later versions as marked. This program emits phoneme observations. It does not evaluate a learner's overall proficiency.

- [OpenPronounce 1.1.0](https://github.com/OpenPronounce/OpenPronounce/tree/d6bf737ad4d8be71beb660b7a2dc71e5c3d4a0da), copyright 2025–2026 Jean-François Lépine, AGPL-3.0-or-later. The openpronounce-source.tar aggregate retains all 31 unmodified installed source and resource files, build metadata, README, LICENSE, historical license and NOTICE from the [PyPI source distribution](https://pypi.org/project/openpronounce/1.1.0/#files). The packaging change on 2026-12-16 omits tests and generated distribution metadata and adds this note. Its CMUdict material retains Carnegie Mellon University’s BSD-style license. See NOTICE for credits to Zhang et al. (speechocean762) and Conneau et al. (FLEURS), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The package contains derived language parameters, not the underlying recordings.
- [Meta Wav2Vec2 LV-60 eSpeak CV](https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft/tree/ae45363bf3413b374fecd9dc8bc1df0e24c3b7f4), Apache-2.0. The checkpoint, configurations, vocabulary and model card are unchanged. See APACHE-2.0.txt. No training or fine-tuning was performed.
- [eSpeak NG](https://sources.debian.org/src/espeak-ng/1.52.0%2Bdfsg-5/) 1.52.0+dfsg-5, GPL-3.0-or-later, runs as a separate executable. The environment also provides [libsndfile](https://sources.debian.org/src/libsndfile/) 1.2.2-2+deb13u1. Neither system package is redistributed here.

## Reproduce

Use Python 3.12. The reference environment is Linux x86-64, Python 3.12.14, CPU PyTorch 2.15.0 and Transformers 4.57.6. The separate lock under runtimes/german lists the 48 German runtime packages, versions, download locations and hashes. The HTTP server has its own environment. The German program needs no web server.

From the source root, install eSpeak NG and libsndfile in your runtime or use the multilingual Docker target. Extract wav2vec2.tar into the source root or fetch the identical five files with the verification script.

```sh
uv sync --project runtimes/german --frozen --python 3.12
uv run --frozen python scripts/german.py
export OPENPRONOUNCE_PHONEME_MODEL="$PWD/dist/wav2vec2"
export ECHOLAUT_GERMAN_WAV2VEC2_PYTHON="$PWD/runtimes/german/.venv/bin/python"
"$ECHOLAUT_GERMAN_WAV2VEC2_PYTHON" core/german/worker.py wav2vec2 "$WAV" < "$REFERENCE_FILE"
```

With the extracted archive instead, set OPENPRONOUNCE_PHONEME_MODEL to the extracted wav2vec2 directory. Use a trusted local model. To modify OpenPronounce, unpack openpronounce-source.tar, edit the source and install that directory with uv pip install --no-deps --python "$ECHOLAUT_GERMAN_WAV2VEC2_PYTHON" --reinstall ./openpronounce-1.1.0 after syncing. The CLI requires version 1.1.0.

Input is mono PCM16 WAV at 16 kHz plus UTF-8 reference text on stdin. The CLI prints JSON word records with zero-based index, word, expected and actual phone arrays and a missing flag. The API adds a normalized IPA comparison. This is independent of the application's downstream scoring rules.
