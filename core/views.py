from django.shortcuts import render

# Create your views here.
def home(request):
    page='home'
    return render(request, 'core/home.html', {'page': page})

def about(request):
    page='about'
    return render(request, 'core/about.html', {'page': page})