from django import forms
from django.contrib.auth.models import User
from .models import Student

class StudentForm(forms.ModelForm):
    first_name = forms.CharField(label='Nom', max_length=150)
    email = forms.EmailField(label='Email')

    class Meta:
        model = Student
        fields = ['grade']  # Seul le champ grade appartient au modèle Student

    def __init__(self, *args, **kwargs):
        super(StudentForm, self).__init__(*args, **kwargs)
        if self.instance and self.instance.user:
            self.fields['first_name'].initial = self.instance.user.username
            self.fields['email'].initial = self.instance.user.email

    def save(self, commit=True):
        students = super(StudentForm, self).save(commit=False)
        user = students.user
        user.username = self.cleaned_data['first_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            students.save()
        return students
