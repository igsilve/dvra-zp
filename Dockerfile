FROM python:3.10-bookworm as builder

RUN pip install poetry==1.4.2
WORKDIR /app

COPY pyproject.toml poetry.lock ./
RUN poetry export -f requirements.txt --output requirements.txt --without-hashes


FROM python:3.10-slim-bookworm as runtime

# Install only what is needed to build/run; do NOT install vim or sudo
# (interactive/priv-escalation tools that enlarge the attack surface).
RUN apt-get update \
    && apt-get -y install --no-install-recommends libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
WORKDIR /app

# Run as a non-root least-privilege user; no passwordless sudo is granted.
RUN useradd -m app
RUN chown app .
USER app

# Container-level liveness signal for orchestrators.
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8091/healthcheck', timeout=3).status==200 else 1)" || exit 1
