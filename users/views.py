from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import User


# ===================== LOGIN =====================

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import User


# ===================== LOGIN =====================

def user_login(request):

    # ✅ NEW: prevent logged-in users from seeing login page
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, "Please fill all fields")
            return redirect('login')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            # role-based redirect
            if user.user_type == 'vendor':
                return redirect('vendor_dashboard')
            elif user.user_type == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('home')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'users/signin.html')


# ===================== SIGNUP =====================

def user_signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type')

        # ✅ validation
        if not username or not password:
            messages.error(request, "All fields are required")
            return redirect('signup')

        # ✅ check duplicate
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        User.objects.create_user(
            username=username,
            password=password,
            user_type=user_type
        )

        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'users/signup.html')


# ===================== LOGOUT =====================

def user_logout(request):
    logout(request)
    return redirect('login')