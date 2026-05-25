# Reproducible environment: anyone with Docker gets the exact same setup,
# no "works on my machine" surprises.
FROM python:3.12-slim

WORKDIR /app

# Copy project metadata first so the dependency layer is cached and only
# rebuilds when pyproject.toml changes, not on every source edit.
COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir .

# The console script defined in pyproject.toml becomes the entry point, so
# `docker run --rm temp-converter 100 --from C --to F` just works.
ENTRYPOINT ["temp-converter"]
