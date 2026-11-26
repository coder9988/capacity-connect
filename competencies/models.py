from django.conf import settings
from django.db import models


class Competency(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class EmployeeCompetency(models.Model):
    class Level(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED = "advanced", "Advanced"

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="competencies",
        limit_choices_to={"role": "employee"},
    )
    competency = models.ForeignKey(Competency, on_delete=models.CASCADE, related_name="employee_levels")
    level = models.CharField(max_length=15, choices=Level.choices, default=Level.BEGINNER)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["employee", "competency"], name="unique_employee_competency")
        ]
        ordering = ["competency__name"]

    def __str__(self):
        return f"{self.employee} — {self.competency}: {self.get_level_display()}"
