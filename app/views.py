from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def food(request):
    return HttpResponse("biryani\n <br> kabab")
