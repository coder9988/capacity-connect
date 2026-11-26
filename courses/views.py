from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.decorators import can_manage_course, roles_required
from accounts.models import User

from .forms import CourseForm, LessonForm
from .models import Course, Enrollment, Lesson


def course_list(request):
    courses = Course.objects.filter(is_published=True).select_related("trainer")
    if request.user.is_authenticated and (request.user.role in ("trainer", "admin") or request.user.is_superuser):
        courses = Course.objects.all().select_related("trainer")
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    if query:
        courses = courses.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(category__icontains=query))
    if category:
        courses = courses.filter(category__iexact=category)
    categories = Course.objects.order_by("category").values_list("category", flat=True).distinct()
    return render(request, "courses/course_list.html", {
        "courses": courses, "query": query, "category": category, "categories": categories,
    })


def course_detail(request, course_id):
    course = get_object_or_404(Course.objects.select_related("trainer"), pk=course_id)
    enrolled = request.user.is_authenticated and Enrollment.objects.filter(employee=request.user, course=course).exists()
    if not course.is_published and not (
        request.user.is_authenticated and (can_manage_course(request.user, course) or enrolled)
    ):
        messages.error(request, "That course is not currently available.")
        return redirect("course_list")
    return render(request, "courses/course_detail.html", {
        "course": course,
        "enrolled": enrolled,
        "enrollment": Enrollment.objects.filter(employee=request.user, course=course).first()
        if request.user.is_authenticated and request.user.role == "employee" else None,
    })


@roles_required("trainer", "admin")
def course_create(request):
    form = CourseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        course = form.save(commit=False)
        if request.user.role == User.Role.TRAINER and not request.user.is_superuser:
            course.trainer = request.user
        else:
            course.trainer = get_object_or_404(User, pk=request.POST.get("trainer")) if request.POST.get("trainer") else request.user
        course.save()
        form.save_m2m()
        messages.success(request, "Course created.")
        return redirect("course_detail", course_id=course.pk)
    return render(request, "courses/course_form.html", {"form": form, "title": "Create course"})


@roles_required("trainer", "admin")
def course_edit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if not can_manage_course(request.user, course):
        messages.error(request, "You can only edit courses you manage.")
        return redirect("course_list")
    form = CourseForm(request.POST or None, instance=course)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Course updated.")
        return redirect("course_detail", course_id=course.pk)
    return render(request, "courses/course_form.html", {"form": form, "title": "Edit course"})


@roles_required("trainer", "admin")
@require_POST
def course_delete(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if not can_manage_course(request.user, course):
        messages.error(request, "You can only delete courses you manage.")
        return redirect("course_list")
    course.delete()
    messages.success(request, "Course deleted.")
    return redirect("course_list")


@roles_required("employee")
@require_POST
def enroll(request, course_id):
    course = get_object_or_404(Course, pk=course_id, is_published=True)
    _, created = Enrollment.objects.get_or_create(employee=request.user, course=course)
    messages.success(request, "You are enrolled in this course." if created else "You are already enrolled.")
    return redirect("learn_course", course_id=course.pk)


@roles_required("employee")
def my_courses(request):
    enrollments = Enrollment.objects.filter(employee=request.user).select_related("course", "course__trainer")
    return render(request, "courses/my_courses.html", {"enrollments": enrollments})


@roles_required("employee")
def learn_course(request, course_id):
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("course"), employee=request.user, course_id=course_id
    )
    lessons = enrollment.course.lessons.all()
    quizzes = enrollment.course.quizzes.all()
    return render(request, "courses/learn_course.html", {
        "enrollment": enrollment, "lessons": lessons, "quizzes": quizzes,
    })


@roles_required("trainer", "admin")
def lesson_create(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if not can_manage_course(request.user, course):
        messages.error(request, "You can only manage lessons in your own courses.")
        return redirect("course_detail", course_id=course.pk)
    form = LessonForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        lesson = form.save(commit=False)
        lesson.course = course
        lesson.save()
        messages.success(request, "Lesson added.")
        return redirect("course_detail", course_id=course.pk)
    return render(request, "courses/lesson_form.html", {"form": form, "course": course, "title": "Add lesson"})


@roles_required("trainer", "admin")
def lesson_edit(request, course_id, lesson_id):
    course = get_object_or_404(Course, pk=course_id)
    lesson = get_object_or_404(Lesson, pk=lesson_id, course=course)
    if not can_manage_course(request.user, course):
        messages.error(request, "You can only manage lessons in your own courses.")
        return redirect("course_detail", course_id=course.pk)
    form = LessonForm(request.POST or None, instance=lesson)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Lesson updated.")
        return redirect("course_detail", course_id=course.pk)
    return render(request, "courses/lesson_form.html", {"form": form, "course": course, "title": "Edit lesson"})


@roles_required("trainer", "admin")
@require_POST
def lesson_delete(request, course_id, lesson_id):
    course = get_object_or_404(Course, pk=course_id)
    if not can_manage_course(request.user, course):
        messages.error(request, "You can only manage lessons in your own courses.")
        return redirect("course_detail", course_id=course.pk)
    get_object_or_404(Lesson, pk=lesson_id, course=course).delete()
    messages.success(request, "Lesson deleted.")
    return redirect("course_detail", course_id=course.pk)


@roles_required("employee")
@require_POST
def lesson_complete(request, course_id, lesson_id):
    enrollment = get_object_or_404(Enrollment, employee=request.user, course_id=course_id)
    lesson = get_object_or_404(Lesson, pk=lesson_id, course=enrollment.course)
    enrollment.completed_lessons.add(lesson)
    messages.success(request, "Lesson marked complete.")
    return redirect("learn_course", course_id=course_id)
