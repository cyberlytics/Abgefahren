FROM python:3.12-slim   

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /abgefahren-backend

COPY pyproject.toml uv.lock README.md ./

COPY /src ./src/

RUN uv pip install --system --no-cache .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]