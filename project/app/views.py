from django.shortcuts import render, redirect
from .models import user
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
def index(req):
    return render(req, 'index.html')
def last(req):
    return render(req, 'last.html')
def home(req):
    return render(req, 'home.html')

def Register(request):
    return render(request, "Register.html")

def Register(req):
    if req.method == 'POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        c=req.POST.get('contact')
        p=req.POST.get('password')
        cp=req.POST.get('CPassword')
        user = user.objects.filter(Email=e)
        print(user)
        if not user:
            if p == cp:
                user.objects.create(
                    Name=n,
                    Email=e,
                    contact=c,
                    Password=p,
                    CPassword=cp,
                )
                return redirect  ('Login')
            else:
                msg = "Password and confirm not matched"
                userdata = {'name':n,'contact':c,'Email':e}
                return render(req,'Register.html',{'pmsg':msg,'data':userdata})
        
        else:
            msg='This email already exist'
            return render(req,'Register.html',{'msg':msg})
    
    return render(req,'Register.html')
    return redirect('register')
