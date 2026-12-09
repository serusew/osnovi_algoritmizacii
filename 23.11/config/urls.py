from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.books),
    path("books/", views.books),
    path("books/add/", views.book_create),
    path("login/", views.sign_in),
    path("profile/", views.profile),
]
