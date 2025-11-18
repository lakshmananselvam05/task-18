from django.urls import path
from .views import *

urlpatterns=[
    path('stud/',student_detilas,name='stud')
    
]