from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Teacher, Student
from .forms import SearchForm, ApplicationForm, LoginForm


def courses_list(request):
    form = SearchForm(request.GET or None)

    if form.is_valid():
        q = form.cleaned_data.get("q")
        if q:
            courses = Course.objects.filter(title__icontains=q)
        else:
            courses = Course.objects.all()
    else:
        courses = Course.objects.all()

    return render(request, "schedule/main.html", {
        "form": form,
        "object_list": courses,
        "count": courses.count()
    })


def course_details(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, "schedule/course_details.html", {"course": course})


def teacher_details(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    return render(request, "schedule/teacher_details.html", {"teacher": teacher})


def add_course(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            Student.objects.create(
                name=form.cleaned_data["name"],
                surname=form.cleaned_data["surname"],
                age=form.cleaned_data["age"],
            )
            form = ApplicationForm()
    else:
        form = ApplicationForm()

    return render(request, "schedule/add_course.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect("/schedule/main/")
            else:
                form.add_error(None, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, "schedule/login.html", {"form": form})

def sign_up(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("schedule:courses_list")
    else:
        form = UserCreationForm()

    return render(request, "schedule/signup.html", {"form": form})
