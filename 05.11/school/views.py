from django.shortcuts import redirect, render
from .forms import BookForm
from .models import Book


def books(request):
    books = Book.objects.select_related("author").order_by("title")
    return render(request, "books.html", {"books": books})


def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/books/")
    else:
        form = BookForm()
    return render(request, "form.html", {"form": form})
