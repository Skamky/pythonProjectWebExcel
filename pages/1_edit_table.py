import streamlit as st
import openpyxl


def simple_green_cells_editor():
    """Простой редактор зеленых ячеек"""
    file_path = "user_files/2-1.xlsx"

    # Находим зеленые ячейки
    wb = openpyxl.load_workbook(file_path)
    ws = wb.active
    target_color = 'FF00FF00'
    green_cells = []

    for row in range(3, 9):
        for col in ['C', 'D', 'E']:
            cell = ws[f'{col}{row}']
            if (cell.fill and cell.fill.fgColor and
                    hasattr(cell.fill.fgColor, 'rgb') and
                    str(cell.fill.fgColor.rgb) == target_color):
                green_cells.append({
                    'address': f'{col}{row}',
                    'value': cell.value
                })

    wb.close()

    if not green_cells:
        st.info("Зеленые ячейки не найдены")
        return

    st.subheader("📝 Редактирование зеленых ячеек")

    # Создаем поля ввода для зеленых ячеек
    inputs = {}
    for cell in green_cells:
        inputs[cell['address']] = st.text_input(
            f"{cell['address']}:",
            value=str(cell['value'] or ''),
            key=f"input_{cell['address']}"
        )

    # Кнопка сохранения
    if st.button("💾 Сохранить изменения"):
        try:
            wb = openpyxl.load_workbook(file_path)
            ws = wb.active

            for address, value in inputs.items():
                ws[address] = value

            wb.save(file_path)
            wb.close()

            st.success("✅ Успешно сохранено!")

        except Exception as e:
            st.error(f"❌ Ошибка: {e}")


def main():
    st.title("Редактор зеленых ячеек")
    simple_green_cells_editor()


if __name__ == "__main__":
    main()