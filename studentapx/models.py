from django.db import models

# Create your models here.
# Define a model StudentRecord in models.py with the following fields:
# student_id, full_name, course, year_level, date_registered.

class StudentRecord(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    year_level = models.PositiveSmallIntegerField()
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student_id