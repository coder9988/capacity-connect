from django.urls import path

from . import views

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("my-learning/", views.my_courses, name="my_courses"),
    path("new/", views.course_create, name="course_create"),
    path("<int:course_id>/", views.course_detail, name="course_detail"),
    path("<int:course_id>/edit/", views.course_edit, name="course_edit"),
    path("<int:course_id>/delete/", views.course_delete, name="course_delete"),
    path("<int:course_id>/enroll/", views.enroll, name="enroll"),
    path("<int:course_id>/learn/", views.learn_course, name="learn_course"),
    path("<int:course_id>/lessons/new/", views.lesson_create, name="lesson_create"),
    path("<int:course_id>/lessons/<int:lesson_id>/edit/", views.lesson_edit, name="lesson_edit"),
    path("<int:course_id>/lessons/<int:lesson_id>/delete/", views.lesson_delete, name="lesson_delete"),
    path("<int:course_id>/lessons/<int:lesson_id>/complete/", views.lesson_complete, name="lesson_complete"),
]
