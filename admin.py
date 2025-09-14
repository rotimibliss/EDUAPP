from django.contrib import admin
from .models import Student, Teacher, Class, Arm, Grade, Subject

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'admission_number', 'current_class', 'current_arm', 'date_admitted')
    list_filter = ('current_class', 'current_arm', 'gender')
    search_fields = ('first_name', 'last_name', 'admission_number')


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'assigned_class', 'assigned_arm', 'date_joined')
    list_filter = ('assigned_class', 'assigned_arm', 'gender')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    filter_horizontal = ('assigned_subjects',)  # This gives a nice widget for ManyToMany

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'ca1', 'ca2', 'exam', 'grade_term', 'date_recorded')
    list_filter = ('subject', 'grade_term')
    search_fields = ('student__first_name', 'student__last_name', 'subject__name')

admin.site.register(Class)
admin.site.register(Arm)
admin.site.register(Subject)