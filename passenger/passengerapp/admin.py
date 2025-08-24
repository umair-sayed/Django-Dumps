from django.contrib import admin
from .models import Passenger
class Passenger_Admin(admin.ModelAdmin):
    list_display=['firstname','lastname','email','rewardpoints']
    search_fields =['lastname']
# Register your models here.
admin.site.register(Passenger,Passenger_Admin)

