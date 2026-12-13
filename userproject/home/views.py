from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib.auth import authenticate
# Create your views here.
def index(request):
    if request.user.is_anonymous:
        return redirect("/login")
    return render(request,'index.html')
def login(request):
    if request.method=="POST":
        user=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=user,password=password)
        if user is not None:
            return redirect("/")
        else:
            return render(request,'login.html')
    return render(request,'login.html')
def logout(request):
    logout(request)
    return redirect("/login")