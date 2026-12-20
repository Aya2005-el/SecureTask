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
USER appuser
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "run:app"]
