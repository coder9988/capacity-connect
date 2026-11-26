from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        TRAINER = "trainer", "Trainer"
        EMPLOYEE = "employee", "Employee"

    role = models.CharField(max_length=12, choices=Role.choices, default=Role.EMPLOYEE)
    department = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.get_full_name() or self.username
