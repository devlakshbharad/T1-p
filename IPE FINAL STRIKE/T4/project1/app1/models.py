from django.db import models


class Student(models.Model):
    C_name=models.CharField(max_length=100)
    C_code=models.IntegerField()
    Desc=models.TextField()
    Inst=models.CharField(max_length=100)
    duration=models.IntegerField()
    Credits=models.FloatField()

    def __str__(self):
        return models.C_name

# Create your models here.
