from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import FloatField, IntegerField
from wtforms.validators import InputRequired, NumberRange

app = Flask(__name__)
app.config["SECRET_KEY"] = "bmi-local-homework"


class BodyForm(FlaskForm):
    weight = FloatField("Вес (кг)", validators=[
        InputRequired("Введите вес."), NumberRange(20, 300, message="Допустимо от 20 до 300 кг.")])
    height = IntegerField("Рост (см)", validators=[
        InputRequired("Введите рост."), NumberRange(100, 250, message="Допустимо от 100 до 250 см.")])
    age = IntegerField("Возраст", validators=[
        InputRequired("Введите возраст."), NumberRange(1, 120, message="Допустимо от 1 до 120 лет.")])


@app.route("/", methods=["GET", "POST"])
def index():
    form = BodyForm()
    if form.validate_on_submit():
        bmi = form.weight.data / (form.height.data / 100) ** 2
        if bmi < 18.5:
            category = "Недовес"
        elif bmi < 25:
            category = "Норма"
        elif bmi <= 30:
            category = "Избыток"
        else:
            category = "Ожирение"
        return render_template("result.html", bmi=bmi, category=category)
    return render_template("index.html", form=form)


if __name__ == "__main__":
    app.run()
