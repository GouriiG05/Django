from django.shortcuts import render

# Create your views here.
def landing(req):
    return render(req,'landing.html')

def home(req):
    return render(req,'home.html')

def login(req):
    return render(req,'login.html')

def about(req):
    return render(req,'about.html')

def register(req):
    return render(req,'register.html')

def order(req):
    return render(req,'order.html')

def base(req):
    return render(req,'base.html')

def dtl(req):
    data = {
        'name': 'gouri ghanekar',
        'branch': 'aiml',
        'age': 10,
        'l':['python','react','js']
    }
    return render(req,'dtl.html', data)





