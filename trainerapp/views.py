from django.shortcuts import render
from trainerapp.forms import *
from django.contrib.auth import authenticate,login,logout
from django.urls import reverse
from django.http import HttpResponse,HttpResponseRedirect
from managerapp.models import *
from django.core.mail import send_mail
import random
# Create your views here.
def trainer_home(request):
    return render(request,'trainertemp/trainer_home.html')

def trainer_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pw = request.POST.get('pw')
        AUO = authenticate(username = un,password=pw)
        if AUO and AUO.is_staff and AUO.is_active:
            PO = EmployeeProfile.objects.get(username=AUO)
            if PO.role == 'Trainer':
                login(request,AUO)
                return HttpResponseRedirect(reverse('trainer_home'))
        else:
            return HttpResponse('Invalid Credentials....')
        
    return render(request,'trainertemp/trainer_login.html')

def trainer_logout(request):
    logout(request)
    return HttpResponseRedirect (reverse('trainer_home'))

def start_mock(request):
    ESMO = RaitingForm()
    d = {'ESMO':ESMO}
    if request.method == 'POST':
        SMO = RaitingForm(request.POST)
        if SMO.is_valid():
            MSMO = SMO.save(commit=False)
            MSMO.conducted_by = request.user
            MSMO.save()
            return HttpResponseRedirect(reverse('trainer_home'))
    return render(request,'trainertemp/startmock.html',d)


def validate(request):
    if request.method == 'POST':
        un = request.POST.get('username')
        if User.objects.filter(username = un).exists():
            otp = random.randint(1000,9999)
            UO = User.objects.get(username = un)
            
            request.session['otp'] = str(otp)
            request.session['username'] = un
            
            message = f"Your OTP for account activation is: {otp}\n NB: This is a system generated email, please do not reply to this email.\n Thanks and Regards, \n\t Teams"
            email = UO.email
            send_mail(
                'Welcome to MockLab',
                message,
               'drashmiranjan36@gmail.com',
               [email],
               fail_silently=False   
            )
            return HttpResponseRedirect(reverse('votp'))
        return HttpResponse("User_Name Invalid....")
    return render(request,'trainertemp/validate.html')

def votp(request):
    if request.method == 'POST':
        otp = request.POST.get('otp')
        votp = request.session.get('otp')
        if otp == votp:
            return HttpResponseRedirect(reverse('forgotpw'))
    return render(request, 'trainertemp/votp.html')

def forgotpw(request):
    if request.method == 'POST':
        PW = request.POST.get('password')
        CPW = request.POST.get('cpassword')
        if PW == CPW:
            un  = request.session.get('username')
            UO = User.objects.get(username = un)
            UO.set_password(PW)
            UO.save()
            return HttpResponseRedirect(reverse('trainer_login'))
    return render(request,'trainertemp/forgotpw.html')
