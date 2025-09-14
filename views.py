from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import GradeForm
from django.contrib.auth.decorators import login_required
from .decorators import group_required
from .models import Student, Teacher, Grade, Class, Arm, Subject # Import your models
from django.db import IntegrityError
from decimal import Decimal
from django.forms import modelformset_factory
from .forms import GradeScoreForm

@login_required
def home(request):
    context = {
        'user_name': 'Daniel',
        'topics': ['HTML', 'CSS', 'JavaScript', 'Django']
    }
    return render(request, 'home.html', context)

def about(request):
    return render(request, 'about.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('redirect_user')
        else:
            messages.error(request, "Invalid username or password")
    
    return render(request, 'login.html', {'year': datetime.now().year})

def logout_view(request):
    logout(request)
    return redirect('login')


@group_required('Student')
@login_required
def student_grades(request):
    """
    Displays a student's grades by fetching data from the database.
    """
    try:
        # Get the student object linked to the current logged-in user.
        # This assumes you have added a OneToOneField from User to Student.
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        # Handle case where a user is in the 'Student' group but has no linked Student profile
        return render(request, 'error.html', {'message': 'Student profile not found.'})

    # Fetch all grades for the logged-in student
    grades = Grade.objects.filter(student=student).order_by('subject__name', '-date_recorded')

    # To group grades by subject for better display in the template
    grades_by_subject = {}
    for grade in grades:
        if grade.subject.name not in grades_by_subject:
            grades_by_subject[grade.subject.name] = []
        grades_by_subject[grade.subject.name].append(grade)

    context = {
        'student': student,
        'grades_by_subject': grades_by_subject,
    }
    return render(request, 'student_grades.html', context)


@group_required('Teacher')
@login_required
def manage_grades(request):
    teacher = Teacher.objects.get(user=request.user)
    students = Student.objects.filter(
        current_class=teacher.assigned_class,
        current_arm=teacher.assigned_arm
    ).order_by('first_name')
    subjects = teacher.assigned_subjects.all().order_by('name')

    selected_subject_id = request.GET.get('subject')
    selected_subject = None
    formset = None

    if selected_subject_id:
        selected_subject = Subject.objects.get(id=selected_subject_id)
        GradeFormSet = modelformset_factory(Grade, form=GradeScoreForm, extra=0)
        for student in students:
            Grade.objects.get_or_create(student=student, subject=selected_subject)
        queryset = Grade.objects.filter(subject=selected_subject, student__in=students)
        if request.method == 'POST':
            formset = GradeFormSet(request.POST, queryset=queryset)
            if formset.is_valid():
                formset.save()
                messages.success(request, "Grades saved successfully!")
                return redirect(f'{request.path}?subject={selected_subject_id}')
        else:
            formset = GradeFormSet(queryset=queryset)

    context = {
        'teacher': teacher,
        'students': students,
        'subjects': subjects,
        'selected_subject': selected_subject,
        'formset': formset,
    }
    return render(request, 'manage_grades.html', context)


@group_required('Admin')
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

@login_required
def redirect_user(request):
    print("User is authenticated:", request.user.is_authenticated)
    print("User groups:", request.user.groups.all())

    if request.user.groups.filter(name='Student').exists():
        print("Redirecting to student_grades")
        return redirect('student_grades')
    elif request.user.groups.filter(name='Teacher').exists():
        return redirect('manage_grades')     
    elif request.user.groups.filter(name='Admin').exists():
        print("Redirecting to admin_dashboard")
        return redirect('admin_dashboard')
    
    print("No specific group found. Redirecting to home.")
    return redirect('home')


@group_required('Teacher')
@login_required
def teacher_add_grade(request):
    """ Teachers enter grades (CA1, CA2, Exam) """
    if not hasattr(request.user, 'teacher'):
        messages.error(request, "Only teachers can add grades.")
        return redirect('home')

    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Grade recorded successfully!")
            return redirect('teacher_add_grade')
    else:
        form = GradeForm()

    return render(request, 'teacher_add_grade.html', {'form': form})