from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.decorators import can_manage_course, roles_required
from courses.models import Course, Enrollment

from .forms import QuestionForm, QuizForm
from .models import AnswerOption, Question, Quiz, QuizAttempt


@roles_required("trainer", "admin")
def quiz_create(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if not can_manage_course(request.user, course):
        messages.error(request, "You can only create quizzes for courses you manage.")
        return redirect("course_detail", course_id=course.pk)
    form = QuizForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        quiz = form.save(commit=False)
        quiz.course = course
        quiz.save()
        messages.success(request, "Quiz created. Add questions to make it available to learners.")
        return redirect("question_create", quiz_id=quiz.pk)
    return render(request, "assessments/quiz_form.html", {"form": form, "course": course})


@roles_required("trainer", "admin")
def question_create(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.select_related("course"), pk=quiz_id)
    if not can_manage_course(request.user, quiz.course):
        messages.error(request, "You can only manage quizzes for courses you manage.")
        return redirect("course_detail", course_id=quiz.course_id)
    form = QuestionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        question = Question.objects.create(
            quiz=quiz, text=form.cleaned_data["text"], order=quiz.questions.count() + 1
        )
        correct_option = form.cleaned_data["correct_option"]
        for number in range(1, 5):
            AnswerOption.objects.create(
                question=question,
                text=form.cleaned_data[f"option_{number}"],
                is_correct=str(number) == correct_option,
            )
        messages.success(request, "Question added.")
        return redirect("question_create", quiz_id=quiz.pk)
    return render(request, "assessments/question_form.html", {"form": form, "quiz": quiz})


def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.select_related("course"), pk=quiz_id)
    if request.user.is_authenticated and can_manage_course(request.user, quiz.course):
        attempts = quiz.attempts.select_related("employee").order_by("-submitted_at")
        return render(request, "assessments/quiz_detail.html", {"quiz": quiz, "attempts": attempts})
    if not request.user.is_authenticated or request.user.role != "employee":
        messages.error(request, "This assessment is available to enrolled employees and course managers.")
        return redirect("login")
    if not Enrollment.objects.filter(employee=request.user, course=quiz.course).exists():
        messages.error(request, "Enroll in this course before attempting its assessment.")
        return redirect("course_detail", course_id=quiz.course_id)
    latest_attempt = quiz.attempts.filter(employee=request.user).first()
    return render(request, "assessments/quiz_detail.html", {"quiz": quiz, "latest_attempt": latest_attempt})


@roles_required("employee")
@require_POST
def quiz_attempt(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.select_related("course"), pk=quiz_id)
    if not Enrollment.objects.filter(employee=request.user, course=quiz.course).exists():
        messages.error(request, "Enroll in this course before attempting its assessment.")
        return redirect("course_detail", course_id=quiz.course_id)
    questions = list(quiz.questions.prefetch_related("options"))
    if not questions:
        messages.error(request, "This quiz does not have any questions yet.")
        return redirect("quiz_detail", quiz_id=quiz.pk)
    score = 0
    for question in questions:
        selected_id = request.POST.get(f"question_{question.pk}")
        option = next((item for item in question.options.all() if str(item.pk) == selected_id), None)
        if option is None:
            messages.error(request, "Please answer every question using one of its listed options.")
            return redirect("quiz_detail", quiz_id=quiz.pk)
        if option.is_correct:
            score += 1
    passed = score * 100 / len(questions) >= quiz.pass_mark
    attempt = QuizAttempt.objects.create(
        quiz=quiz,
        employee=request.user,
        score=score,
        total_questions=len(questions),
        passed=passed,
    )
    messages.success(
        request,
        f"Assessment submitted: {attempt.score}/{attempt.total_questions} ({attempt.percentage}%). "
        f"{'Passed!' if attempt.passed else 'Keep learning and try again.'}",
    )
    return redirect("quiz_detail", quiz_id=quiz.pk)


@roles_required("employee")
def quiz_history(request):
    attempts = QuizAttempt.objects.filter(employee=request.user).select_related("quiz", "quiz__course")
    return render(request, "assessments/history.html", {"attempts": attempts})
