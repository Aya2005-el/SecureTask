FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
RUN useradd --system --uid 10001 appuser \
    && mkdir /data && chown appuser /data
WORKDIR /app
COPY --from=builder /install /usr/local
COPY app/ app/
COPY run.py .
ENV DATABASE_PATH=/data/securetask.db
USER 10001
EXPOSE 5000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/login', timeout=3)"]
CMD ["gunicorn", "-b", "0.0.0.0:5000", "run:app"]
