from django.shortcuts import render
from django.http import HttpResponse

# Create your tests here.
def show_quote(request):
    return HttpResponse("<b>Umair is now old but also gold</b>")
# Create your views here.
