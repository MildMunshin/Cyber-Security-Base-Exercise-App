from django.http import HttpResponse
from django.shortcuts import render


def homeView(request):
    return HttpResponse("Hello, world. You're at the polls index.")

# Create your views here.
