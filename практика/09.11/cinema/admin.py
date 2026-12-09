from django.contrib import admin
from .models import Director, Genre, Movie

admin.site.register(Director)
admin.site.register(Genre)


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ["title", "year", "director", "genre", "rating"]
    list_filter = ["genre"]
    search_fields = ["title", "director__name"]
