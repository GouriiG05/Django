from django.shortcuts import render

# Create your views here.
def home1(req):
    data={'name':'Gouri', 'email':'gouri@gmail.com'}
    return render(req, 'home.html', {'data': data})

def home2(req):
    return render (req,"home.html")

