from django.db import models
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
# Create your models here.



class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)  # Email is the unique identifier (used as username)
    address = models.TextField()
    photo = models.ImageField(upload_to='teacher_photos/')
    password = models.CharField(max_length=128)  # Store hashed password
    reset_token = models.CharField(max_length=32, blank=True, null=True)

    class Meta:
        db_table = 'teacher'  # Match the exact table name in your database

    def save(self, *args, **kwargs):
        # Hash the password before saving
        if not self.password.startswith('pbkdf2_sha256$'):  # Prevent double hashing
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email  # Email is used as username



# Student Model
class Student(models.Model):
    name = models.CharField(max_length=200, blank=True)
    email = models.EmailField(unique=True)
    roll_number = models.CharField(max_length=50, unique=True)
    date_of_birth = models.DateField()
    password = models.CharField(max_length=128)  # Store hashed password in real implementation

    course = models.CharField(max_length=100, blank=True)
    exam_date = models.DateField(blank=True, null=True)
    exam_time = models.TimeField(blank=True, null=True)
    venue = models.CharField(max_length=200, blank=True)

    reset_token = models.CharField(max_length=32, blank=True, null=True)


    #teacher = models.ForeignKey(User, on_delete=models.CASCADE)  # Linking student to teacher

    #teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)  # Linking student to teacher


    class Meta:
        db_table = 'student'  # Match the exact table name in your database



    def save(self, *args, **kwargs):
        # Hash the password before saving (if not already hashed)
        if not self.password.startswith('pbkdf2_sha256$'):
            self.password = make_password(self.password)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.email  # Use email as the identifier


    #def save(self, *args, **kwargs):
        # Hash the password before saving
        #if not self.password.startswith('pbkdf2_sha256$'):  # Prevent double hashing
            #self.password = make_password(self.password)
        #super().save(*args, **kwargs)

    #def __str__(self):
        #return self.email  # Email is used as username

class Syllabus(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='syllabus/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'exam_syllabus'  # Match the exact table name in your database

    def __str__(self):
        return self.title