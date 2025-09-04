from django import forms 
from managerapp.models import *

class EmployeeUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name','last_name','email']
        

class EmployeeProfileForm(forms.ModelForm):
    class Meta:
        jobroles = [
            ('Trainer', 'Trainer'),
            ('HR', 'HR')
        ]
        model = EmployeeProfile
        exclude = ['username']
        widgets = {'role': forms.RadioSelect(choices=jobroles)}
        