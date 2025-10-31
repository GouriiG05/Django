from django.http import HttpResponse

def home (request):
    return HttpResponse("Heyyy! it's my first django project")