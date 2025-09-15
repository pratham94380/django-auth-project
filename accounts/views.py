from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

def register(request):
    """
    Handles user registration. If the request is a POST, it attempts to
    validate and save the new user. If successful, it redirects to the
    home page. Otherwise, it renders the registration form.
    """
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def home(request):
    """
    Renders the home page. This view is protected by the login_required
    decorator, meaning a user must be logged in to access it.
    """
    return render(request, 'home.html')
