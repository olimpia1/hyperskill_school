from django.urls import path

from .views import add_course, course_details, courses_list, teacher_details

app_name = "schedule"

urlpatterns = [
    path("main/", courses_list, name="courses_list"),
    path("course_details/<int:id>", course_details, name="course_details"),
    path("teacher_details/<int:id>", teacher_details, name="teacher_details"),
    path("add_course/", add_course, name="add_course"),
]
