from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import connection
from django.http import HttpResponse
from django.contrib.auth.hashers import check_password
from .forms import LoginForm, TeacherRegistrationForm
from .models import Teacher
from django.views.decorators.csrf import csrf_exempt

from .forms import StudentRegistrationForm
from .models import Student

from .forms import HallTicketUploadForm
from django.contrib.auth.hashers import make_password


# Create your views here.

# Login View
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            selected_role = form.cleaned_data['role']

            with connection.cursor() as cursor:
                if selected_role == 'admin':
                    cursor.execute("SELECT * FROM admin WHERE email=%s", [email])
                    user = cursor.fetchone()  # Get the user based on email
                    if user and user[2] == password:  # Assuming password is at index 2 for admin
                        return redirect('admin_dashboard')  # Admin login successful
                elif selected_role == 'teacher':
                    cursor.execute("SELECT * FROM teacher WHERE email=%s", [email])
                    user = cursor.fetchone()
                    if user and check_password(password, user[4]):  # Check hashed password for teacher
                        return redirect('teacher_dashboard')
                elif selected_role == 'student':
                    cursor.execute("SELECT * FROM student WHERE email=%s", [email])
                    user = cursor.fetchone()
                    if user and check_password(password, user[5]):  # Check hashed password for student
                        return redirect('student_dashboard')
                else:
                    user = None

            if not user:
                messages.error(request, "Invalid email or password.")

    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


@csrf_exempt  # Disable CSRF for testing in Postman
# Teacher Registration View
def teacher_registration(request):
    if request.method == 'POST':
        form = TeacherRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse("Teacher registered successfully!")
    else:
        form = TeacherRegistrationForm()
    
    return render(request, 'registration_form.html', {'form': form})


def register_student(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            # Create the student object without saving yet
            student = form.save(commit=False)

            # Combine first name and last name into the name field
            student.name = f"{form.cleaned_data['first_name']} {form.cleaned_data['last_name']}"

            # Storing the password (hashing should already be handled in the model)
            student.password = form.cleaned_data['password']

            # Assigning logged-in teacher to the student
            student.teacher = request.user  # Assuming the teacher is the logged-in user

            # Save the student object
            student.save()

            # Return success response or redirect to another page
            return HttpResponse("Student registered successfully!")
            # messages.success(request, "Student registered successfully!")
            # return redirect('student_dashboard')  # Redirect to student dashboard after successful registration
    else:
        form = StudentRegistrationForm()

    return render(request, 'register-student.html', {'form': form})

#hall ticket
# Hall ticket upload view
def hall_ticket_upload(request):
    if request.method == 'POST':
        form = HallTicketUploadForm(request.POST)
        if form.is_valid():
            roll_number = form.cleaned_data['roll_number']
            try:
                # Get the student with the given roll number
                student = Student.objects.get(roll_number=roll_number)

                # Update the hall ticket information
                student.course = form.cleaned_data['course']
                student.exam_date = form.cleaned_data['exam_date']
                student.exam_time = form.cleaned_data['exam_time']
                student.venue = form.cleaned_data['venue']

                # Save the updated student record with hall ticket information
                student.save()
                return HttpResponse("Hall Ticket Generated successfully!")
                #messages.success(request, "Hall Ticket Generated Successfully!")
                #return redirect('hall_ticket_success')  # Redirect to success page after saving
            except Student.DoesNotExist:
                messages.error(request, "Student with this Roll number does not exist.")
                return redirect('hall_ticket_upload')  # Redirect back to hall ticket upload page if student not found
        else:
            # Form is not valid, handle errors
            messages.error(request, "Please correct the errors in the form.")
            return render(request, 'upload-hall-ticket.html', {'form': form})

    else:
        form = HallTicketUploadForm()

    return render(request, 'upload-hall-ticket.html', {'form': form})


from django.shortcuts import render, redirect
from .forms import HallTicketLoginForm
from .models import Student

def hall_ticket_login(request):
    if request.method == "POST":
        form = HallTicketLoginForm(request.POST)
        if form.is_valid():
            roll_number = form.cleaned_data['roll_number']
            date_of_birth = form.cleaned_data['date_of_birth']
            
            try:
                student = Student.objects.get(roll_number=roll_number, date_of_birth=date_of_birth)
                request.session['student_id'] = student.id  # Store student ID in session
                return redirect('hall_ticket_preview')  # Redirect to hall ticket preview
            except Student.DoesNotExist:
                form.add_error(None, "Invalid Roll Number or Date of Birth")
    else:
        form = HallTicketLoginForm()

    return render(request, 'hall-ticket-login.html', {'form': form})

def hall_ticket_preview(request):
    if 'student_id' not in request.session:
        return redirect('hall_ticket_login')  # Redirect to hall ticket login if not logged in

    student = Student.objects.get(id=request.session['student_id'])
    return render(request, 'hall_ticket_preview.html', {'student': student})

# Dashboard Views
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

def teacher_dashboard(request):
    return render(request, 'teacher-dashboard.html')

def student_dashboard(request):
    return render(request, 'student-dashboard.html')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.hashers import make_password
from django.utils.crypto import get_random_string
from django.http import HttpResponse
from .models import Teacher, Student
from .forms import ForgotPasswordForm, ResetPasswordForm

def forgot_password(request):
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            role = form.cleaned_data['role']
            
            user = Teacher.objects.filter(email=email).first() if role == 'teacher' else Student.objects.filter(email=email).first()
            
            if user:
                reset_token = get_random_string(length=32)
                user.reset_token = reset_token
                user.save()
                reset_link = f"/reset-password/{reset_token}/"
                return render(request, 'reset_link.html', {'reset_link': reset_link})
            else:
                return HttpResponse("User not found")
    else:
        form = ForgotPasswordForm()
    
    return render(request, 'forgot_password.html', {'form': form})

def reset_password(request, token):
    user = Teacher.objects.filter(reset_token=token).first() or Student.objects.filter(reset_token=token).first()
    if not user:
        return HttpResponse("Invalid or expired token")
    
    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['new_password']
            confirm_password = form.cleaned_data['confirm_password']
            
            if new_password != confirm_password:
                return HttpResponse("Passwords do not match")
            
            user.password = make_password(new_password)
            user.reset_token = None
            user.save()
            return HttpResponse("Password successfully reset")
    else:
        form = ResetPasswordForm()
    
    return render(request, 'reset_password.html', {'form': form})


from .forms import SyllabusUploadForm
from .models import Syllabus

def upload_syllabus(request):
    if request.method == 'POST':
        form = SyllabusUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('syllabus_list')  # Redirect to a list view
    else:
        form = SyllabusUploadForm()
    return render(request, 'upload_syllabus.html', {'form': form})

#########################################################################################################################

def syllabus_list(request):
    syllabus_files = Syllabus.objects.all()
    return render(request, 'syllabus_list.html', {'syllabus_files': syllabus_files})