from django.urls import path
from . import views
from .views import RegisterView,LoginView,LogoutView
urlpatterns = [
    path('',views.home_page,name='home_page'),
    path(
        'register/',
        RegisterView.as_view(),
        name='register'
    ),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),


]