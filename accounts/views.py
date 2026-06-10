from django.shortcuts import render, redirect
from .forms import RegisterForm


def register_view(request):

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    return render(request, 'register.html', {'form': form})


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .forms import EmailLoginForm


def login_view(request):

    form = EmailLoginForm()

    if request.method == 'POST':

        form = EmailLoginForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                user_obj = User.objects.get(email=email)

                user = authenticate(
                    request,
                    username=user_obj.username,
                    password=password
                )

                if user is not None:
                    login(request, user)
                    return redirect('/')

            except User.DoesNotExist:
                pass

    return render(request, 'login.html', {'form': form})



def home(request):
    return render(request, 'home.html')



