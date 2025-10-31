from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def jsonresponse1(req):
    data = {'name':'gouri','age':20,'quali':'B.Tech'}
    return JsonResponse(data) 

def jsonresponse2(req):
 data = [10,20,'python','java','php']
 return JsonResponse(data, safe=False)