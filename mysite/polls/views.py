from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello Jasmeen! Your Django app is working 🎉")