# Capacity Connect — Viva Preparation

## Project overview

**What is Capacity Connect?**  
It is a Django web application that helps an organization publish courses, enroll employees, track lesson progress, run quizzes and record competencies.

**What problem does it solve?**  
It centralizes learning material and gives learners, trainers and administrators different tools to manage the learning process.

**Why use Django?**  
Django includes routing, templates, forms, authentication, sessions, CSRF protection, ORM and an admin site. Those features make a complete server-rendered application possible without a separate API or frontend framework.

## Architecture

**How does a request reach a page?**  
The browser sends an HTTP request. Django matches the URL to a view. The view checks permissions, reads or updates data through the ORM, then renders a template or redirects.

**What is a Django app?**  
An app groups related functionality. This project has accounts, courses, assessments, competencies and core apps.

**What is the role of `urls.py`?**  
It maps URL patterns to view functions. The root URL configuration includes the URL modules for each app.

**What is a view?**  
A view is Python code that receives a request and returns an HTTP response. Views enforce role/ownership checks and coordinate forms and models.

**Why are templates used?**  
Templates render HTML on the server. `base.html` provides a shared layout and child templates override content blocks, avoiding duplicated page structure.

## Models and database

**What is a model?**  
A model is a Python class that describes stored data and its relationships. Django uses it to create database tables and query records.

**What is a ForeignKey?**  
A ForeignKey represents a many-to-one relationship. For example, many lessons belong to one course, and one course points to its trainer.

**What is a ManyToManyField?**  
It links multiple records on both sides through an intermediate table. Here, an enrollment can track several completed lessons, and a course can relate to several competencies.

**Why use a custom User model?**  
The custom user inherits Django's `AbstractUser`, preserving built-in authentication while adding role and department fields. It is configured before the first migration using `AUTH_USER_MODEL`.

**Why add unique constraints?**  
They protect important rules in the database itself, such as one enrollment per employee/course and one employee record per competency.

**What is a migration?**  
A migration is a versioned database schema change generated from model changes. `makemigrations` creates it and `migrate` applies it to SQLite.

**What is the ORM?**  
The Object-Relational Mapper lets code work with database rows as Python objects. For example, `Enrollment.objects.filter(employee=user)` expresses a query without writing raw SQL.

## Authentication and security

**How are passwords stored?**  
Django's authentication system hashes passwords. The application does not store raw passwords.

**What is a session?**  
A session keeps a user's authenticated state across requests. Django stores a session identifier in the browser and session data server-side.

**What is CSRF protection?**  
Cross-Site Request Forgery protection helps ensure a state-changing form was submitted from the application. Django templates include `{% csrf_token %}` and middleware checks it.

**How are roles enforced?**  
Protected views use a role-checking decorator. Trainer actions also verify that the course belongs to that trainer. Public registration always assigns the Employee role.

**Why is quiz scoring done on the server?**  
Browser input is untrusted. The view checks that each selected answer belongs to that question, then reads the stored correct-answer flag and computes the score itself.

**Why use POST for delete and enrollment?**  
GET requests should only retrieve information. State-changing operations use POST and CSRF tokens, preventing accidental action from a link or crawler.

## Main workflows

**How is course progress calculated?**  
The enrollment counts completed lessons and divides by the course's lesson count. When there are no lessons, progress safely returns zero.

**How do quiz attempts work?**  
The employee must be enrolled. The form submits one option ID per question. The server validates each ID, calculates score and pass status, and saves an attempt for history.

**How is demo data loaded?**  
Run `python manage.py seed_demo`. It creates or updates demo users, courses, lessons, quiz content, enrollments, competencies and a shared resource.

## Useful commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py check
python manage.py test
python manage.py seed_demo
python manage.py runserver
```
