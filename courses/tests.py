from django.test import TestCase
from django.urls import reverse

from accounts.models import User

from .models import Course, Enrollment, Lesson


class CourseWorkflowTests(TestCase):
    def setUp(self):
        self.trainer = User.objects.create_user(
            username="trainer", password="ExamplePass!123", role=User.Role.TRAINER
        )
        self.employee = User.objects.create_user(username="learner", password="ExamplePass!123")
        self.course = Course.objects.create(
            title="Django Essentials",
            description="Learn Django.",
            category="Development",
            trainer=self.trainer,
            is_published=True,
        )
        self.lesson = Lesson.objects.create(
            course=self.course, title="Models", content="Model content", order=1
        )

    def test_enrollment_is_unique_and_progress_tracks_completed_lessons(self):
        self.client.force_login(self.employee)
        url = reverse("enroll", args=[self.course.pk])
        self.client.post(url)
        self.client.post(url)
        enrollment = Enrollment.objects.get(employee=self.employee, course=self.course)
        self.assertEqual(Enrollment.objects.filter(employee=self.employee, course=self.course).count(), 1)
        self.assertEqual(enrollment.progress_percent, 0)

        self.client.post(reverse("lesson_complete", args=[self.course.pk, self.lesson.pk]))
        enrollment.refresh_from_db()
        self.assertEqual(enrollment.progress_percent, 100)
        self.assertTrue(enrollment.is_complete)

    def test_course_with_no_lessons_has_safe_zero_progress(self):
        enrollment = Enrollment.objects.create(employee=self.employee, course=self.course)
        self.course.lessons.all().delete()
        self.assertEqual(enrollment.progress_percent, 0)
        self.assertFalse(enrollment.is_complete)

    def test_trainer_cannot_edit_another_trainers_course(self):
        other_trainer = User.objects.create_user(
            username="other", password="ExamplePass!123", role=User.Role.TRAINER
        )
        self.client.force_login(other_trainer)
        response = self.client.get(reverse("course_edit", args=[self.course.pk]))
        self.assertRedirects(response, reverse("course_list"))
