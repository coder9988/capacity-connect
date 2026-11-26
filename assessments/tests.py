from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from courses.models import Course, Enrollment

from .models import AnswerOption, Question, Quiz, QuizAttempt


class AssessmentWorkflowTests(TestCase):
    def setUp(self):
        self.trainer = User.objects.create_user(
            username="trainer", password="ExamplePass!123", role=User.Role.TRAINER
        )
        self.employee = User.objects.create_user(username="learner", password="ExamplePass!123")
        self.other_employee = User.objects.create_user(username="outsider", password="ExamplePass!123")
        self.course = Course.objects.create(
            title="Foundations", description="Basics.", category="Learning",
            trainer=self.trainer, is_published=True,
        )
        self.enrollment = Enrollment.objects.create(employee=self.employee, course=self.course)
        self.quiz = Quiz.objects.create(course=self.course, title="Quick check", pass_mark=50)
        self.question = Question.objects.create(quiz=self.quiz, text="Correct answer?", order=1)
        self.correct = AnswerOption.objects.create(question=self.question, text="Yes", is_correct=True)
        self.incorrect = AnswerOption.objects.create(question=self.question, text="No", is_correct=False)

    def test_score_is_calculated_from_saved_correct_option(self):
        self.client.force_login(self.employee)
        response = self.client.post(
            reverse("quiz_attempt", args=[self.quiz.pk]),
            {f"question_{self.question.pk}": str(self.correct.pk), "score": "0"},
        )
        self.assertRedirects(response, reverse("quiz_detail", args=[self.quiz.pk]))
        attempt = QuizAttempt.objects.get(employee=self.employee, quiz=self.quiz)
        self.assertEqual(attempt.score, 1)
        self.assertTrue(attempt.passed)

    def test_employee_cannot_attempt_quiz_without_enrollment(self):
        self.client.force_login(self.other_employee)
        response = self.client.post(
            reverse("quiz_attempt", args=[self.quiz.pk]),
            {f"question_{self.question.pk}": str(self.correct.pk)},
        )
        self.assertRedirects(response, reverse("course_detail", args=[self.course.pk]))
        self.assertFalse(QuizAttempt.objects.filter(employee=self.other_employee).exists())

    def test_option_from_another_question_is_not_accepted(self):
        self.client.force_login(self.employee)
        other_quiz = Quiz.objects.create(course=self.course, title="Other quiz")
        other_question = Question.objects.create(quiz=other_quiz, text="Different question")
        foreign_option = AnswerOption.objects.create(question=other_question, text="Foreign", is_correct=True)
        response = self.client.post(
            reverse("quiz_attempt", args=[self.quiz.pk]),
            {f"question_{self.question.pk}": str(foreign_option.pk)},
        )
        self.assertRedirects(response, reverse("quiz_detail", args=[self.quiz.pk]))
        self.assertFalse(QuizAttempt.objects.filter(employee=self.employee).exists())
