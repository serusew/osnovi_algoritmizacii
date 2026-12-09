# Калькулятор доставки

Для посылки весом 10 кг стандартная доставка стоит 600 ₽, с промокодом STUDENT — 540 ₽.

## Запуск в Windows

Откройте PowerShell в папке задания.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py runserver
```

Адрес приложения — http://127.0.0.1:8000/.
