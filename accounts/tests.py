from django.test import TestCase
from django.urls import reverse

from .models import User


class AccountWorkflowTests(TestCase):
    def test_public_registration_creates_employee(self):
        response = self.client.post(reverse("register"), {
            "username": "newlearner",
            "first_name": "New",
            "last_name": "Learner",
            "email": "new@example.com",
            "department": "Operations",
            "password1": "StrongPass!246",
            "password2": "StrongPass!246",
        })
        self.assertRedirects(response, reverse("dashboard"))
        user = User.objects.get(username="newlearner")
        self.assertEqual(user.role, User.Role.EMPLOYEE)
        self.assertTrue(user.check_password("StrongPass!246"))

    def test_dashboard_redirects_by_role(self):
        employee = User.objects.create_user(username="employee", password="ExamplePass!123")
        self.client.force_login(employee)
        response = self.client.get(reverse("dashboard"))
        self.assertTemplateUsed(response, "core/employee_dashboard.html")

        trainer = User.objects.create_user(
            username="trainer", password="ExamplePass!123", role=User.Role.TRAINER
        )
        self.client.force_login(trainer)
        response = self.client.get(reverse("dashboard"))
        self.assertTemplateUsed(response, "core/trainer_dashboard.html")

    def test_employee_cannot_open_user_management(self):
        employee = User.objects.create_user(username="employee", password="ExamplePass!123")
        self.client.force_login(employee)
        response = self.client.get(reverse("user_list"))
        self.assertRedirects(response, reverse("dashboard"))
