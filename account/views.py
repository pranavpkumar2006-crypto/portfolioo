from django.shortcuts import render, redirect
from .models import Project

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def home(request):

    projects = Project.objects.all()

    return render(request, 'home.html', {'projects': projects})


# SIGNUP

def signup_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        # Check username

        if User.objects.filter(username=username).exists():

            messages.error(request, 'Username already exists')

            return redirect('signup')

        # Create user

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.save()

        messages.success(request, 'Account created successfully')

        return redirect('login')

    return render(request, 'signup.html')


# LOGIN

def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('home')

        else:

            messages.error(request, 'Invalid username or password')

            return redirect('login')

    return render(request, 'login.html')


# LOGOUT

def logout_view(request):

    logout(request)

    return redirect('home')