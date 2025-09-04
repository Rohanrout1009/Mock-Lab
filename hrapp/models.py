from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
import os
# Create your models here.
class Raiting(models.Model):
    subject = [
        ('Python','Python'),
        ('Java','Java'),
        ('Django','Django'),
        ('Hiebernate','Hiebernet'),
        ('DotNet','DotNet'),
    ]
    rattings = [
        ('*','*'),
        ('1','1'),
        ('2','2'),
        ('3','3'),
    ]
    slot_id = models.IntegerField()
    student = models.ForeignKey(User, on_delete=models.CASCADE,related_name='ratings', validators=[FileExtensionValidator(['csv'])])
    subject = models.CharField(max_length=50, choices=subject, default='Python')
    communication = models.CharField(max_length=50, choices=rattings, default='*')
    technical = models.CharField(max_length=50, choices=rattings, default='*')
    programming = models.CharField(max_length=50, choices=rattings, default='*')
    remarks = models.CharField(max_length=50)
    conducted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rate')
    conducted_on = models.DateField(auto_now=True, auto_now_add=False)
    
class Scheduling(models.Model):
    
    def name_path_resume(self, filename):
        ext = filename.split('.')[-1]
        filename = f"Slot_{self.Trainer.username}.{ext}"
        return os.path.join("slot", filename)
    
    subject = [
        ('Python','Python'),
        ('Java','Java'),
        ('Django','Django'),
        ('Hiebernate','Hiebernet'),
        ('DotNet','DotNet'),
    ]
    
    slot_id = models.IntegerField(null=True, blank=True)
    students = models.FileField(upload_to=name_path_resume, max_length=100, )
    subject = models.CharField(max_length=50)
    Trainer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='slots')
    Date = models.DateField(auto_now=False, auto_now_add=False)
    Time = models.TimeField(auto_now=False, auto_now_add=False)
    
    def __str__(self):
        return f"{self.trainer.username}"