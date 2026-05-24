from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.
def dashboard_webpage(request, *args, **kwargs):
    print(request.user)
    if not request.user.is_authenticated:
        print(f"Is authenticated {request.user}")
    return HttpResponse(f"YO {request.user}")