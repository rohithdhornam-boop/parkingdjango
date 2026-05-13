from django.shortcuts import render, redirect
from django.contrib import messages

from parking_app.forms import LoginForm
from parking_app.models import login as LoginModel

def LOGINPAGE (request):
    return render(request, 'LOGINPAGE.html')
def category (request):
    return render(request, 'category.html')
def dashboard (request):
    return render(request, 'dashboard.html')
def entry (request):
    return render(request, 'entry.html')
def manage (request):
    return render(request, 'manage.html')
def reports (request):
    return render(request, 'reports.html')
def accountsettings (request):
    return render(request, 'accountsettings.html')
def search(request):
    return render(request, 'search.html')

def user_login(request):
    form=LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = LoginModel.objects.filter(
                username=username,
                password=password
            ).first()

            if user:
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid Username or Password")

    return render(request, 'LOGINPAGE.html', {'form': form})