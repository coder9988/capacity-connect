from django.core.management.base import BaseCommand

from accounts.models import User
from assessments.models import AnswerOption, Question, Quiz
from competencies.models import Competency, EmployeeCompetency
from courses.models import Course, Enrollment, Lesson
from core.models import Resource


DEMO_PASSWORD = "ConnectDemo2026!"


class Command(BaseCommand):
    help = "Create or refresh the Capacity Connect demo accounts and learning data."

    def handle(self, *args, **options):
        admin = self.get_user(
            "capacityadmin", "Casey", "Admin", User.Role.ADMIN, "admin@capacityconnect.local", True
        )
        trainers = [
            self.get_user("trainer1", "Jordan", "Lee", User.Role.TRAINER, "jordan@capacityconnect.local"),
            self.get_user("trainer2", "Morgan", "Patel", User.Role.TRAINER, "morgan@capacityconnect.local"),
        ]
        employees = [
            self.get_user("employee1", "Taylor", "Kim", User.Role.EMPLOYEE, "taylor@capacityconnect.local", department="Operations"),
            self.get_user("employee2", "Riley", "Shah", User.Role.EMPLOYEE, "riley@capacityconnect.local", department="People"),
            self.get_user("employee3", "Alex", "Garcia", User.Role.EMPLOYEE, "alex@capacityconnect.local", department="Technology"),
        ]

        python_skill, _ = Competency.objects.get_or_create(
            name="Python", defaults={"category": "Technology", "description": "Python programming fundamentals."}
        )
        django_skill, _ = Competency.objects.get_or_create(
            name="Django", defaults={"category": "Technology", "description": "Building web applications with Django."}
        )
        communication, _ = Competency.objects.get_or_create(
            name="Communication", defaults={"category": "Professional", "description": "Clear and effective communication."}
        )

        course_data = [
            ("Python for Everyday Work", "Use Python fundamentals to automate repetitive work and analyze information.", "Technology", trainers[0], 5, "beginner", [python_skill]),
            ("Build Your First Django App", "Learn how Django models, views and templates work together.", "Technology", trainers[0], 7, "intermediate", [python_skill, django_skill]),
            ("Confident Workplace Communication", "Practice useful techniques for clear, considerate communication.", "Professional skills", trainers[1], 3, "beginner", [communication]),
        ]
        courses = []
        for title, description, category, trainer, hours, level, skills in course_data:
            course, _ = Course.objects.update_or_create(
                title=title,
                defaults={
                    "description": description,
                    "category": category,
                    "trainer": trainer,
                    "duration_hours": hours,
                    "difficulty": level,
                    "is_published": True,
                },
            )
            course.competencies.set(skills)
            courses.append(course)

        lesson_contents = [
            [
                ("Getting started", "A friendly introduction to the course and its learning goals."),
                ("Core concepts", "Explore the main ideas through short, practical examples."),
                ("Practice task", "Apply what you have learned to a small everyday challenge."),
            ],
            [
                ("Project structure", "Understand how a Django project is organized."),
                ("Models and data", "Represent related information using Django ORM models."),
                ("Views and templates", "Render dynamic pages with views and template inheritance."),
            ],
            [
                ("Listen with intent", "Use active listening to understand the message and context."),
                ("Make your message clear", "Structure updates so that the key points are easy to follow."),
            ],
        ]
        for course, lesson_data in zip(courses, lesson_contents):
            for position, (title, content) in enumerate(lesson_data, 1):
                Lesson.objects.update_or_create(
                    course=course,
                    order=position,
                    defaults={"title": title, "description": "A short, practical learning module.", "content": content},
                )

        quiz, _ = Quiz.objects.get_or_create(
            course=courses[0],
            title="Python essentials check",
            defaults={"description": "A quick check of the key ideas.", "pass_mark": 60},
        )
        question, _ = Question.objects.get_or_create(
            quiz=quiz,
            order=1,
            defaults={"text": "Which Python type is commonly used to store an ordered, changeable collection?"},
        )
        options = [
            ("List", True),
            ("Integer", False),
            ("Boolean", False),
            ("Float", False),
        ]
        for text, is_correct in options:
            AnswerOption.objects.get_or_create(
                question=question, text=text, defaults={"is_correct": is_correct}
            )

        for employee, course in zip(employees, courses):
            enrollment, _ = Enrollment.objects.get_or_create(employee=employee, course=course)
            first_lesson = course.lessons.first()
            if first_lesson:
                enrollment.completed_lessons.add(first_lesson)

        competency_levels = [
            (employees[0], python_skill, EmployeeCompetency.Level.BEGINNER),
            (employees[0], communication, EmployeeCompetency.Level.INTERMEDIATE),
            (employees[1], django_skill, EmployeeCompetency.Level.BEGINNER),
            (employees[2], communication, EmployeeCompetency.Level.BEGINNER),
        ]
        for employee, competency, level in competency_levels:
            EmployeeCompetency.objects.update_or_create(
                employee=employee, competency=competency, defaults={"level": level}
            )

        Resource.objects.get_or_create(
            title="Python documentation",
            defaults={
                "description": "The official Python tutorial and language reference.",
                "url": "https://docs.python.org/3/tutorial/",
                "created_by": admin,
            },
        )
        self.stdout.write(self.style.SUCCESS("Demo data is ready. All demo accounts use the documented demo password."))

    def get_user(self, username, first_name, last_name, role, email, is_admin=False, department=""):
        user, _ = User.objects.get_or_create(
            username=username,
            defaults={
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "role": role,
                "is_staff": is_admin,
                "is_superuser": is_admin,
                "department": department,
            },
        )
        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        user.role = role
        user.department = department
        user.is_active = True
        if is_admin:
            user.is_staff = True
            user.is_superuser = True
        user.set_password(DEMO_PASSWORD)
        user.save()
        return user
