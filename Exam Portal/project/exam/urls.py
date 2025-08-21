from django.urls import path
from . import views
from .views import user_login, admin_dashboard, teacher_dashboard, student_dashboard, teacher_registration, register_student, hall_ticket_upload, hall_ticket_login,hall_ticket_preview,forgot_password, reset_password,upload_syllabus, syllabus_list

urlpatterns = [
    path('', user_login, name='login'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('teacher-dashboard/', teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/', student_dashboard, name='student_dashboard'),
    path('admin_dashboard/registration_form/', teacher_registration, name='teacher_registration'),
    path('admin_dashboard/hall-ticket-upload/', hall_ticket_upload, name='hall_ticket_upload'),
    path('teacher_dashboard/register-student/', register_student, name='register_student'),
    path('student_dashboard/hall-ticket-login/', hall_ticket_login, name='hall_ticket_login'),
    path('student_dashboard/hall-ticket-login/hall_ticket_preview', hall_ticket_preview, name='hall_ticket_preview'),
    
    path('forgot-password/', forgot_password, name='forgot_password'),
    path('reset-password/<str:token>/', reset_password, name='reset_password'),

    path('upload/', upload_syllabus, name='upload_syllabus'),
    path('syllabus/', syllabus_list, name='syllabus_list'),
]
