from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import login, authenticate

# Sign-up view #######################
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)
        return redirect('home')

    return render(request, 'accounts/signup.html')

# Login View #############################
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'accounts/login.html')

# Home page view ####################
def home_view(request):
    return render(request, 'home.html')