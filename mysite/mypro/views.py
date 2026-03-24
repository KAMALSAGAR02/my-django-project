from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login

def index(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if User.objects.filter(username=username).exists():
            return render(request, 'reg.html', {'error': 'Username already exists'})

        if User.objects.filter(email=email).exists():
            return render(request, 'reg.html', {'error': 'Email already registered'})

        if password != confirm_password:
            return render(request, 'reg.html', {'error': 'Passwords do not match'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'reg.html')

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('index')  # go to homepage after login
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')