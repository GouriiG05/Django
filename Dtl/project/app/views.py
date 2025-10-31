from django.shortcuts import render

# Create your views here.
def dtl(req):
    data = {
        'name': 'gouri ghanekar',
        'branch': 'aiml',
        'age': 10,
        'l':['python','react','js']
    }
    return render(req,'index.html', data)