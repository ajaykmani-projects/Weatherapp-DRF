from django.urls import path
from .views import *

urlpatterns=[
path('getweather/',get_weather)
]