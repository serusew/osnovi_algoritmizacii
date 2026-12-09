from django.shortcuts import get_object_or_404, redirect, render
from .forms import CourseForm
from .models import Course


def courses(request):
    return render(request, "courses.html", {"courses": Course.objects.order_by("id")})


def course_form(request, pk=None):
    course = get_object_or_404(Course, pk=pk) if pk is not None else None
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect("/courses/")
    else:
        form = CourseForm(instance=course)
    return render(request, "form.html", {"form": form})
