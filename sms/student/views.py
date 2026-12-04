from django.shortcuts import render, redirect
from django.http import HttpResponse, request
from .forms import StudentForm
# from sms import student
from .models import Student, Course
from django.contrib.auth.decorators import login_required

# Create your views here.
student_data = [
    {'name':'rahu','age':19,'course':'MERN'},
    {'name':'viki','age':20,'course':'Python'},
    {'name':'Akhil','age':20,'course':'Flutter'},
]
def home(request):
    print(request.user.is_authenticated)
    return render(request, 'student/index.html')
def about(request):
    return render(request, 'student/about.html')

def students(request):
    if request.user.is_authenticated:
        student_data = Student.objects.all()
        courses = Course.objects.all()
        course_id = request.GET.get('course', None)
        if course_id:
            course = Course.objects.get(id=course_id)
            student_data = Student.objects.filter(course=course)
        return render(request, 'student/students.html', {'students': student_data, 'courses': courses})
    else:
        return redirect('home')
    
def get_student(request, id):
    std = Student.objects.get(id=id)
    return render(request, 'student/student.html', {'student': std})

def get_student_using_name(request, name):
    std = None
    # for student in student_data:
    #     if student['name'] == name:
    #         std = student
    return render(request, 'student/student.html', {'student': std})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm()
    return render(request, 'student/add_student.html', {'form': form})

def delete_student(request, id):
    std = Student.objects.get(id=id)
    std.delete()
    return redirect('students')

def edit_student(request, id):
    std = Student.objects.get(id=id)
    if request.method == 'POST':
        std.name = request.POST['name']
        std.age = int(request.POST['age'])
        std.course = request.POST['course']
        std.save()
        return redirect('students')
    return render(request, 'student/edit_student.html', {'std': std})
