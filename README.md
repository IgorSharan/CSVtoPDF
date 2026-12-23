# CSVtoPDF 0.1.0
Учебный CLI: CSV → Jinja2 → HTML → Chromium → PDF.

Windows: установите Python 3.10+; запустите Install.cmd (нужен интернет), затем Start.cmd. PDF появится в output/report.pdf и откроется в стандартном просмотрщике. Для другого CSV: `venv\Scripts\python.exe main.py --csv other.csv`. Опция `--no-open` отключает открытие. CSV: UTF-8, запятая, заголовки product,price,qty; десятичная точка. Шаблон template.html можно редактировать отдельно. Денежные расчёты выполняются Decimal. Тестовые данные вымышлены.

Промпт — PROMPT.md; оффер — OFFER.md. Проект подготовлен в ChatGPT, не в Cursor; для выполнения требования курса можно воспроизвести промпт в Cursor.
