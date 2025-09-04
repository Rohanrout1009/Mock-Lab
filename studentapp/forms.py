from django import forms
from studentapp.models import *

class StudentUser(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name','last_name','email','username','password']
        help_texts = {'username':''}
        
class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        exclude = ['username']
        