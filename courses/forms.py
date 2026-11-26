from django import forms

from .models import Course, Lesson


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ("title", "description", "category", "duration_hours", "difficulty", "thumbnail_url", "competencies", "is_published")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "competencies": forms.CheckboxSelectMultiple(),
        }


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ("title", "description", "content", "resource_url", "order")
        widgets = {"content": forms.Textarea(attrs={"rows": 6})}
