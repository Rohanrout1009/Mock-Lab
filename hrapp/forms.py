from django import forms 
from hrapp.models import *

class ScheduleingForm(forms.ModelForm):
    class Meta:
        model = Scheduling
        exclude = ['slot_id']
        