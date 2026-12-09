from datetime import date, timedelta
from flask import Flask, render_template, request

app = Flask(__name__)
lessons = {"Пн": ["Математика", "Алгоритмизация"],
           "Вт": ["Информатика", "История"],
           "Ср": ["Английский язык", "Математика"],
           "Чт": ["Алгоритмизация", "Физкультура"],
           "Пт": ["Информатика", "Литература"]}


@app.get("/")
def index():
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    days = list(lessons)
    day = request.args.get("day", days[min(today.weekday(), 4)])
    if day not in lessons:
        day = days[0]
    lesson_date = monday + timedelta(days=days.index(day))
    return render_template("index.html", days=days, day=day,
                           date=lesson_date, lessons=lessons[day])


if __name__ == "__main__":
    app.run()
