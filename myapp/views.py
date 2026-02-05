from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import User

# Create your views here.
def home(request):
    # return HttpResponse("Home Page")
    return render(request, 'myapp/home.html')

def about(request):
    return HttpResponse("About Page")

def register(request):
    if request.method=="POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirmpassword = request.POST.get("confirmpassword")
        
        if password != confirmpassword:
            return render(request, 'myapp/register.html', {'error':'Confirm password do not macth!!'})
        
        if User.objects.filter(username=username).exists():
             return render(request, 'myapp/register.html', {'error':'Username already exists!!'})
        
        User.objects.create(
            username = username,
            email = email,
            password = password
        )
        return redirect('login')
        
    return render(request, 'myapp/register.html')

def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = User.objects.filter(username=username, password=password).first()
        if user:
            request.session['user_id'] =  user.id
            request.session['username'] = user.username
            return redirect('dashboard')
        else:
           return render(request, 'myapp/login.html', {'error':'Invalid Credentials!!'})
 
    return render(request, 'myapp/login.html')

def dashboard(request):
    if not request.session.get('user_id'):
        return redirect('login')
    return render(request, 'myapp/dashboard.html')

def logout(request):
    request.session.flush()
    return redirect('login')