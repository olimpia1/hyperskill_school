from django.db import models
from django.urls import reverse


# Create your models here.
class Teacher(models.Model):
    name = models.CharField(max_length=50)
    surname = models.CharField(max_length=50)
    age = models.IntegerField()
    about = models.TextField()

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("schedule:teacher_details", args=[self.id])


class Course(models.Model):
    title = models.CharField(max_length=255)
    info = models.CharField(max_length=255)
    duration_months = models.IntegerField()
    price = models.FloatField()
    teacher = models.ManyToManyField(Teacher)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("schedule:course_details", args=[self.id])


class Student(models.Model):
    name = models.CharField(max_length=50)
    surname = models.CharField(max_length=50)
    age = models.IntegerField()
    course = models.ManyToManyField(Course)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("schedule:add_course", args=[self.id])
