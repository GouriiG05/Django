from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.

# static function

# def home (request):
#     return HttpResponse("Heyyy! it's my first django Project",
#     content_type="text/plain")

# def home (request):
#     html="<h1>this is html </h1>"
#     return HttpResponse(html,content_type="text/html")

# def home1 (req, name, course):
#     return HttpResponse(f'Hello {name}! my course is {course}')

# dynamic function

# def home2 (req, pk):
#     x=pk*10
#     return HttpResponse (f'{x}')

# def home3 (req, pk):
#     return HttpResponse (f'heyyy! my name is {pk}')

# def home (req):
#     return render(req,"home.html")

# def home(req):
#     data={'name':'Gouri', 'email':'gouri@gmail.com'}
#     return render(req, 'home.html', {'data': data})

# def home(req):
#     return redirect('https://www.google.com/')


# def home(req):
#     return redirect('https://www.starbucks.com')

# def home(req):
#     return redirect('newurl')

# def newurl (req):
#     return HttpResponse ('heyyy! my name is Gouri!!')

# def home(req):
#     return redirect('/root/')

# def root(req):
#     return HttpResponse ('heyyy! this is root url!!')

def home(req):
    return  HttpResponse ('heyyy! my name is Gouri!!') 

def landing(req):
    return render (req,'home.html')