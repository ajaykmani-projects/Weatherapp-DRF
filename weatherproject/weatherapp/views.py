from django.shortcuts import render
from .serializers import *
from .models import *

# Create your views here.


import requests


def get_weather(request):
    weather= {}
    if 'city' in request.GET:
        city=request.GET['city']
        api_key='5dc5caf04b709edd4f7b51e1d45b7262'
        url=f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}'

        response=requests.get(url)
        response.raise_for_status()
        data=response.json()
        temperature_k=data['main']['temp']
        temp_c= temperature_k - 275-15
        weather={
            'city':city,
            'temperature':round(temp_c),
            'description':data['weather'][0]['description'],
            'icon':data['weather'][0]['icon']
        }


    return render(request,'weather1.html',{'weather':weather})




