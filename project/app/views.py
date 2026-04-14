import random   # ✅ correct import

from django.shortcuts import render, redirect
from .models import user
from django.core.mail import send_mail


def index(req):
    return render(req, 'index.html')


def demo(req):
    return render(req, 'demo.html')


def login(req):
    return render(req, 'login.html')

def logout(req):
    return redirect('logout')

def home(req):
    return render(req, 'home.html')


# ✅ Register
def Register(req):
    if req.method == 'POST':
        n = req.POST.get('Name')
        e = req.POST.get('Email')
        c = req.POST.get('Contact')
        p = req.POST.get('Password')
        cp = req.POST.get('CPassword')

        user_data = user.objects.filter(Email=e)   # ✅ fixed

        if not user_data:
            if p == cp:
                user.objects.create(
                    Name=n,
                    Email=e,
                    Contact=c,
                    Password=p,
                    CPassword=cp,
                )
                return redirect('login')
            else:
                msg = "Password and confirm not matched"
                userdata = {'name': n, 'contact': c, 'Email': e}
                return render(req, 'Register.html', {'pmsg': msg, 'data': userdata})

        else:
            msg = 'This email already exist'
            return render(req, 'register.html', {'msg': msg})

    return render(req, 'register.html')


# ✅ Forget password
def forget(req):
    return render(req, 'forget.html')


def forget(req):
    if req.method == 'POST':
        e = req.POST.get('email')

        user_data = user.objects.filter(Email=e)   # ✅ fixed

        if not user_data:
            msg = "please enter valid email"
            return render(req, 'forget.html', {'msg': msg})
        else:
            otp = random.randint(100000, 999999)   # ✅ fixed
            req.session['otp'] = otp
            req.session['email'] = e

            send_mail(
                'OTP from Django',
                f'Your OTP is {otp}',
                'from@gmail.com',
                [e]
            )

            return render(req, 'Login.html')

# userdashboard
def userdashboard(req):
        if 'user_id' in req.session:
            x = req.session.get('user_id')
            userdata= user.objects.get(id=x)
            return render(req,'userdashboard.html',{'data':userdata})
        return redirect('login')

# def userdashboard(req):
#     return render(req, 'userdashboard.html')




# admin dashboard
# def admindashboard(req):
#     return render(req, 'admindashboard.html')

def admindashboard(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        return render(req,'admindashboard.html',{'data':a_data})
    else:
        return redirect('Login')
