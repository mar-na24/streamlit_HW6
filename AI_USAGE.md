# AI_USAGE.md

- **Що запитувалося:** підключення сторінки `streamlit_app.py` до наявного пакета `app/` із `lesson5_homework.zip`, написання `pytest`-тестів та оновлення `README.md` / `requirements.txt`.
- **Як перевірено:** звірено реальні функції та винятки (`load_grades`, `parse_row`, `average_by_student`, `average_by_subject`, `overall_summary`, `DataFileError`, `InvalidRecordError`), виконано `pytest -v` (результат у `test_output.txt`). Залишається вручну перевірити `python main.py`, `streamlit run streamlit_app.py`, зробити `screen_main.png` і `screen_error.png` та задеплоїти на Streamlit Community Cloud.
