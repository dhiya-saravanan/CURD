
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        reg_no = request.POST['reg_no']
        department = request.POST['department']

        Student.objects.create(
            name=name,
            email=email,
            reg_no=reg_no,
            department=department
        )
        return redirect('/')

    students = Student.objects.all()
    return render(request, 'students/home.html', {'students': students})


def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.reg_no = request.POST['reg_no']
        student.department = request.POST['department']
        student.save()
        return redirect('/')

    return render(request, 'students/update.html', {'student': student})


def delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()

    return redirect('/')
