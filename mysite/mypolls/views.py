from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello Jasmeen! Your Django app is working 🎉")

from django.shortcuts import render
from .forms import NameForm

def get_name(request):
    if request.method == "POST":
        form = NameForm(request.POST)
        if form.is_valid():
            return HttpResponse(f"Hello, {form.cleaned_data['your_name']}!")
    else:
        form = NameForm()
    return render(request, "mypolls/name.html", {"form": form})

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return HttpResponse("You are logged in successfully ✅")
        else:
            return HttpResponse("Invalid username or password ❌")
    return render(request, "mypolls/login.html")