# Список задач

В папке задания выполните команды (Python 3.12):

```powershell
python -m pip install -r requirements.txt
python -m uvicorn main:app
```

Откройте http://127.0.0.1:8000/docs в браузере.

В POST /tasks передайте JSON с полем title. GET /tasks покажет список до перезапуска сервера.
