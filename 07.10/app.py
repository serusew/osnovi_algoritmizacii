from datetime import datetime, timedelta
from flask import Flask, redirect, render_template
from flask_wtf.csrf import CSRFProtect
from models import Task, db
from forms import TaskForm

app = Flask(__name__)
app.config.update(SECRET_KEY="todo-local-demo", SQLALCHEMY_DATABASE_URI="sqlite:///tasks.db")
CSRFProtect(app)
db.init_app(app)
with app.app_context():
    db.create_all()


@app.get("/")
def index():
    now = datetime.now()
    sunday = now.date() + timedelta(days=6 - now.weekday())
    groups = {name: [] for name in ["Просроченные", "Сегодня", "На этой неделе", "Позже", "Выполненные"]}
    tasks = Task.query.order_by(Task.deadline).all()
    for task in tasks:
        if task.is_done:
            group = "Выполненные"
        elif task.deadline < now:
            group = "Просроченные"
        elif task.deadline.date() == now.date():
            group = "Сегодня"
        elif task.deadline.date() <= sunday:
            group = "На этой неделе"
        else:
            group = "Позже"
        groups[group].append(task)
    return render_template("index.html", groups=groups, total=len(tasks))


@app.route("/add", methods=["GET", "POST"])
@app.route("/edit/<int:number>", methods=["GET", "POST"])
def edit(number=None):
    task = db.get_or_404(Task, number) if number is not None else Task()
    form = TaskForm(obj=task)
    if form.validate_on_submit():
        form.populate_obj(task)
        db.session.add(task)
        db.session.commit()
        return redirect("/")
    return render_template("edit.html", form=form)


@app.post("/toggle/<int:number>")
def toggle(number):
    task = db.get_or_404(Task, number)
    task.is_done = not task.is_done
    db.session.commit()
    return redirect("/")


@app.post("/delete/<int:number>")
def delete(number):
    db.session.delete(db.get_or_404(Task, number))
    db.session.commit()
    return redirect("/")


if __name__ == "__main__":
    app.run()
