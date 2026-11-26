from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from assessments.models import AnswerOption, Question, Quiz
from competencies.models import Competency, EmployeeCompetency
from courses.models import Course, Enrollment, Lesson


class PageRenderingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_user(
            username="admin", password="ExamplePass!123", role=User.Role.ADMIN
        )
        cls.trainer = User.objects.create_user(
            username="trainer", password="ExamplePass!123", role=User.Role.TRAINER
        )
        cls.employee = User.objects.create_user(username="employee", password="ExamplePass!123")
        cls.course = Course.objects.create(
            title="Getting started", description="A sample course.", category="Technology",
            trainer=cls.trainer, is_published=True,
        )
        cls.lesson = Lesson.objects.create(
            course=cls.course, title="First lesson", content="Lesson content.", order=1
        )
        Enrollment.objects.create(employee=cls.employee, course=cls.course)
        competency = Competency.objects.create(name="Problem solving", category="Professional")
        EmployeeCompetency.objects.create(employee=cls.employee, competency=competency)
        cls.quiz = Quiz.objects.create(course=cls.course, title="Knowledge check")
        question = Question.objects.create(quiz=cls.quiz, text="Ready?")
        AnswerOption.objects.create(question=question, text="Yes", is_correct=True)

    def test_role_pages_and_course_workspaces_render(self):
        self.client.force_login(self.admin)
        admin_urls = [
            reverse("dashboard"), reverse("user_list"), reverse("user_create"),
            reverse("course_list"), reverse("course_create"),
            reverse("course_detail", args=[self.course.pk]), reverse("resource_list"),
            reverse("resource_create"), reverse("competency_list"),
        ]
        for url in admin_urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

        self.client.force_login(self.trainer)
        trainer_urls = [
            reverse("dashboard"), reverse("course_detail", args=[self.course.pk]),
            reverse("course_edit", args=[self.course.pk]),
            reverse("lesson_create", args=[self.course.pk]),
            reverse("quiz_create", args=[self.course.pk]),
        ]
        for url in trainer_urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

        self.client.force_login(self.employee)
        employee_urls = [
            reverse("dashboard"), reverse("course_list"),
            reverse("course_detail", args=[self.course.pk]),
            reverse("my_courses"), reverse("learn_course", args=[self.course.pk]),
            reverse("quiz_detail", args=[self.quiz.pk]), reverse("quiz_history"),
            reverse("competency_list"), reverse("resource_list"),
        ]
        for url in employee_urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)
