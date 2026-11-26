# Feature checklist

## Implemented

- [x] Custom Django user model with Admin, Trainer and Employee roles.
- [x] Employee-only public registration, login, POST logout and profile editing.
- [x] Admin account management, role assignment and activation control.
- [x] Role-specific admin, trainer and employee dashboards.
- [x] Course search, category filter, details and published-only employee enrollment.
- [x] Trainer-owned course CRUD and publish/unpublish via the course form.
- [x] Ordered course lessons, external lesson resources, edit/delete and add flows.
- [x] Unique enrollment, completed lesson tracking and safe progress calculation.
- [x] Course-linked competencies and employee competency level records.
- [x] Quiz, multiple-choice question/options, server-side score, pass status and history.
- [x] Enrollment enforcement and answer-option ownership validation for quiz submissions.
- [x] Shared knowledge resources.
- [x] Responsive custom interface, reusable templates, form errors and message notifications.
- [x] SQLite configuration and initial migrations.
- [x] Idempotent demo-data command and academic documentation.
- [x] Focused tests for the primary account, course, progress, assessment and authorization workflows.

## Current limitations

- Competency records are viewable in the application but are created/edited through Django admin.
- Course thumbnail is an optional external image URL; file upload is not configured.
- The quiz authoring workflow currently adds four options per question and does not provide editing/deletion of individual questions.
- The project is configured for local academic development (`DEBUG=True` and a development-only secret key). It is not production deployment configuration.
