from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import login, authenticate
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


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

            # 🔥 Role-based redirect
            if user.role == 'admin':
                return redirect('admin_dashboard')
            elif user.role == 'staff':
                return redirect('staff_dashboard')
            else:
                return redirect('home')

    return render(request, 'accounts/login.html')

# Logout view ####################################
def logout_view(request):
    logout(request)
    return redirect('login')

# Home page view #################################
@login_required
def home_view(request):
    return render(request, 'home.html')

#Dashboards #######################################
@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

@login_required
def staff_dashboard(request):
    return render(request, 'staff_dashboard.html')
