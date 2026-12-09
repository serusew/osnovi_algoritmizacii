from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", views.sign_in),
    path("club/", views.profile),
    path("", views.sign_in),
    path("logout/", views.sign_out),
]
