from django.db import models
from django.contrib.auth.models import User

class Class(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "Classes"

    def __str__(self):
        return self.name


class Arm(models.Model):
    name = models.CharField(max_length=5, unique=True)

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(unique=True, null=True, blank=True)
    phone = models.CharField(max_length=20, unique=True, null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    date_joined = models.DateField( null=True, blank=True)
    assigned_class = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True, blank=True)
    assigned_arm = models.ForeignKey(Arm, on_delete=models.SET_NULL, null=True, blank=True)
    
    # New: ManyToManyField to link a teacher to multiple subjects
    assigned_subjects = models.ManyToManyField(Subject, related_name='teachers', blank=True)


    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100 , null=True, blank=True)
    admission_number = models.CharField(max_length=20, unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    date_admitted = models.DateField(null=True, blank=True)
    current_class = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True, blank=True)
    current_arm = models.ForeignKey(Arm, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    ca1 = models.DecimalField(max_digits=5, decimal_places=2, default=0)   # CA1 out of 20
    ca2 = models.DecimalField(max_digits=5, decimal_places=2, default=0)   # CA2 out of 20
    exam = models.DecimalField(max_digits=5, decimal_places=2, default=0)  # Exam out of 60
    grade_term = models.CharField(max_length=50, null=True, blank=True)    # If you still need term info
    date_recorded = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'subject', 'grade_term')

    def total_score(self):
        return self.ca1 + self.ca2 + self.exam

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.grade_term}"
