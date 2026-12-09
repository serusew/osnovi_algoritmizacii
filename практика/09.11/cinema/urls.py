from django.urls import path
from . import views
from .forms import DirectorForm, GenreForm, MovieForm

urlpatterns = [
    path("", views.movie_list, name="movie_list"),
    path("movies/add/", views.add_item, {"form_class": MovieForm, "heading": "Добавить фильм"}),
    path("directors/add/", views.add_item, {"form_class": DirectorForm, "heading": "Добавить режиссёра"}),
    path("genres/add/", views.add_item, {"form_class": GenreForm, "heading": "Добавить жанр"}),
]
