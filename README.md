# Capacity Connect

Capacity Connect is a Django-based learning and capacity-building portal for organizations. It brings employee learning, trainer-created courses, lesson progress, quizzes, skill records and shared resources into one accessible workspace.

## Problem statement

Training information is often spread across documents, email and informal processes. This makes it difficult for employees to find learning material and for an organization to understand participation and progress. Capacity Connect provides a central place to publish learning, take assessments and review progress.

## Objectives

- Provide role-appropriate learning tools for administrators, trainers and employees.
- Enable trainers to publish courses, lessons and quizzes.
- Allow employees to enroll, complete lessons and review assessment results.
- Track course participation and competency records using a relational database.
- Demonstrate Django authentication, forms, templates, ORM relationships and migrations in a readable academic project.

## Technology

- Python 3.10+ and Django (the project has been checked with Django 6.1.2).
- Django templates, HTML5, custom CSS and vanilla JavaScript.
- SQLite and Django ORM.
- Django built-in authentication with a custom user model.

No separate frontend, REST framework, Node.js or external database is used.

## Features

### Accounts and roles

- Employee self-registration, login, POST-based logout and profile updates.
- Password hashing and validation through Django authentication.
- Admin-managed accounts, role assignment and account activation.
- Admin, trainer and employee dashboards with role checks on protected views.
- Public registration always creates an employee.

### Courses and learning

- Searchable and category-filterable published course library.
- Trainer-owned course create, edit, publish/unpublish and delete workflows.
- Lessons, external resource links and course competencies.
- Unique employee/course enrollments and lesson completion tracking.
- Completion percentage is calculated from completed lessons; a course with no lessons reports 0%.

### Assessments and competencies

- Trainer-authored quizzes with multiple-choice questions and four answer choices.
- Server-side score calculation, configurable pass mark and attempt history.
- Quiz attempts require employee enrollment; posted option IDs are checked against each question.
- Competency catalog and employee skill-level records.

### Knowledge hub and user interface

- Shared resource links for useful articles and learning materials.
- Responsive navigation, role dashboards, course cards, progress indicators, tables, forms and empty states.
- Django messages for success/error feedback and POST confirmations for destructive course/lesson actions.

## Database design

- `accounts.User` extends `AbstractUser` with a role and department. This keeps Django's password and session authentication.
- `Course` belongs to a trainer and can relate to multiple `Competency` records.
- `Lesson` belongs to a course and has a unique position within that course.
- `Enrollment` connects an employee and course, with a unique constraint preventing duplicate enrollment. Completed lessons are stored as a many-to-many relation.
- `Quiz` belongs to a course. `Question` belongs to a quiz, and `AnswerOption` belongs to a question.
- `QuizAttempt` stores the employee's score, total, pass result and submission timestamp.
- `EmployeeCompetency` connects an employee to a competency and enforces one record per employee/competency pair.
- `Resource` stores a shared URL and its author.

## Project structure

```text
capacity_connect/   Django settings, root URLs and WSGI/ASGI
accounts/           Custom user, registration, profiles and role-based user management
courses/            Courses, lessons, enrollments and progress
assessments/        Quizzes, questions, answer options and attempts
competencies/       Competency catalog and employee skill levels
core/               Dashboards, shared resources and demo-data command
templates/          Reusable layouts and application pages
static/css/         Responsive design system
static/js/          Small progressive-enhancement scripts
```

## Setup and run

From the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/. The Django administration site is at `/django-admin/`.

### Demo accounts

All demo accounts use `ConnectDemo2026!`:

| Role | Username |
|---|---|
| Admin | `capacityadmin` |
| Trainer | `trainer1` |
| Trainer | `trainer2` |
| Employee | `employee1` |
| Employee | `employee2` |
| Employee | `employee3` |

These are local demonstration credentials, not production credentials. Change or remove them before deploying anywhere accessible to others. The seed command is safe to rerun and refreshes these demo accounts and sample data.

To create an administrator outside the demo accounts, run `python manage.py createsuperuser`; then use Django admin or the application to set their role to Admin.

## Tests and checks

```powershell
python manage.py check
python manage.py test
```

The tests cover employee registration, role-specific dashboards, restricted account management, ownership-protected course editing, unique enrollment, lesson progress including the no-lessons case, quiz scoring and enrollment/answer-option validation.

## Notes and limitations

- Competency levels are currently managed through Django admin; they are displayed in the employee and competency views.
- Courses currently use an optional external thumbnail URL rather than uploaded image files.
- The application is an academic local-development project. Review settings, secrets, HTTPS, allowed hosts, backups and demo credentials before any production deployment.
