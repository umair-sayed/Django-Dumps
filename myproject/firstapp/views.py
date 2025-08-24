from django.shortcuts import render
from django.http import HttpResponse
import datetime

# Create your views here.
def display(request):
    return HttpResponse("<hi>Hi I am Umair</h1>")

def date_view(request):
    return HttpResponse("Current Date and Time is " + str(datetime.datetime.now()))