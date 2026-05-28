FROM python:3.11-slim

WORKDIR /app

# Instalar uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Copiar arquivos de dependência primeiro (cache do Docker)
COPY pyproject.toml .
COPY brasilagent/ brasilagent/

# Instalar dependências
RUN uv venv && uv pip install -e . && uv sync --no-dev

# Copiar resto do projeto
COPY app/ app/
COPY .env.example .env

EXPOSE 8501

CMD ["uv", "run", "streamlit", "run", "app/streamlit_app.py", \
     "--server.port=8501", "--server.address=0.0.0.0"]