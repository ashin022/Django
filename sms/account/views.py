
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .forms import SigninForm

def signup(request):
    if request.method == 'POST':
       
        username = request.POST.get('username')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')
        email = request.POST.get('email')
        if password == cpassword:
           user = User.objects.create_user(username=username, password=password, email=email)
        user.save()
    else: 
        return render(request, 'account/signup.html', {'error': 'Passwords do not match'})
    return render(request, 'account/signup.html')

def signin(request):
    if request.method == 'POST':
        form = SigninForm(request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect('students')
            else:
                return render(request, 'account/signin.html', {'error': 'Invalid username '})
    else:
        form = SigninForm()
    return render(request, 'account/signin.html', {'form': form})

def signout_view(request):
    logout(request)
    return redirect('home')