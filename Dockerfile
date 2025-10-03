# Билдер для зависимостей
FROM python:3.12-slim as builder

WORKDIR /app

# Устанавливаем poetry
RUN pip install --no-cache-dir poetry

# Копируем файлы зависимостей
COPY pyproject.toml poetry.lock* ./

# Устанавливаем prod-зависимости и генерируем requirements.txt
RUN poetry install --only=main --no-root && \
    poetry run pip freeze > requirements.txt

# Стадия для разработки
FROM python:3.12-slim as development

WORKDIR /app

# Копируем зависимости из билдера
COPY --from=builder /app/requirements.txt .

# Устанавливаем зависимости и poetry для разработки
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir poetry

# Копируем весь код и устанавливаем ВСЕ зависимости (включая dev)
COPY . .
RUN poetry install --no-root

CMD ["poetry", "run", "streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]

# Стадия для продакшена
FROM python:3.12-slim as production

WORKDIR /app

# Копируем зависимости из билдера
COPY --from=builder /app/requirements.txt .

# Устанавливаем только production зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем код приложения
COPY . .

# Создаем непривилегированного пользователя для безопасности
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

CMD ["streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]