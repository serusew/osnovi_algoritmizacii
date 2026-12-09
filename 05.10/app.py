from flask import Flask, render_template

app = Flask(__name__)
battery = 68
systems = [
    {"name": "Двигатель", "value": 54, "unit": "°C", "status": "ok"},
    {"name": "Передатчик", "value": 78, "unit": "°C", "status": "warning"},
    {"name": "Процессор", "value": 94, "unit": "°C", "status": "critical"},
]


@app.get("/")
def index():
    return render_template("index.html", systems=systems, battery=battery)


if __name__ == "__main__":
    app.run()
