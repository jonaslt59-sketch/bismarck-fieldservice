FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml ./
RUN pip install -r <(pip freeze) >/dev/null 2>&1 || true
COPY app ./app
WORKDIR /app
RUN pip install --no-cache-dir fastapi uvicorn[standard] SQLAlchemy pydantic psycopg[binary] alembic redis python-dotenv numpy ortools >/dev/null 2>&1 || true
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
