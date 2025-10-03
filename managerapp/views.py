from django.shortcuts import render
from managerapp.forms import *
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
import random
from django.core.mail import send_mail
# Create your views here.

def manager_home(request):
    return render(request,'managertemp/manager_home.html')

def mghome(request):
    return render(request,'managertemp/mghome.html')

def manager_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pw = request.POST.get('pw')
        AUO = authenticate(username = un, password = pw)
        if AUO and AUO.is_active and AUO.is_staff:
            if AUO.is_superuser:
                login(request, AUO)
                request.session['adminuser'] = un
                return HttpResponseRedirect(reverse('add_emp'))
        else:
            return HttpResponse('Invalid credententials.....')     
    return render(request, 'managertemp/manager_login.html')

def manager_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('manager_home'))

def add_emp(request):
    EEUFO = EmployeeUserForm()
    EEPO = EmployeeProfileForm()
    d = {'EEPO':EEPO, 'EEUFO':EEUFO}
    if request.method == 'POST':
        EUFO = EmployeeUserForm(request.POST)
        EPFO = EmployeeProfileForm(request.POST)
        if EUFO.is_valid() and EPFO.is_valid():
            un = f"{EUFO.cleaned_data.get('first_name')}{EPFO.cleaned_data.get('pno')[::-4]}"
            pw = f"{random.randint(10000,10000000)}"
            
            MEUFO = EUFO.save(commit=False)
            MEUFO.username = un
            MEUFO.set_password(pw)
            MEUFO.is_staff = True # Here the manager give the permission staff status for trainer and hr
            MEUFO.save()
            
            MEUPO = EPFO.save(commit=False)
            MEUPO.username = MEUFO
            MEUPO.save()
            
            message = f"Welcome your username is {un},\nYour registration was successful.\nYour Password for account activation is: {pw}"
            email = EUFO.cleaned_data.get('email')
            send_mail(
                'Welcome to Mocklabs',
                message,
               'rohanrout001@gmail.com',
               [email],
               fail_silently=False   
            )
            return HttpResponseRedirect(reverse('manager_home'))
        return HttpResponse("Invalid credentials.....")
    return render(request,'managertemp/add_emp.html',d)
