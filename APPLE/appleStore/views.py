from django.shortcuts import render


def landing(request):
    return render(request, 'appleStore/landing.html')


def home(request):
    return render(request, 'appleStore/home.html')


def about(request):
    return render(request, 'appleStore/about.html')


def contact(request):
    return render(request, 'appleStore/contact.html')


def projects(request):
    return render(request, 'appleStore/Projects.html')
