from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Welcome to blog home page")

def about(request):
    return HttpResponse("Welcome to blog about page")