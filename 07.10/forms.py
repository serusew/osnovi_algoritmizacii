from datetime import datetime
from flask_wtf import FlaskForm
from wtforms import DateTimeLocalField, SelectField, StringField, TextAreaField
from wtforms.validators import DataRequired, Length, ValidationError


class TaskForm(FlaskForm):
    title = StringField("Название", validators=[DataRequired("Введите название."), Length(max=200)])
    description = TextAreaField("Описание")
    deadline = DateTimeLocalField("Срок", format="%Y-%m-%dT%H:%M",
                                  validators=[DataRequired("Введите дату и время.")])
    priority = SelectField("Приоритет", default="medium", choices=[
        ("low", "Низкий"), ("medium", "Средний"), ("high", "Высокий")
    ])

    def validate_deadline(self, field):
        if field.data < datetime.now():
            raise ValidationError("Срок уже прошёл.")
