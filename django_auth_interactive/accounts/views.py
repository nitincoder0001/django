from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from .forms import RegisterForm

def home(request):
    return render(request, "accounts/home.html")

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created. Welcome!")
            return redirect("dashboard")
        messages.error(request, "Please review the fields below.")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})

class SiteLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")
