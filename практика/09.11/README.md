# Кинотека

В базе уже есть примеры фильмов. Чтобы внести новый фильм, сначала добавьте его режиссёра и жанр, затем выберите их в форме фильма.

## Запуск в Windows

Откройте PowerShell в папке задания.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py runserver
```

Адрес приложения — http://127.0.0.1:8000/.

Для входа в /admin/ создайте администратора командой `.\.venv\Scripts\python manage.py createsuperuser`.
