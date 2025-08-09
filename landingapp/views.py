from urllib import request

from django.shortcuts import render,redirect
from .models import *


# Create your views here.
def index(request):
    return render(request,'index.html')

def starterpage(request):
    return render(request,'starter-page.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        mycontact=Contact(
            name = request.POST.get('name'),
            email = request.POST.get('email'),
            subject = request.POST.get('subject'),
            message = request.POST.get('message'),

        )
        mycontact.save()
        return redirect('/')
    else:

         return render(request, 'contact.html')

def features(request):
    return render(request, 'features.html')

def services(request):
    return render(request, 'services.html')

def pricing(request):
    return render(request, 'pricing.html')

def servicedetails(request):
    return render(request, 'service-details.html')

def schedule(request):
    if request.method == "POST":
       myschedule=Schedule(
            fname = request.POST['fname'],
            lname = request.POST['lname'],
            email = request.POST['email'],
            phone = request.POST['phone'],
           occupation = request.POST['occupation'],
            subject = request.POST['subject'],



       )
       myschedule.save()
       return redirect('/')
    else:

        return render(request,'schedule.html')