from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
def students(request):
    students = [{'name': 'John', 'age': 20}, {'name': 'Jane', 'age': 22}]
    return HttpResponse(students)
    


