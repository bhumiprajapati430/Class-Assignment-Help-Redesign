from django.shortcuts import render
def register_placeholder(request):
    return render(request, "accounts/register.html")
def login_placeholder(request):
    return render(request, "accounts/login.html")
