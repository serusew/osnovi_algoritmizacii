from django import forms
from .models import Director, Genre, Movie


class DirectorForm(forms.ModelForm):
    class Meta:
        model = Director
        fields = ["name", "country"]


class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = ["name"]


class MovieForm(forms.ModelForm):
    rating = forms.IntegerField(label="Рейтинг (0–10)", min_value=0, max_value=10)

    class Meta:
        model = Movie
        fields = ["title", "year", "director", "genre", "rating", "duration_minutes"]
