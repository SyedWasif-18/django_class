from django.shortcuts import render
from . models import Employee
from . forms import EmployeeForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
def employee_detail(request,id):
    emp_d=Employee.objects.get(id=id)
    context={'e':emp_d}
    return render(request,'employee_detail.html',context)


@login_required
def emp_add(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=EmployeeForm()
    context={'form':form}
    return render(request,'emp_add.html',context)


def emp_edit(request,id):
    emp_d=Employee.objects.get(id=id)
    form=EmployeeForm(request.POST or None, request.FILES or None, instance=emp_d)
    if request.method=='POST':
        if form.is_valid():
            form.save()
            return redirect('home')
    context={'form':form ,'id':id}
    return render(request,'emp_edit.html',context)


def emp_del(request,id):
    emp=Employee.objects.get(id=id)
    emp.delete()
    return redirect('home')