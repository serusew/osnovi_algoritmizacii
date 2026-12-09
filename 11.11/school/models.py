from django.db import models


class Course(models.Model):
    title = models.CharField("Название", max_length=100)
    description = models.TextField("Описание")
    seats = models.IntegerField("Количество мест")

    def __str__(self):
        return self.title
