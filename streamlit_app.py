"""Streamlit-вітрина для ДЗ 6 поверх логіки з lesson5_homework."""
from pathlib import Path
import sys

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app import config
from app.data_loader import load_grades
from app.exceptions import GradesAppError
from app.services import average_by_student, average_by_subject, overall_summary

st.set_page_config(page_title="Аналіз успішності учнів", layout="wide")

st.title("Аналіз успішності учнів")
st.info(
    "Оберіть учнів, предмети та мінімальний бал у бічній панелі — "
    "показники, таблиця й графік оновляться автоматично."
)

# Дозволяємо вказати шлях до CSV (за замовчуванням від Path(__file__))
data_path_input = st.sidebar.text_input(
    "Шлях до CSV-файлу",
    value=str(config.DATA_FILE),
    help="Для перевірки екрана помилки можна тимчасово вказати неіснуючий файл.",
)
csv_path = Path(data_path_input) if data_path_input.strip() else config.DATA_FILE

try:
    records, warnings = load_grades(csv_path)
    summary = overall_summary(records)
except GradesAppError as error:
    st.error(f"Помилка даних: {error}")
    st.stop()
except (OSError, ValueError) as error:
    st.error(f"Помилка завантаження або розрахунку: {error}")
    st.stop()

df = pd.DataFrame(records)

st.sidebar.header("Фільтри")
all_students = sorted(df["student"].unique().tolist())
all_subjects = sorted(df["subject"].unique().tolist())

selected_students = st.sidebar.multiselect(
    "Учні", options=all_students, default=all_students
)
selected_subjects = st.sidebar.multiselect(
    "Предмети", options=all_subjects, default=all_subjects
)
min_grade_filter = st.sidebar.slider(
    "Мінімальна оцінка",
    min_value=int(config.MIN_GRADE),
    max_value=int(config.MAX_GRADE),
    value=int(config.MIN_GRADE),
)

filtered_df = df[
    df["student"].isin(selected_students)
    & df["subject"].isin(selected_subjects)
    & (df["grade"] >= min_grade_filter)
].copy()

if warnings:
    with st.expander(f"Попередження валідації (пропущено рядків: {len(warnings)})"):
        for w in warnings:
            st.write(f"- {w}")

if filtered_df.empty:
    st.warning("За обраними фільтрами немає записів. Змініть умови в бічній панелі.")
    st.stop()

filtered_records = filtered_df.to_dict(orient="records")
filtered_summary = overall_summary(filtered_records)
by_student = average_by_student(filtered_records)
by_subject = average_by_subject(filtered_records)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Коректних записів", filtered_summary["count"])
c2.metric("Середній бал", f"{filtered_summary['overall_avg']:.2f}")
c3.metric("Мін / Макс", f"{filtered_summary['min_grade']} / {filtered_summary['max_grade']}")
c4.metric(
    "Лідер",
    str(filtered_summary["top_student"]),
    f"{filtered_summary['top_avg']:.2f}",
)

st.subheader("Таблиця оцінок")
st.dataframe(filtered_df, use_container_width=True, hide_index=True)

col_left, col_right = st.columns(2)
with col_left:
    st.subheader("Середній бал за учнями")
    st.bar_chart(pd.Series(by_student, name="Середній бал"))
with col_right:
    st.subheader("Середній бал за предметами")
    st.bar_chart(pd.Series(by_subject, name="Середній бал"))
