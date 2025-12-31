from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import logout
from .models import Student
from .forms import StudentForm

def student_list(request):
    students = Student.objects.all()
    return render(request, "students.html", {"students": students})
    
def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        grade = request.POST.get("grade")

        user = User.objects.create_user(username=name, email=email, password="default123")

        student = Student.objects.create(user=user, grade=grade)

        return redirect("student_list")

    return render(request, "add_student.html")

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "edit_student.html", {"form": form, "student": student})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    user = student.user
    student.delete()
    user.delete()
    return redirect("student_list")

def logout_view(request):
    logout(request)
    return redirect("student_list")
