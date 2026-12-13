
from django.shortcuts import render, redirect, get_object_or_404
from .models import Department, Employee
from .forms import DepartmentForm, EmployeeForm


# Home Page - Dashboard
def home_view(request):
    total_employees = Employee.objects.count()
    total_departments = Department.objects.count()

    return render(request, 'employe/home.html', {
        'total_employees': total_employees,
        'total_departments': total_departments,
        'section': 'home'
    })


# Department Management Page
def department_view(request):
    departments = Department.objects.all()

    return render(request, 'employe/index.html', {
        'departments': departments,
        'section': 'department'
    })


# Add Department
def department_add(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('department')
    else:
        form = DepartmentForm()

    return render(request, 'employe/department_form.html', {
        'form': form,
        'section': 'department'
    })


# Edit Department
def department_edit(request, id):
    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            return redirect('department')
    else:
        form = DepartmentForm(instance=department)

    return render(request, 'employe/department_form.html', {
        'form': form,
        'section': 'department'
    })


# Delete Department
def department_delete(request, id):
    department = get_object_or_404(Department, id=id)

    if request.method == 'POST':
        department.delete()
        return redirect('department')

    return render(request, 'employe/confirm_delete.html', {
        'object': department,
        'section': 'department'
    })


# Employee Management Page
def employee_view(request):
    employees = Employee.objects.all()

    return render(request, 'employe/employee_list.html', {
        'employees': employees,
        'section': 'employee'
    })


# Add Employee
def employee_add(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee')
    else:
        form = EmployeeForm()

    return render(request, 'employe/employee_form.html', {
        'form': form,
        'section': 'employee'
    })


# Edit Employee
def employee_edit(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employe/employee_form.html', {
        'form': form,
        'section': 'employee'
    })


# Delete Employee
def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee')

    return render(request, 'employe/confirm_delete.html', {
        'object': employee,
        'section': 'employee'
    })
