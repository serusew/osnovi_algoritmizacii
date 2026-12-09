# Мини-библиотека

В папке задания выполните команды (Python 3.12):

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata authors
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ в браузере.

В комплекте три автора. Новых можно добавить в /admin/ после команды python manage.py createsuperuser.
