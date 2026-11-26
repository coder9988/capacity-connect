from django import forms

from .models import Resource


class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ("title", "description", "url")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
