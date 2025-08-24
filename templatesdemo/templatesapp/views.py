from django.shortcuts import render

# Create your views here.
def calling_temp(request):
    mydict = {"name":"Umi"}
    return render(request,'templatesapp/firsttemplate.html',context=mydict)