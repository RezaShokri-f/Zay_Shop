from django.shortcuts import render

# Create your views here.
def about_us(request):
    return render(request,'about_module/about_us.html')