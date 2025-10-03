from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator #! here we can validate our resume or any fileFormat
import os  #! here we change the given name 

# Create your models here.

class StudentProfile(models.Model):
    courses = [
        ('Python Fullstack Development', 'Python Fullstack Development'),
        ('Java Fullstack Development', 'Java Fullstack Development'),
        ('MERN Fullstack Development', 'MERN Fullstack Development'),
        ('Fullstack Testing', 'Fullstack Testing')
    ]
    #! Here this function is used to change the name of pdf file which user give
    def get_upload_path(self,filename):
        ext = filename.split('.')[-1]
        filename = f"{self.username.first_name}_{self.username.last_name}_resume.{ext}"
        return os.path.join('students_resumes',filename)
    
    username = models.ForeignKey(User, on_delete=models.CASCADE)
    pno = models.CharField(max_length=50)
    add = models.TextField()
    course = models.CharField(max_length=50, choices=courses, default='Python Fullstack Development')
    profile_pic = models.ImageField(upload_to='students_profiles/')
    resume = models.FileField(upload_to=get_upload_path, validators=[(FileExtensionValidator(['pdf','docx']))])

