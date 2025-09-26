import streamlit as st
import pandas as pd
import numpy as np

# Настройка страницы
st.set_page_config(
    page_title="Excel Calculator App",
    page_icon="📊",
    layout="wide"
)

# Заголовок приложения
st.title("📊 Excel Calculator - Hello World!")
st.markdown("---")

# Боковая панель с настройками
with st.sidebar:
    st.header("⚙️ Настройки")
    user_name = st.text_input("Ваше имя", value="Пользователь")
    num_rows = st.slider("Количество строк", 1, 20, 5)
    num_cols = st.slider("Количество столбцов", 1, 10, 3)

# Основная область
col1, col2 = st.columns(2)

with col1:
    st.header(f"👋 Привет, {user_name}!")

    # Простая форма ввода
    with st.form("input_form"):
        st.subheader("📝 Ввод данных")
        input_value = st.number_input("Числовое значение", value=42.0)
        text_value = st.text_input("Текстовое значение", value="Пример текста")

        submitted = st.form_submit_button("Применить изменения")

        if submitted:
            st.success("✅ Данные успешно применены!")

with col2:
    st.header("📈 Пример таблицы")

    # Генерация демо-таблицы
    data = np.random.randn(num_rows, num_cols)
    df = pd.DataFrame(data, columns=[f"Колонка {i + 1}" for i in range(num_cols)])

    st.dataframe(df, use_container_width=True)

    # Простая визуализация
    if num_cols >= 2:
        st.line_chart(df.iloc[:, :2])

# Раздел для будущего Excel-функционала
st.markdown("---")
st.header("🔮 Будущий функционал Excel-калькулятора")

with st.expander("📋 Планируемые возможности"):
    st.markdown("""
    - ✅ Загрузка Excel файлов
    - ✅ Ввод данных в определенные ячейки
    - ✅ Пересчет формул между страницами
    - ✅ Отображение результатов вычислений
    - ✅ Сохранение пользовательских файлов
    """)

# Информация о сессии
with st.expander("ℹ️ Информация о приложении"):
    st.write(f"**Имя пользователя:** {user_name}")
    st.write(f"**Размер таблицы:** {num_rows} × {num_cols}")
    st.write(f"**Введенное число:** {input_value}")
    st.write(f"**Введенный текст:** {text_value}")

# Футер
st.markdown("---")
st.markdown("🎯 *Это демо-приложение для тестирования Streamlit*")