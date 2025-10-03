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

# Переменные для разработки
ENV STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    PYTHONUNBUFFERED=1 \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false \
    STREAMLIT_SERVER_RUN_ON_SAVE=true \
    APP_ENTRYPOINT=main.py

WORKDIR /app

# Копируем зависимости из билдера
COPY --from=builder /app/requirements.txt .

# Устанавливаем зависимости и poetry для разработки
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir poetry

# Копируем весь код и устанавливаем ВСЕ зависимости (включая dev)
COPY . .
RUN poetry install --no-root

CMD ["sh", "-c", "poetry run streamlit run ${APP_ENTRYPOINT} --server.port=${STREAMLIT_SERVER_PORT} --server.address=${STREAMLIT_SERVER_ADDRESS}"]






# Стадия для продакшена
FROM python:3.12-slim as production

# Переменные для продакшена
ENV STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    PYTHONUNBUFFERED=1 \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false \
    APP_ENTRYPOINT=main.py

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

CMD ["sh", "-c", "streamlit run ${APP_ENTRYPOINT} --server.port=${STREAMLIT_SERVER_PORT} --server.address=${STREAMLIT_SERVER_ADDRESS}"]