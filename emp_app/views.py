from django.http import HttpResponse
from django.shortcuts import render
from .models import Employee, Role, Department
from datetime import datetime
from django.db.models import Q
# Create your views here.

def index(request):
    return render(request,'index.html')


def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps':emps,
    }
    print(context)
    return render(request,'all_emp.html',context)



def add_emp(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        dept = int(request.POST.get('dept'))
        salary = int(request.POST.get('salary'))
        bonus = int(request.POST.get('bonus'))
        phone = int(request.POST.get('phone'))
        role = int(request.POST.get('role'))
        new_emp = Employee(first_name=first_name, last_name=last_name, salary=salary, bonus=bonus, phone=phone, dept_id=dept, role_id=role, hire_date=datetime.now())
        new_emp.save()
        return HttpResponse("Employee added successfully")
              
    elif request.method == "GET":
        return render(request,'add_emp.html')
    else: 
        return HttpResponse("Invalid request method")

def remove_emp(request, emp_id=0):
    if emp_id:
        try:
            emp_to_be_removed = Employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return HttpResponse("Employee removed successfully")           
        except:
            return HttpResponse("Employee not found")
    emps = Employee.objects.all()
    context={
        'emps': emps
    }
    
    
    return render(request,'remove_emp.html',context)

def filter_emp(request):
    if request.method == "POST":
        name= request.POST.get('name')
        dept= request.POST.get('dept')
        role= request.POST.get('role')
        emps= Employee.objects.all()
        if name:
            emps = emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
        if dept:
            emps = emps.filter(dept__name__icontains=dept)
        if role:
            emps = emps.filter(role__name__icontains=role)
            
        context = {
            'emps':emps,
        }
        
        return render(request,'all_emp.html',context)
    
    elif request.method == "GET":
        return render(request,'filter_emp.html')
    else:
        HttpResponse("Invalid request method")
        
    return render(request,'filter_emp.html')