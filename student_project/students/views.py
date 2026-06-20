from django.shortcuts import render, redirect
from .models import Student

# CREATE
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        Student.objects.create(name=name, age=age, course=course)
        return redirect('view_students')
    return render(request, 'students/add.html')

# READ
def view_students(request):
    students = Student.objects.all()
    return render(request, 'students/view.html', {'students': students})

# UPDATE
def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.save()
        return redirect('view_students')
    return render(request, 'students/update.html', {'student': student})

# DELETE
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('view_students')

# Create your views here.
