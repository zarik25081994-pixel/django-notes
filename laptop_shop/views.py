from django.shortcuts import render
from .models import Laptop
from django.http import HttpResponse


def home(request):
    laptops = Laptop.objects.all()

    return render(
        request,
        'shop/home.html',
        {'laptops': laptops}
    )



def home_page(request):
    return HttpResponse("<h1>Добро пожаловать в магазин ноутбуков!</h1>")