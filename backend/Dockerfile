FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml pdm.lock ./

RUN pip install --no-cache-dir pdm && \
    pdm install --prod --no-lock --no-self

COPY src ./src
COPY README.md ./

RUN pdm install --prod --no-self

ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["pdm", "run", "python", "-m", "user_backend"]


