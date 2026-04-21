import random   # ✅ correct import

from django.shortcuts import render, redirect
from .models import *
from django.core.mail import send_mail
from django.contrib import messages


def index(req):
    return render(req, 'index.html')


def demo(req):
    return render(req, 'demo.html')


def login(req):
    if req.method=='POST':
        Email=req.POST.get('email')
        Password=req.POST.get('password')
        if Email=='admin@gmail.com' and Password=='admin':
            a_data={
                'id':1,
                'name':'Admin',
                'email':'admin@gmail.com',
                'password':'admin',
                'image':'image/image.jpg',
            }
            req.session['a_data']=a_data
            return redirect('admindashboard')
        users = User.objects.filter(Email=Email).first()
        if users:
            if users.Password==Password:
             req.session['user_id']=users.id
             req.session['user_name']=users.Name
             return redirect('userdashboard') 
            else:
                return render(req,'login.html',{'error':'Wrong Password'})
        else:
            return render(req,'login.html',{'error':'Email not Registered'})
    return render(req,'login.html')



def logout(req):
    req.session.flush()
    return redirect('login')

def home(req):
    return render(req, 'home.html')


def forget(req):
    if req.method == 'POST':
        e = req.POST.get('email')
        user_data = User.objects.filter(Email=e)
        if not user_data:
            msg = "please enter valid email"
            return render(req, 'forget.html', {'msg': msg})
        else:
            otp = random.randint(100000, 999999)
            req.session['otp'] = otp
            req.session['email'] = e
            send_mail(
                'OTP from Django Server',
                f'Your forgot password OTP is {otp}',
                'from@gmail.com',
                [e]
            )
            return redirect('changepass')
    return render(req, 'forget.html')

# ✅ Register
def Register(req):
    if req.method == 'POST':
        print(req.POST)  # 🔍 debug ke liye

        n = req.POST.get('Name')
        e = req.POST.get('Email')
        p = req.POST.get('Password')
        cp = req.POST.get('CPassword')

        # 🛑 safety check
        if not n or not e or not p or not cp:
            return render(req, 'Register.html', {'msg': 'All fields required'})

        if User.objects.filter(Email=e).exists():
            return render(req, 'Register.html', {'msg': 'Email already exists'})

        if p != cp:
            return render(req, 'Register.html', {'pmsg': 'Passwords do not match'})

        User.objects.create(
            Name=n,
            Email=e,
            Password=p,
            CPassword=cp
        )

        return redirect('login')

    return render(req, 'Register.html')

    

def changepass(req):
    return render(req, 'changepass.html')

def reset(req):
    if req.method == 'POST':
        otp = req.POST.get('otp')
        password = req.POST.get('password')
        cpassword = req.POST.get('cpassword')
        
        session_otp = str(req.session.get('otp'))
        session_email = req.session.get('email')
        
        if otp and otp == session_otp:
            if password == cpassword:
                u = User.objects.get(Email=session_email)
                u.Password = password
                u.CPassword = cpassword
                u.save()
                req.session.flush() # clear session after reset
                return redirect('login')
            else:
                return render(req, 'changepass.html', {'msg': 'Passwords do not match'})
        else:
            return render(req, 'changepass.html', {'msg': 'Invalid OTP'})
    return redirect('changepass')




    

# userdashboard
# def userdashboard(req):
#         if 'user_id' in req.session:
#             x = req.session.get('user_id')
#             userdata= user.objects.get(id=x)
#             return render(req,'userdashboard.html',{'data':userdata})
#         return redirect('login')

def userdashboard(req):
    return render(req, 'userdashboard.html')




# admin dashboard
def admindashboard(req):
    return render(req, 'admindashboard.html')

# def admindashboard(req):
#     if 'a_data' in req.session:
#         a_data = req.session.get('a_data')
#         return render(req,'admindashboard.html',{'data':a_data})
#     else:
#         return redirect('login')
