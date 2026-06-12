from django.db import models

# Create your models here.


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    branch = models.CharField(max_length=50)
    age = models.IntegerField()
    student_class = models.CharField(max_length=50)

    #string representation of the student model
    def __str__(self):
        return self.name

        
