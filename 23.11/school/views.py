from django.shortcuts import redirect, render
from .forms import BookForm
from .models import Book
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm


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


def sign_in(request):
    form = AuthenticationForm(request, data=request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("/profile/")
    return render(request, "login.html", {"form": form})


@login_required
def profile(request):
    return render(request, "profile.html")
