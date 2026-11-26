# CAPACITY CONNECT

## Software Requirements Specification

**Project Name:** Capacity Connect — A Digital Capacity Building and Learning Management Portal  
**Course Code:** [Enter course code]  
**Course Name:** [Enter course name]  
**Student Name(s):** [Enter student name(s)]  
**Student Registration Number(s):** [Enter registration number(s)]  
**Prepared for:** Continuous Assessment 3  
**Term:** [Enter term/semester and year]  
**Document version:** 1.0  
**Date:** 26 November 2026

> Replace bracketed fields with the student's and institution's verified information before submission. This report describes the implemented academic project; it does not assert an external client, deployment, transaction, email acknowledgment, or GST registration.

---

## Table of Contents

- Revision History
- 1. Introduction
  - 1.1 Purpose
  - 1.2 Scope
  - 1.3 Definitions, Acronyms, and Abbreviations
  - 1.4 References
  - 1.5 Overview
- 2. General Description
  - 2.1 Product Perspective
  - 2.2 Product Functions
  - 2.3 User Characteristics
  - 2.4 General Constraints
  - 2.5 Assumptions and Dependencies
- 3. Specific Requirements
  - 3.1 External Interface Requirements
  - 3.2 Functional Requirements
  - 3.5 Non-Functional Requirements
  - 3.7 Design Constraints
  - 3.9 Other Requirements
- 4. Analysis Models
  - 4.1 Data Flow Diagrams (DFD)
- 5. GitHub Link
- 6. Deployed Link
- 7. Client Approval Proof
- 8. Client Location Proof
- 9. Transaction ID Proof
- 10. Email Acknowledgement
- 11. GST No
- Appendices

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 1.0 | 26 November 2026 | [Enter student name(s)] | Initial SRS prepared from the implemented Capacity Connect project and supplied report format. |

# 1. Introduction

Capacity Connect is a server-rendered web application for organizational learning and capacity building. It brings employee learning, trainer-created courses, lesson completion, assessments, competency records, and shared learning resources into one portal. This Software Requirements Specification (SRS) records the product scope, users, constraints, interfaces, functional requirements, quality requirements, and analysis model. It is written to guide academic review, testing, demonstration, and future maintenance.

The requirements distinguish implemented behavior from acceptance targets and external evidence fields. Local automated test results are included where available; no external client or hosted deployment is assumed.

## 1.1 Purpose

The purpose of this SRS is to describe the behavior and constraints of Capacity Connect in a testable, traceable format. The intended audience includes the student developer, course instructor/evaluator, testers, and future maintainers. It may also be used as a guide for a project demonstration and viva.

## 1.2 Scope

The product is named **Capacity Connect — A Digital Capacity Building and Learning Management Portal**. It is a single Django web application that uses Django templates, HTML, CSS, vanilla JavaScript, the Django ORM, and SQLite.

The product supports three application roles:

- **Admin:** view platform statistics, manage users and roles, and oversee courses, enrollments, assessments, and competency records.
- **Trainer:** create and manage courses they own, add lessons and quizzes, and review learner activity/results.
- **Employee:** register as an employee, browse published courses, enroll, complete lessons, attempt course quizzes, and view learning/competency records.

The product is intended to:

1. Provide separate, role-appropriate dashboards and navigation.
2. Organize courses, ordered lessons, and optional resource links.
3. Enforce unique employee/course enrollment and calculate course progress from completed lessons.
4. Score quiz submissions on the server and retain attempt history.
5. Link courses to competencies and display employee competency levels.
6. Provide a small shared-resource area for knowledge links.

The application does not provide a separate REST API or client-side single-page application. Competency records are currently maintained through Django administration rather than a dedicated application editing workflow. Course images are referenced by optional URL; file upload is not configured. Quiz questions can be added but do not currently have an application-level edit/delete interface. Email verification, certificates, payments, external client approvals, and production hosting are outside the implemented scope.

## 1.3 Definitions, Acronyms, and Abbreviations

| Term | Definition |
|---|---|
| Admin | Application role that manages users and oversees the platform. |
| Trainer | Application role that creates and manages assigned courses and assessments. |
| Employee | Learner role; public registration creates this role only. |
| Course | A learning unit with descriptive information, a trainer, lessons, and optionally competencies and quizzes. |
| Lesson | Ordered learning content belonging to one course. |
| Enrollment | A unique relationship between one employee and one course. |
| Competency | A named skill that can be associated with courses and employees. |
| Quiz attempt | A saved employee submission and its server-calculated score and pass result. |
| ORM | Object-Relational Mapper; Django's interface for querying relational data with Python objects. |
| CSRF | Cross-Site Request Forgery; a class of unwanted requests mitigated by Django's CSRF middleware and form tokens. |
| DFD | Data Flow Diagram; a representation of data movement between actors, processes, and stores. |
| SRS | Software Requirements Specification. |
| SQLite | File-based relational database used by this local project. |

## 1.4 References

1. **Project Report Format (1).docx**, user-provided SRS report outline, 8 pages; supplied with the project-report request, 26 November 2026.
2. **Capacity Connect README**, project setup, features, database design, and limitations; [README.md](README.md).
3. **Capacity Connect feature checklist**, implemented items and limitations; [FEATURE_CHECKLIST.md](FEATURE_CHECKLIST.md).
4. Django documentation, *Django documentation*: https://docs.djangoproject.com/
5. Python documentation, *Python documentation*: https://docs.python.org/3/
6. **Capacity Connect source and automated tests**, including the `accounts`, `courses`, `assessments`, `competencies`, and `core` Django apps.

Online references are available from the linked official documentation sites. Project source and test results are available in the submitted project directory.

## 1.5 Overview

Section 2 describes the product context, user groups, constraints, assumptions, and dependencies. Section 3 specifies interfaces, functional behavior, quality requirements, and design constraints. Section 4 describes data flows for registration, learning, and assessment. Sections 5–11 record repository, hosting, and client evidence fields; where values are not available, they are marked as not provided. The appendices summarize data entities and verification evidence.

# 2. General Description

This section provides context for the requirements; it does not add behavior beyond the specific requirements in Section 3.

## 2.1 Product Perspective

Capacity Connect is a self-contained Django project with five logical applications: accounts, courses, assessments, competencies, and core. Django receives browser requests, applies routing and view logic, validates form submissions, reads or writes data through the ORM, and renders HTML templates. SQLite stores application records. Django's built-in authentication provides login, password hashing, and sessions.

The application is intended for local academic demonstration. It is not integrated with a university identity provider, external LMS, payment processor, email service, or client system. The Django administration site is available for authorized administrative data maintenance, including competency record management.

## 2.2 Product Functions

- Register and authenticate users using Django authentication.
- Assign role-based access and display dashboards suited to each role.
- Search and filter the course library; show published courses to employees.
- Let trainers create, edit, publish/unpublish, and delete courses they own.
- Let trainers add, edit, and delete ordered lessons and create quizzes/questions.
- Enroll employees in published courses once and track completed lessons.
- Calculate a course's progress as completed lessons divided by total lessons; return zero when it has no lessons.
- Score enrolled employees' multiple-choice quiz submissions using stored correct answers and save attempt history.
- Maintain a competency catalog, employee competency levels, and course/competency relationships.
- Share learning-resource links and provide feedback through form validation and Django messages.

## 2.3 User Characteristics

| User | Expected characteristics and permissions |
|---|---|
| Admin | Organization/platform manager with basic browser skills. Manages user roles and activation and reviews platform activity. |
| Trainer | Subject-matter contributor comfortable preparing course descriptions, lessons, and assessment questions. May edit only courses they own unless also authorized as admin. |
| Employee | Learner with basic web-browser skills. Can browse published learning, enroll, complete lessons, and attempt quizzes for enrolled courses. |
| Developer/evaluator | Uses local command line and browser to configure the database, create demo data, run tests, and inspect Django administration. |

## 2.4 General Constraints

- The backend is Python and Django; pages are rendered with Django templates.
- SQLite is the configured database and the Django ORM is used for application data.
- Frontend behavior is limited to HTML, CSS, and vanilla JavaScript; no separate SPA or REST framework is part of the application.
- Authentication uses Django's built-in authentication with a custom user model. The custom model must be present before the initial database migration.
- State-changing operations use POST forms and CSRF tokens; deletion is not performed through GET links.
- Public registration assigns the Employee role. Elevated roles are assigned through administrative controls.
- Course image support is a URL only; uploaded media storage is not configured.
- The project settings are for development, with `DEBUG=True` and a development-only secret key; production deployment requires configuration changes.

## 2.5 Assumptions and Dependencies

- Users have a modern browser with JavaScript enabled for optional confirmation and notification-dismissal behavior. Core server-rendered pages and forms do not depend on a JavaScript framework.
- A compatible Python runtime and Django version allowed by `requirements.txt` are installed.
- The application process can read/write the local SQLite database file.
- The administrator or evaluator runs migrations before using the app and may load demo data with `python manage.py seed_demo`.
- Optional course thumbnails and learning resources are URLs; they depend on external hosts remaining accessible.
- Demo users and credentials are only for a local demonstration and must be changed or removed before any publicly accessible deployment.

# 3. Specific Requirements

Requirements are uniquely numbered and assigned priorities: **High** means essential to the core workflow or access control; **Medium** means important supporting behavior; **Low** means optional presentation/support behavior. A requirement is verified by the stated observable result or by the focused Django tests.

## 3.1 External Interface Requirements

### 3.1.1 User Interfaces

- The application shall provide a shared page layout with role-aware sidebar navigation, top navigation, page content, and feedback messages.
- The interface shall provide role-specific dashboards for Admin, Trainer, and Employee.
- Forms shall show field labels, validation errors, and CSRF tokens.
- Course library pages shall provide a text-search field and category filter.
- Course and quiz pages shall show relevant content, learning progress, empty states, and assessment results.
- The layout shall adapt to desktop, tablet, and narrow/mobile viewport widths using responsive CSS.
- Destructive course and lesson actions shall use POST and ask for confirmation in the browser.

### 3.1.2 Hardware Interfaces

No specialized hardware interface is required. The system uses a general-purpose computer or mobile device capable of running a supported web browser. During development, the Django server and SQLite database run on the local host.

### 3.1.3 Software Interfaces

| Interface | Requirement |
|---|---|
| Operating environment | Python runtime capable of running the installed Django release. |
| Web framework | Django, within the version constraint in `requirements.txt`. |
| Database | SQLite, accessed through Django ORM. |
| Browser | Modern browser supporting HTML forms, CSS, and standard JavaScript. |
| Static assets | Django static-file mechanism serves the custom stylesheet and small JavaScript file during development. |
| Admin interface | Django admin is exposed under `/django-admin/` for authorized staff use. |

### 3.1.4 Communications Interfaces

The application uses HTTP between the browser and the Django development server. The local demonstration URL is `http://127.0.0.1:8000/`. HTTPS, SMTP, external identity providers, and production reverse-proxy configuration are not implemented or specified in this academic project.

## 3.2 Functional Requirements

### 3.2.1 FR-01 — Authentication and Role Management

#### 3.2.1.1 Introduction

The application authenticates users using Django's built-in system and separates permissions by application role.

#### 3.2.1.2 Inputs

- Registration: username, first name, last name, email, department, password, and password confirmation.
- Login: username and password.
- Admin-managed accounts: user details, role, activation status, and optionally a password.

#### 3.2.1.3 Processing

- **Priority: High.** The system shall validate registration and store passwords using Django's password hashing.
- **Priority: High.** Public registration shall always assign the Employee role, regardless of submitted extra fields.
- **Priority: High.** Authenticated users shall be directed to the dashboard appropriate to their role.
- **Priority: High.** Protected views shall require login and the allowed role.
- **Priority: Medium.** Admins shall be able to view, create, update, activate, deactivate, and assign roles to users.
- **Priority: Medium.** Users shall be able to update their profile details; role changes shall not be available in the self-service profile form.

#### 3.2.1.4 Outputs

- Authenticated session and role-appropriate dashboard.
- Registration/profile/admin-user form with success feedback or field errors.
- Denied actions shall redirect with a permission message.

#### 3.2.1.5 Error Handling

Invalid or incomplete form data shall be redisplayed with validation errors. Unauthenticated users shall be directed to login. Users without the required role shall not receive the protected page.

### 3.2.2 FR-02 — Course Discovery and Management

#### 3.2.2.1 Introduction

Courses are the primary learning units. Trainers create and maintain their own courses; employees browse published courses.

#### 3.2.2.2 Inputs

Course title, description, category, duration, difficulty, optional thumbnail URL, associated competencies, published status, and (for lessons) title, description, content, resource URL, and order.

#### 3.2.2.3 Processing

- **Priority: High.** The course library shall support title/description/category text search and category filtering.
- **Priority: High.** Employees shall only browse and enroll in published courses.
- **Priority: High.** Trainers shall create, update, publish/unpublish, and delete their own courses.
- **Priority: High.** A trainer shall not edit or delete another trainer's course.
- **Priority: Medium.** Authorized course managers shall add, edit, and delete lessons belonging to the selected course.
- **Priority: Medium.** Lesson order shall be unique within its course.
- **Priority: Medium.** A course may be associated with zero or more competencies.

#### 3.2.2.4 Outputs

Course library results, course detail and curriculum pages, validated course/lesson forms, and confirmation/success messages after changes.

#### 3.2.2.5 Error Handling

Invalid model/form values shall be shown on the form. Unknown course or lesson identifiers shall return a not-found response. Unauthorized ownership operations shall be denied and redirected with a message.

### 3.2.3 FR-03 — Enrollment and Learning Progress

#### 3.2.3.1 Introduction

Employees enroll in courses and record lesson completion. Progress is derived from the lesson completion relationship, rather than a browser-provided percentage.

#### 3.2.3.2 Inputs

Employee's POST enrollment request and POST completion request for a lesson in the enrolled course.

#### 3.2.3.3 Processing

- **Priority: High.** The system shall prevent duplicate enrollment for the same employee and course.
- **Priority: High.** Enrollment shall only be available to employees for published courses.
- **Priority: High.** Only enrolled employees shall access their learning page and mark lessons complete.
- **Priority: High.** The progress percentage shall be calculated from completed lessons divided by the course's total lessons.
- **Priority: High.** A course with no lessons shall return zero progress without division by zero.
- **Priority: Medium.** Completed/pending lessons and overall percentage shall be displayed in the learner's workspace.

#### 3.2.3.4 Outputs

An enrollment record, completion association, and current progress percentage. Repeated enrollment requests shall leave only one enrollment record.

#### 3.2.3.5 Error Handling

Enrollment in an unpublished or nonexistent course shall not succeed. A learner attempting to complete a lesson outside their enrolled course shall be denied. Duplicate enrollment shall return the existing learning page rather than creating another record.

### 3.2.4 FR-04 — Assessments and Quiz Scoring

#### 3.2.4.1 Introduction

Trainers create quizzes for their courses. Enrolled employees submit answers; the server calculates score and pass/fail using stored answer correctness.

#### 3.2.4.2 Inputs

Quiz title, description, pass mark; question text; four answer options with a designated correct option; and employee-selected option IDs for each quiz question.

#### 3.2.4.3 Processing

- **Priority: High.** Trainers shall create quizzes and questions only for courses they manage.
- **Priority: High.** Employees shall only attempt a quiz when enrolled in its course.
- **Priority: High.** The server shall validate that every selected answer belongs to its corresponding question.
- **Priority: High.** The server shall calculate score and pass status from database answer records and configured pass mark; submitted score values shall not be trusted.
- **Priority: High.** Each valid submission shall be stored as a quiz attempt with employee, score, total question count, pass status, and timestamp.
- **Priority: Medium.** Employees shall view their previous attempts, and trainers shall view results for their own courses.
- **Priority: Medium.** A quiz with no questions shall not create a scored attempt.

#### 3.2.4.4 Outputs

Saved attempt and visible score/percentage/pass status; prior attempts appear in learner history and trainer results.

#### 3.2.4.5 Error Handling

Unenrolled learners and invalid/foreign option IDs shall not create a quiz attempt. Missing answers shall prompt the learner to answer every question. Empty quizzes shall display a message and not be scored.

### 3.2.5 FR-05 — Competency Tracking

#### 3.2.5.1 Introduction

Competencies provide a basic catalog of skills that may be associated with courses and employee proficiency levels.

#### 3.2.5.2 Inputs

Competency name, description, category, employee, and level (Beginner, Intermediate, or Advanced), managed through Django administration.

#### 3.2.5.3 Processing

- **Priority: Medium.** The data model shall associate courses with zero or more competencies.
- **Priority: Medium.** The system shall permit at most one employee level record per employee and competency.
- **Priority: Medium.** An employee shall view their own competency records; authorized staff views may show employee records.

#### 3.2.5.4 Outputs

Competency names, categories, and employee level are shown in competency and employee dashboard views.

#### 3.2.5.5 Error Handling

Duplicate employee/competency records shall be rejected by the database uniqueness constraint. Competency authoring is currently performed in Django admin; no self-service skill editing is claimed.

### 3.2.6 FR-06 — Knowledge Sharing

#### 3.2.6.1 Introduction

The knowledge hub provides a simple list of shared learning resources.

#### 3.2.6.2 Inputs

Resource title, description, URL, and authenticated author.

#### 3.2.6.3 Processing

- **Priority: Low.** Trainers and admins shall add resource links through a validated form.
- **Priority: Low.** Authenticated users shall view resources and open the linked destination.

#### 3.2.6.4 Outputs

A resource list showing title, description, author, date, and an external link.

#### 3.2.6.5 Error Handling

Invalid resource fields or URLs shall be rejected by Django form/model validation and displayed to the author.

## 3.5 Non-Functional Requirements

The project is a local academic implementation and has no production service-level agreement. The measurable values below are verification targets for a local demonstration, not claims of measured production capacity.

### 3.5.1 Performance

- **NFR-PERF-01:** On the demonstration dataset and local development server, dashboard, course-list, and course-detail GET requests should return HTTP 200 within 2 seconds under a single-user manual/test-client run.
- **NFR-PERF-02:** A quiz submission with up to 20 questions should return a result/redirect within 2 seconds under the same local test conditions.
- These targets shall be verified manually or by a local test client; no load testing or concurrent-user capacity is claimed.

### 3.5.2 Reliability

- **NFR-REL-01:** All model schema changes shall be represented by Django migrations and `python manage.py migrate` shall complete without an error on a fresh SQLite database.
- **NFR-REL-02:** The automated suite shall pass using `python manage.py test`.
- **NFR-REL-03:** Enrollment and competency uniqueness shall be enforced at database level; quiz scores shall be computed server-side.

### 3.5.3 Availability

- **NFR-AVL-01:** The application shall be available while the local Django server process and host computer are running.
- No uptime, backup, disaster-recovery, or remote hosting target is specified for this local project.

### 3.5.4 Security

- **NFR-SEC-01:** Passwords shall be stored using Django's password hashing; plaintext passwords shall not be stored.
- **NFR-SEC-02:** State-changing forms shall use POST and Django CSRF protection.
- **NFR-SEC-03:** Protected features shall enforce authentication, role checks, and trainer course ownership on the server.
- **NFR-SEC-04:** Public registration shall not allow a visitor to select Admin or Trainer role.
- **NFR-SEC-05:** Quiz score and correct-answer status shall be derived from server-side records; the browser shall not determine the score.
- **NFR-SEC-06:** Before deployment, the development secret key, `DEBUG`, allowed hosts, transport security, and demo credentials shall be replaced/reconfigured. Current settings are not production hardened.

### 3.5.5 Maintainability

- **NFR-MAINT-01:** Application concerns shall remain separated into Django apps for accounts, courses, assessments, competencies, and core.
- **NFR-MAINT-02:** Pages shall reuse a base template and shared navigation, message, form-field, and footer partials.
- **NFR-MAINT-03:** Core workflows shall have automated tests; new changes to these workflows should add/update focused tests.
- **NFR-MAINT-04:** Setup, demo credentials, known limitations, and verification commands shall be documented in the project README.

### 3.5.6 Portability

- **NFR-PORT-01:** The project shall run on an operating system supported by the selected Python/Django versions, using SQLite and documented Python commands.
- **NFR-PORT-02:** No Node.js runtime, external database server, or separate frontend build is required.
- **NFR-PORT-03:** A compatible environment shall be reproducible with `requirements.txt`, migrations, and the `seed_demo` management command.

## 3.7 Design Constraints

- Use Python/Django, server-rendered templates, custom CSS, vanilla JavaScript, SQLite, Django ORM, and built-in authentication.
- Do not use Django REST Framework, React, Angular, Vue, Node.js, Express, PostgreSQL, or MongoDB.
- Keep the implementation understandable for an academic student project.
- Use a custom Django user model configured before initial migrations.
- Preserve ownership and relational integrity using model relationships and database constraints.
- Production hosting and deployment-specific architecture are outside this project's current constraints.

## 3.9 Other Requirements

- **OTH-01:** A repeatable management command shall create realistic local demo accounts and sample courses, lessons, quizzes, enrollments, competencies, and a shared resource.
- **OTH-02:** The README shall explain setup, migrations, demo accounts, how to run, testing, and known limitations.
- **OTH-03:** Report cover details not present in the repository (student names, registration numbers, course identifiers, institution details) shall be supplied by the student rather than inferred.
- **OTH-04:** No GitHub URL, deployed URL, client approval, client location, transaction ID, email acknowledgment, or GST registration number shall be represented as real unless evidence is supplied.

# 4. Analysis Models

Capacity Connect's primary data flow is a browser request handled by the Django application, validated and authorized on the server, then read from/written to SQLite. The system boundary has three main external actors: Admin, Trainer, and Employee. This section's models trace to FR-01 through FR-06.

## 4.1 Data Flow Diagrams (DFD)

### 4.1.1 Context DFD (Level 0)

```text
                  account/role management
     +-------+  ---------------------------->  +----------------------+
     | Admin |  <----------------------------  |                      |
     +-------+   dashboard and platform data   |                      |
                                                |   CAPACITY CONNECT   |
     +---------+ course/lesson/quiz authoring   |   Django web app     |
     | Trainer | ---------------------------->  |                      |
     +---------+ <----------------------------  |                      |
                  learner and quiz results     +----------+-----------+
                                                           |
     +----------+ course search/enrollment/answers         | read/write
     | Employee | ---------------------------------------->|
     +----------+ <----------------------------------------+
                   lessons, progress, quiz results          v
                                                     +-------------+
                                                     | SQLite data |
                                                     | store       |
                                                     +-------------+
```

**Narrative:** Admin, Trainer, and Employee interact with the application through browser-rendered pages. The application validates identity, role, ownership, and submitted forms before retrieving or changing application data. Persistent entities are held in the SQLite database. External resource and thumbnail URLs are links only; this project does not proxy their content.

### 4.1.2 Level 1 DFD — Learning and Assessment

```text
Employee
   | search / enroll / lesson completion / quiz answers
   v
(1. Authenticate and authorize) <------> [D1 Users and roles]
   |
   v
(2. Browse courses and enroll) <-------> [D2 Courses and lessons]
   |                                      [D3 Enrollments/completions]
   v
(3. Learn and record progress) <--------> [D3 Enrollments/completions]
   |
   v
(4. Submit assessment) <----------------> [D4 Quizzes/questions/options]
   |                                      (read correct-answer flags)
   v
(5. Calculate and save result) ---------> [D5 Quiz attempts]
   |
   +--------> Employee: progress and result pages
   +--------> Trainer: course learner and assessment result pages
   +--------> Admin: platform statistics and monitoring
```

**Narrative:** The system first checks the signed-in user and permissions (FR-01). Course discovery reads published course and lesson data; enrollment creates one employee/course record (FR-02, FR-03). Lesson completion updates the enrollment's completed-lesson relation and the displayed percentage is derived from stored state (FR-03). Quiz answers are matched to options belonging to each question. Correctness is read from the database, score and pass status are calculated by the server, and an attempt is recorded for history (FR-04).

### 4.1.3 Level 1 DFD — Administration and Knowledge

```text
Admin --------------------> (Manage accounts and roles) <----> [D1 Users and roles]
Admin/Trainer ------------> (Manage courses and lessons) <--> [D2 Courses and lessons]
Admin --------------------> (Maintain competencies) <--------> [D6 Competency records]
Trainer ------------------> (Share learning resource) <------> [D7 Resources]
Employee/Trainer/Admin ---> (View allowed dashboard/data) <--> [D1-D7 as authorized]
```

**Narrative:** Administrative and trainer operations are guarded by login, role, and (for trainer-owned records) course ownership checks. Admins can maintain competency information through Django administration. Authenticated users can view the knowledge-resource listing; only trainers and admins can add resources (FR-01, FR-02, FR-05, FR-06).

# 5. GitHub Link

**Status:** Not provided. The project is present in a local folder and no GitHub repository URL was supplied. Add the actual repository link here if one is created and publicly/shareably available: **[Enter verified GitHub URL]**.

# 6. Deployed Link

**Status:** Not deployed / no URL provided. The verified local development address is `http://127.0.0.1:8000/` while `python manage.py runserver` is running. This is not a public deployment URL.

# 7. Client Approval Proof

**Status:** Not applicable to the available project evidence. The supplied requirements describe an academic project; no external client approval document was supplied. Do not treat this report as client approval.

# 8. Client Location Proof

**Status:** Not provided and not applicable to the local academic demonstration. No client identity or location evidence is included.

# 9. Transaction ID Proof

**Status:** Not applicable. Capacity Connect does not implement a payment or financial transaction workflow, and no transaction identifier was supplied.

# 10. Email Acknowledgement

**Status:** Not provided. The project does not implement email acknowledgement/verification, and no external acknowledgement evidence was supplied.

# 11. GST No

**Status:** Not applicable / not provided. This academic software project has no represented GST registration. Do not enter a number unless the responsible institution or organization supplies a verified value.

# A. Appendices

Appendix information is explanatory and supports traceability. Requirements and acceptance behavior remain in Section 3.

## A.1 Appendix 1 — Data Entities

| Entity | Key relationships and purpose |
|---|---|
| User | Custom Django authentication user with role and department. |
| Course | Trainer-owned learning unit; optionally associated with competencies. |
| Lesson | Ordered content belonging to a course. |
| Enrollment | Unique employee/course association; stores completed lessons. |
| Competency | Skill name, description, and category. |
| EmployeeCompetency | Unique employee/competency level record. |
| Quiz | Assessment belonging to a course with a pass mark. |
| Question | Ordered question belonging to a quiz. |
| AnswerOption | Answer candidate belonging to a question, with correctness stored server-side. |
| QuizAttempt | Employee result, score, total questions, pass status, and submission date. |
| Resource | Knowledge link, description, author, and creation date. |

## A.2 Appendix 2 — Verification and Traceability

The implementation was checked with Django's system check, migration consistency check, database migrations, the demo-data command, and automated tests. The automated test suite contains 10 tests covering:

- Employee-only registration, password hashing, role dashboards, and restricted user management (FR-01).
- Trainer course ownership, unique enrollment, lesson progress, and zero-lesson safety (FR-02 and FR-03).
- Server-side quiz scoring, rejection of unenrolled attempts, and rejection of an answer option from a different question (FR-04).
- Rendering role-specific and shared course, assessment, resource, and competency pages.

**Commands:** `python manage.py check`, `python manage.py makemigrations --check --dry-run`, `python manage.py migrate`, `python manage.py seed_demo`, and `python manage.py test`.

**Known limitations:** Competency editing is through Django admin; course thumbnail is an external URL rather than uploaded media; individual quiz question editing/deletion is not exposed in the application; production deployment hardening is not completed.
