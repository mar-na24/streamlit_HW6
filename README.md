# Аналіз успішності учнів (`lesson5_homework` + Streamlit-вітрина)

Вебзастосунок для викладача або куратора, який відповідає на запитання: **«Яка поточна успішність учнів за предметами й хто має найвищий середній бал з урахуванням фільтрів?»**

## Як запустити

1. Встановити залежності:
   ```bash
   pip install -r requirements.txt
   ```
2. Консольний запуск (ДЗ 5):
   ```bash
   python main.py
   ```
3. Тести:
   ```bash
   python -m pytest -v > test_output.txt
   ```
4. Вебсторінка (ДЗ 6):
   ```bash
   streamlit run streamlit_app.py
   ```

## Онлайн-версія

Посилання на Streamlit Community Cloud: `https://apphw6git-ahbe5aw4zaghrtwygi6lqt.streamlit.app/`.

## Скриншоти

- `screen_main.png` — головний екран із метриками, таблицею та графіками
- `screen_error.png` — повідомлення про помилку (`st.error`) без traceback
