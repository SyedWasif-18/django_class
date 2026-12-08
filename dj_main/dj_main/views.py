from django.http import HttpResponse
from employee.models import Employee,Department
from django.shortcuts import render
def home(request):
    employee=Employee.objects.all()
    context={'emp':employee}
    return render(request,'home.html',context)