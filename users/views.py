from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from . forms import RegisterUserForm 


def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('lostandfound:index')
        else:
            messages.success(request, "Login Error try again!")
            return redirect('users:login')
    else:
        context = {}
        return render(request, 'registration/login.html', context)

# Create your views here.
def register(request):
    """Register a new user."""
    if request.method != 'POST':
        # Display a blank registration form.
        form = RegisterUserForm()

    else:
        # Process completed form.
        form = RegisterUserForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log the user in and then redirect to home page.
            login(request, new_user)
            return redirect('lostandfound:index')

    # Display a blank or invalid form.
    context = {'form':form}
    return render(request, 'registration/register.html', context)

def logout_user(request):
    logout(request)
    messages.success(request, "Logged out.")
    return redirect('users:login')




