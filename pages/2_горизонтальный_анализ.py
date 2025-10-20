import streamlit as st
import pandas as pd
import openpyxl
from xlcalculator import ModelCompiler, Evaluator


def main():
    st.title("Таблица из Excel")

    file_path = "user_files/2-1.xlsx"

    try:
        # Загружаем файл с помощью openpyxl
        wb = openpyxl.load_workbook(file_path, data_only=False)  # data_only=False чтобы видеть формулы
        sheet = wb.active  # получаем активный лист

        # Собираем данные из диапазона A2:M16
        data = []
        for row in range(2, 17):  # строки 2-16
            row_data = []
            for col in range(1, 14):  # столбцы A-M (1-13)
                cell = sheet.cell(row=row, column=col)
                row_data.append(cell.value)
            data.append(row_data)

        # Создаем DataFrame
        columns = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M']
        df_original = pd.DataFrame(data, columns=columns)

        st.subheader("Исходные данные (без пересчета формул)")
        st.table(df_original)

        # Теперь пересчитываем формулы с помощью xlcalculator
        st.subheader("Данные с пересчитанными формулами")

        compiler = ModelCompiler()
        model = compiler.read_and_parse_archive(file_path)
        evaluator = Evaluator(model)

        sheet_name = wb.sheetnames[0]  # имя первого листа

        # Собираем данные с пересчитанными формулами
        data_calculated = []
        for row in range(2, 17):
            row_data = []
            for col in range(1, 14):
                col_letter = openpyxl.utils.get_column_letter(col)
                cell_ref = f"{sheet_name}!{col_letter}{row}"
                try:
                    value = evaluator.evaluate(cell_ref)
                    row_data.append(value)
                except:
                    # Если не удалось вычислить, берем исходное значение
                    cell = sheet.cell(row=row, column=col)
                    row_data.append(cell.value)
            data_calculated.append(row_data)
# TODO Добавить конвертацию данных перед вывод что бы уьрать варнинг

        # Преобразовать все данные в строки перед созданием DataFrame
        data_calculated_str = [[str(item) for item in row] for row in data_calculated]
        df_calculated = pd.DataFrame(data_calculated_str, columns=columns)
        st.dataframe(df_calculated)
    except Exception as e:
        st.error(f"Ошибка при загрузке файла: {e}")


if __name__ == "__main__":
    main()