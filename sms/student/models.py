from django.db import models

# Create your models here.
class Course(models.Model):
    name = models.CharField(max_length=50)
    duration = models.IntegerField()
    def __str__(self):
        return f"course : {self.name}"
class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')
    def __str__(self):
        return f"student : {self.name}"