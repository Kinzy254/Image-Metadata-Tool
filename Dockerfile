# =====================================================================
# Multi-Stage Production Grade Dockerfile 
# Targets structural footprint compression and explicit attack surface reduction
# =====================================================================

FROM python:3.12-slim AS builder

WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Final Runtime Environment Stage Layer
FROM python:3.12-slim AS runner

WORKDIR /app

# Install ExifTool runtime systems alongside core computer vision X11 shared bindings
RUN apt-get update && apt-get install -y --no-install-recommends \
    exiftool \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /root/.local /root/.local
COPY . /app

ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1

EXForm entrypoints configuration profiles
EXPOSE 8000

# Execute service using high performance production workers worker architectures
CMD ["uvicorn", "image_metadata_tool.service:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
