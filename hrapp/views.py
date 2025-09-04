from django.shortcuts import render
from django.contrib.auth import authenticate, login,logout
from managerapp.models import *
from django.http import HttpResponseRedirect,HttpResponse
from django.urls import reverse
from hrapp.forms import *
import random
from django.core.mail import send_mail
# Create your views here.
def hr_home(request): 
    return render(request,'hrtemp/hr_home.html')

def hr_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pw = request.POST.get('pw')
        AUO = authenticate(username = un,password=pw)
        if AUO and AUO.is_staff and AUO.is_active:
            PO = EmployeeProfile.objects.get(username=AUO)
            if PO.role == 'HR':
                login(request,AUO)
                return HttpResponseRedirect(reverse('hr_home'))
        else:
            return HttpResponse('Invalid Credentials....')
            
    return render(request,'hrtemp/hr_login.html')

def hr_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('hr_home'))

def validateun(request):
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
    return render(request,'hrtemp/validateun.html')

def votp(request):
    if request.method == 'POST':
        otp = request.POST.get('otp')
        votp = request.session.get('otp')
        if otp == votp:
            return HttpResponseRedirect(reverse('forgotpw'))
    return render(request, 'hrtemp/votp.html')

def forgotpw(request):
    if request.method == 'POST':
        PW = request.POST.get('password')
        CPW = request.POST.get('cpassword')
        if PW == CPW:
            un  = request.session.get('username')
            UO = User.objects.get(username = un)
            UO.set_password(PW)
            UO.save()
            return HttpResponseRedirect(reverse('hr_login'))
    return render(request,'hrtemp/forgotpw.html')

def schedule_mock(request):
    ESFO = ScheduleingForm()
    d = {'ESFO':ESFO}
    if request.method == 'POST' and request.FILES:
        SMFO = ScheduleingForm(request.POST)
        if SMFO.is_valid():
            SMFO.save()
            return HttpResponseRedirect(reverse('hr_homepage'))
        return HttpResponse('<h1> Please enter the valid data </h1>')
    return render(request, 'hrtemp/schedule.html',d)
