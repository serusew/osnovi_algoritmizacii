from django.shortcuts import redirect, render
from .models import Genre, Movie


def movie_list(request):
    movies = Movie.objects.select_related("genre", "director")
    genre = request.GET.get("genre", "")
    if genre.isdecimal() and len(genre) < 19:
        movies = movies.filter(genre_id=int(genre))
    query = request.GET.get("q", "").strip()
    if query:
        movies = movies.filter(title__icontains=query)
    sort = request.GET.get("sort", "title")
    if sort not in ["title", "-year", "-rating"]:
        sort = "title"
    return render(request, "movies.html", {
        "movies": movies.order_by(sort, "id"), "genres": Genre.objects.order_by("name"),
        "selected_genre": genre, "sort": sort, "query": query,
    })


def add_item(request, form_class, heading):
    form = form_class(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("movie_list")
    return render(request, "add.html", {"form": form, "heading": heading})
