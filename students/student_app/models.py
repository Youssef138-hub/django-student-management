from django.contrib.auth.models import User
from django.db import models

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # lien vers User
    grade = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.user.username
