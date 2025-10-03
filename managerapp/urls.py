from django.urls import path
from managerapp.views import *

urlpatterns = [
    path('manager_home/', manager_home, name='manager_home'),
    path('mghome/', mghome, name='mghome'),
    path('manager_login/', manager_login, name='manager_login'),
    path('manager_logout/', manager_logout, name='manager_logout'),
    path('add_emp/', add_emp, name='add_emp'),
    
]

