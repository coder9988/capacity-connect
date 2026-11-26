from django.conf import settings
from django.db import models


class Course(models.Model):
    class Difficulty(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED = "advanced", "Advanced"

    title = models.CharField(max_length=180)
    description = models.TextField()
    category = models.CharField(max_length=100)
    trainer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="courses_taught",
        limit_choices_to={"role": "trainer"},
    )
    duration_hours = models.PositiveSmallIntegerField(default=1)
    difficulty = models.CharField(max_length=15, choices=Difficulty.choices, default=Difficulty.BEGINNER)
    thumbnail_url = models.URLField(blank=True)
    competencies = models.ManyToManyField("competencies.Competency", blank=True, related_name="courses")
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=180)
    description = models.CharField(max_length=250, blank=True)
    content = models.TextField()
    resource_url = models.URLField(blank=True)
    order = models.PositiveSmallIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]
        constraints = [
            models.UniqueConstraint(fields=["course", "order"], name="unique_lesson_order_per_course")
        ]

    def __str__(self):
        return f"{self.course}: {self.title}"


class Enrollment(models.Model):
    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="enrollments",
        limit_choices_to={"role": "employee"},
    )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed_lessons = models.ManyToManyField(Lesson, blank=True, related_name="completed_by")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["employee", "course"], name="unique_employee_course_enrollment")
        ]
        ordering = ["-enrolled_at"]

    @property
    def progress_percent(self):
        total = self.course.lessons.count()
        if not total:
            return 0
        return round(self.completed_lessons.count() * 100 / total)

    @property
    def is_complete(self):
        total = self.course.lessons.count()
        return total > 0 and self.completed_lessons.count() == total

    def __str__(self):
        return f"{self.employee} — {self.course}"
