from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('student_grades/', views.student_grades, name='student_grades'),
    path('manage-grades/', views.manage_grades, name='manage_grades'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('redirect_user/', views.redirect_user, name='redirect_user'),
    #path('save-grades/', views.save_grades, name='save_grades'),
    #path('teacher/add-grade/', views.teacher_add_grade, name='teacher_add_grade'),
    # ... other paths
    path('manage-grades/', views.manage_grades, name='manage_grades'),
]
