from django.urls import path

from . import views

urlpatterns = [
    path("course/<int:course_id>/new/", views.quiz_create, name="quiz_create"),
    path("<int:quiz_id>/questions/new/", views.question_create, name="question_create"),
    path("<int:quiz_id>/", views.quiz_detail, name="quiz_detail"),
    path("<int:quiz_id>/attempt/", views.quiz_attempt, name="quiz_attempt"),
    path("history/", views.quiz_history, name="quiz_history"),
]
