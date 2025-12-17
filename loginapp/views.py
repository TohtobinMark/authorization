from django.shortcuts import render, redirect
from django.contrib.auth.decorators import  login_required
from django.contrib.auth import login, logout, authenticate
from .models import Book, Genre

@login_required()
def home(request):
    books = Book.objects.all().select_related('genres')
    genres = Genre.objects.all()
    return render(request, 'home.html', {'books': books, 'genres': genres})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'errors': 'Неверные данные'})

def logout_view(request):
    logout(request)
    return redirect('login')