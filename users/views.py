from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterUserForm
from .models import User


def register_sender(request):
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            var = form.save(commit=False)
            var.is_sender = True
            var.save()
            messages.success(request, 'Account created! Please log in to continue.')
            return redirect('login')
        else:
            messages.warning(request, 'Something went wrong. Check form input.')
            return redirect('register-sender')
    else:
        form = RegisterUserForm()
        return render(request, 'users/register_sender.html', {'form': form})


def register_rider(request):
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            var = form.save(commit=False)
            var.is_rider = True
            var.save()
            
            messages.success(request, 'Account created for rider.')
            return redirect('dashboard')
        else:
            messages.warning(request, 'Something went wrong. Check form input.')
            return redirect('register-sender')
    else:
        form = RegisterUserForm()
        return render(request, 'users/register_rider.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active:
            login(request, user)
            messages.success(request, f'You have been logged in as {user}.')
            return redirect('dashboard')
        else:
            messages.warning(request, 'Invalid username or password. Please check form input.')
            return redirect('login')
    else:
        return render(request, 'users/login.html')
    

def logout_user(request):
    logout(request)
    messages.success(request, 'Session ended. You have been logged out.')
    return redirect('login')