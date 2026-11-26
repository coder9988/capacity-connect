from django.urls import path

from . import views

urlpatterns = [path("", views.competency_list, name="competency_list")]
