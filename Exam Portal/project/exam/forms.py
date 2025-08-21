from django import forms
from django.contrib.auth.hashers import make_password
from .models import Teacher
from django.core.exceptions import ValidationError
from .models import Student


class LoginForm(forms.Form):
    email = forms.EmailField(
        max_length=100,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter Email'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'})
    )
    role = forms.ChoiceField(choices=[('Login as', 'Login as'), ('admin', 'Admin'), ('teacher', 'Teacher'), ('student', 'Student')],
                             widget=forms.Select(attrs={'class': 'form-control'}))


class TeacherRegistrationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'}),
        required=True
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'}),
        required=True
    )

    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'email', 'address', 'photo', 'password']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Address'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        # Check if password and confirm password match
        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        
        return cleaned_data

    def save(self, commit=True):
        teacher = super().save(commit=False)
        teacher.username = teacher.email  # Set username as email
        
        # Hash the password before saving
        if not teacher.password.startswith(('pbkdf2_sha256$', 'argon2$', 'bcrypt$', 'sha1$')):  
            teacher.password = make_password(self.cleaned_data['password'])  # Hash the password
        
        if commit:
            teacher.save()  # Save the teacher object with the hashed password
        return teacher


# Student Registration Form
class StudentRegistrationForm(forms.ModelForm):
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter First Name'}),
        required=True
    )
    last_name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Last Name'}),
        required=True
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'}),
        required=True
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'}),
        required=True
    )
    class Meta:
        model = Student
        fields = ['first_name','last_name','email', 'roll_number', 'date_of_birth', 'password']
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Roll Number'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'placeholder': 'date of birth'}),
        } 

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        # Check if password and confirm password match
        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match")

        return cleaned_data

    def save(self, commit=True):
        student = super().save(commit=False)
        # Combine first_name and last_name into name before saving
        student.name = f"{self.cleaned_data['first_name']} {self.cleaned_data['last_name']}"
        student.password = self.cleaned_data['password']  # Store password (Consider hashing!)
        
        if commit:
            student.save()
        return student


from django import forms
from .models import Student

class HallTicketUploadForm(forms.Form):
    name = forms.CharField(max_length=200, required=False)
    roll_number = forms.CharField(max_length=50, required=True)
    course = forms.CharField(max_length=100, required=True)
    exam_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), required=True)
    exam_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}), required=True)  # Use TimeField for time input
    venue = forms.CharField(max_length=255, required=True)

class HallTicketLoginForm(forms.Form):
    roll_number = forms.CharField(max_length=50)
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))


from django import forms

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(label='Email', required=True)
    role = forms.ChoiceField(choices=[('teacher', 'Teacher'), ('student', 'Student')], required=True)

class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(widget=forms.PasswordInput, required=True)
    confirm_password = forms.CharField(widget=forms.PasswordInput, required=True)


from django import forms
from .models import Syllabus

class SyllabusUploadForm(forms.ModelForm):
    class Meta:
        model = Syllabus
        fields = ['title', 'file']
