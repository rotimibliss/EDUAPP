from django import forms
from .models import Grade

class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['student', 'subject', 'grade_term', 'ca1', 'ca2', 'exam']

class GradeScoreForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['ca1', 'ca2', 'exam', 'grade_term']