from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import logout
from .models import Student
from .forms import StudentForm  
from django.contrib.auth.models import User


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students.html', {'students': students})

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'edit_student.html', {'form': form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

def logout_view(request):
    logout(request)
    return redirect('student_list')
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            # Créer un utilisateur associé
            user = User.objects.create_user(
                username=form.cleaned_data['first_name'],
                email=form.cleaned_data['email']
            )
            student = form.save(commit=False)
            student.user = user
            student.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'student_app/add_student.html', {'form': form})
