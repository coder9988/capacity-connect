from django import forms

from .models import Quiz


class QuizForm(forms.ModelForm):
    pass_mark = forms.IntegerField(min_value=0, max_value=100)

    class Meta:
        model = Quiz
        fields = ("title", "description", "pass_mark")
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}


class QuestionForm(forms.Form):
    text = forms.CharField(max_length=500, label="Question")
    option_1 = forms.CharField(max_length=300, label="Option 1")
    option_2 = forms.CharField(max_length=300, label="Option 2")
    option_3 = forms.CharField(max_length=300, label="Option 3")
    option_4 = forms.CharField(max_length=300, label="Option 4")
    correct_option = forms.ChoiceField(
        choices=(("1", "Option 1"), ("2", "Option 2"), ("3", "Option 3"), ("4", "Option 4")),
        widget=forms.RadioSelect,
    )
