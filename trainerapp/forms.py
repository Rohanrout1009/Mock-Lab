from django import forms 
from hrapp.models import *

class RaitingForm(forms.ModelForm):
    class Meta:
        model = Raiting
        exclude = ['conducted_by']
        