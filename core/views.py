from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import redirect, render

from accounts.decorators import roles_required
from accounts.models import User
from assessments.models import QuizAttempt
from courses.models import Course, Enrollment
from competencies.models import EmployeeCompetency

from .forms import ResourceForm
from .models import Resource


@login_required
def dashboard(request):
    user = request.user
    if user.is_superuser or user.role == User.Role.ADMIN:
        stats = {
            "employees": User.objects.filter(role=User.Role.EMPLOYEE).count(),
            "trainers": User.objects.filter(role=User.Role.TRAINER).count(),
            "courses": Course.objects.count(),
            "enrollments": Enrollment.objects.count(),
        }
        recent_enrollments = Enrollment.objects.select_related("employee", "course").order_by("-enrolled_at")[:6]
        course_stats = Course.objects.annotate(enrollment_count=Count("enrollments")).order_by("-enrollment_count")[:5]
        return render(request, "core/admin_dashboard.html", {
            "stats": stats, "recent_enrollments": recent_enrollments, "course_stats": course_stats,
        })
    if user.role == User.Role.TRAINER:
        courses = Course.objects.filter(trainer=user).annotate(enrollment_count=Count("enrollments"))
        return render(request, "core/trainer_dashboard.html", {
            "courses": courses, "course_count": courses.count(),
            "learner_count": Enrollment.objects.filter(course__trainer=user).values("employee").distinct().count(),
            "attempts": QuizAttempt.objects.filter(quiz__course__trainer=user).select_related(
                "employee", "quiz", "quiz__course"
            ).order_by("-submitted_at")[:6],
        })
    enrollments = Enrollment.objects.filter(employee=user).select_related("course", "course__trainer")
    return render(request, "core/employee_dashboard.html", {
        "enrollments": enrollments[:4],
        "enrollment_count": enrollments.count(),
        "completed_count": sum(1 for item in enrollments if item.is_complete),
        "competencies": EmployeeCompetency.objects.filter(employee=user).select_related("competency")[:5],
        "attempts": QuizAttempt.objects.filter(employee=user).select_related("quiz", "quiz__course")[:4],
        "resources": Resource.objects.all()[:3],
    })


@login_required
def resource_list(request):
    resources = Resource.objects.select_related("created_by")
    return render(request, "core/resource_list.html", {"resources": resources})


@roles_required("trainer", "admin")
def resource_create(request):
    form = ResourceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        resource = form.save(commit=False)
        resource.created_by = request.user
        resource.save()
        messages.success(request, "Learning resource shared.")
        return redirect("resource_list")
    return render(request, "core/resource_form.html", {"form": form})
