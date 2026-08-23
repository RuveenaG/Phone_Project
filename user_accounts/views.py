from ast import Return
from email import errors

from django.contrib import messages
from django.contrib.auth import login as auth_login, logout
from django.shortcuts import redirect, render

from .forms import AddProductForm, LoginForm,SignUpForm



def register_user(request): 
    form = SignUpForm() 
    if not request.method == "POST": 
        return render(request,'user_accounts/register_user.html', {'form': form, 
'title': 'Join with us'}) 
 
    elif request.method == "POST": 
        form = SignUpForm(request.POST) 
        if form.is_valid(): 
            form.save() 
            username= form.cleaned_data["username"] 
            password= form.cleaned_data["password1"] 
            #log in user 
            user =authenticate(username=username, password=password) 
            login(request,user) 
            messages.success(request, ("You have registered! Welcome !!!")) 
            return redirect('welcome') 
        else: 
            messages.error(request, ("There is a problem registering, try again")) 
            return redirect('register_user') 


def login_user(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, 'You have been logged in.')
            return redirect('storehome')
        messages.error(request, 'Username or password is incorrect. Please try again.')
    else:
        form = LoginForm(request)

    return render(request, 'user_accounts/login_user.html', {'form': form, 'title': 'Sign in'})

def logout_user(request): 
    logout(request) 
    messages.success(request, ('Logged out...Thank you!')) 
    return redirect('storehome') 

