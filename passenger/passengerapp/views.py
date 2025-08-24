from django.shortcuts import render
from .models import Passenger

def passenger_data(request):
    data_passengers=Passenger.objects.all()
    pass_dict={'data_passengers':data_passengers}
    return render(request,'app.html',pass_dict)


# Create your views here.
