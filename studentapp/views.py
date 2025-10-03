from django.shortcuts import render
from studentapp.forms import *
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.contrib.auth import authenticate,login,logout
import random
from django.core.mail import send_mail

# Create your views here.
def home(request):
    return render(request,'studenttemp/home.html')
def student_home(request):
    un = request.session.get('username')
    if un:
        UO = User.objects.get(username = un)
        PO = StudentProfile.objects.get(username=UO)
        d = {'PO':PO}
        return render(request,'studenttemp/student_home.html',d)
    return render(request,'studenttemp/student_home.html')

def student_register(request):
    ESUFO = StudentUser()
    ESPFO = StudentProfileForm()
    d = {'ESUFO':ESUFO,'ESPFO':ESPFO}
    if request.method == 'POST'and request.FILES:
            SUFO = StudentUser(request.POST)
            SPFO = StudentProfileForm(request.POST, request.FILES)
            if SUFO.is_valid() and SPFO.is_valid():
                pw = SUFO.cleaned_data.get('password')
                MSUFO = SUFO.save(commit=False)
                MSUFO.set_password(pw)
                MSUFO.save()
                
                MSPFO = SPFO.save(commit=False)
                MSPFO.username = MSUFO
                MSPFO.save()
                return HttpResponseRedirect(reverse('student_login'))
    return render(request,'studenttemp/student_register.html',d)

def student_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pw = request.POST.get('pw')
        AUO = authenticate(username = un, password = pw)
        if AUO:
            login(request,AUO)
            request.session['username'] = un
            return HttpResponseRedirect(reverse('student_home'))
        else:
            return HttpResponse('Invalid credentials.....')
    return render(request,'studenttemp/student_login.html')

def student_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('student_home'))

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
               'rohanrout001@gmail.com',
               [email],
               fail_silently=False   
            )
            return HttpResponseRedirect(reverse('votp'))
        return HttpResponse("User_Name Invalid....")
    return render(request,'studenttemp/validate.html')

def votp(request):
    if request.method == 'POST':
        otp = request.POST.get('otp')
        votp = request.session.get('otp')
        if otp == votp:
            return HttpResponseRedirect(reverse('forgotpw'))
    return render(request, 'studenttemp/votp.html')

def forgotpw(request):
    if request.method == 'POST':
        PW = request.POST.get('password')
        CPW = request.POST.get('cpassword')
        if PW == CPW:
            un  = request.session.get('username')
            UO = User.objects.get(username = un)
            UO.set_password(PW)
            UO.save()
            return HttpResponseRedirect(reverse('student_login'))
    return render(request,'studenttemp/forgotpw.html')