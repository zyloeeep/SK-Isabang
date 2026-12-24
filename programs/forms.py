from django import forms

from .models import Program


class ProgramForm(forms.ModelForm):
    class Meta:
        model = Program
        fields = ['title', 'category', 'summary', 'description', 'status', 'is_featured']