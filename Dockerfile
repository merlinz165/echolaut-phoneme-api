# syntax=docker/dockerfile:1.20
FROM ghcr.io/astral-sh/uv:0.12.9@sha256:8b940d3a9d65bed080436972241af2e21c84b5e8c9193f7014ed71479ee795ff AS uv
FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016 AS koel-export
COPY --from=uv /uv /usr/local/bin/uv
RUN uv pip install --system torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu \
    && uv pip install --system transformers==4.57.3 onnx==1.19.1 onnxruntime==1.23.2
COPY scripts/export_koel.py /export_koel.py
RUN --mount=type=secret,id=hf_token,required=true python /export_koel.py

FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016 AS api
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
COPY . .
ENV ECHOLAUT_KOEL_MODEL=/models PYTHONDONTWRITEBYTECODE=1
USER 10001
EXPOSE 8000
CMD [".venv/bin/python", "-m", "uvicorn", "api:app", "--host", "0.0.0.0"]

FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016 AS german-runtime
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /build
COPY runtimes/german/pyproject.toml runtimes/german/uv.lock ./
ENV UV_PROJECT_ENVIRONMENT=/opt/german
RUN uv sync --frozen --no-dev --no-install-project --no-cache

FROM api AS multilingual
USER root
RUN apt-get update && apt-get install -y --no-install-recommends espeak-ng libsndfile1 && rm -r /var/lib/apt/lists/*
COPY --from=german-runtime /opt/german /opt/german
ENV ECHOLAUT_GERMAN_WAV2VEC2_PYTHON=/opt/german/bin/python OPENPRONOUNCE_PHONEME_MODEL=/wav2vec2
USER 10001

FROM api AS bundled
COPY --from=koel-export /opt/koel /models
