FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
RUN pip install --no-cache-dir uv pip && pip install --no-cache-dir .
COPY src ./src
COPY config.example.toml .
CMD ["sentinel-ir", "run-engine", "--config", "config.example.toml"]
