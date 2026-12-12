from django.shortcuts import render,redirect
from django.views import View
from .forms import RegisterForm

# Create your views here.
def home_page(request):
    return render(request,'home_module/index.html')




class RegisterView(View):

    def get(self, request):
        form = RegisterForm()
        return render(
            request,
            'home_module/register.html',
            {'form': form}
        )

    def post(self, request):
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

        return render(
            request,
            'home_module/register.html',
            {'form': form}
        )


from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm


class LoginView(View):

    def get(self, request):
        form = AuthenticationForm()
        return render(request, 'home_module/login.html', {
            'form': form
        })

    def post(self, request):
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('home_page')

        return render(request, 'home_module/login.html', {
            'form': form
        })

from django.contrib.auth import logout

class LogoutView(View):

    def get(self, request):
        logout(request)
        return redirect('home_page')