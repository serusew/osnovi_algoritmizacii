from django.contrib import admin
from django.urls import path
from school import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.courses),
    path("courses/", views.courses),
    path("courses/add/", views.course_form),
    path("courses/<int:pk>/edit/", views.course_form),
]
