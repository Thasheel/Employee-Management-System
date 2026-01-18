"""
Function-based Views for Employee Management
These views handle all the HTTP requests and responses.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Employee
from .forms import EmployeeForm


def add_employee(request):
    """
    View to add a new employee.
    
    GET: Display the form to add a new employee
    POST: Process the form and save the employee
    """
    if request.method == 'POST':
        # Create form instance with POST data
        form = EmployeeForm(request.POST)
        
        if form.is_valid():
            # Save the employee (status defaults to ACTIVE in model)
            employee = form.save()
            messages.success(request, f'Employee {employee.name} added successfully!')
            return redirect('employee_detail', employee_id=employee.id)
    else:
        # Display empty form for GET request
        form = EmployeeForm()
    
    return render(request, 'employees/add_employee.html', {'form': form})


def employee_detail(request, employee_id):
    """
    View to display employee details by ID.
    
    If employee doesn't exist, shows a 404 error page.
    """
    try:
        # Get employee by ID, or raise 404 if not found
        employee = get_object_or_404(Employee, pk=employee_id)
        return render(request, 'employees/employee_detail.html', {'employee': employee})
    except Employee.DoesNotExist:
        # This shouldn't happen due to get_object_or_404, but just in case
        messages.error(request, 'Employee not found.')
        return redirect('list_active_employees')


def list_active_employees(request):
    """
    View to list all active employees.
    
    Only shows employees with status = ACTIVE.
    INACTIVE employees are filtered out.
    """
    # Filter only active employees using Django ORM
    active_employees = Employee.objects.filter(status='ACTIVE')
    
    return render(request, 'employees/list_active_employees.html', {
        'employees': active_employees
    })


def update_employee(request, employee_id):
    """
    View to update an existing employee.
    
    GET: Display the form pre-filled with employee data
    POST: Process the form and update the employee
    """
    # Get the employee to update
    employee = get_object_or_404(Employee, pk=employee_id)
    
    if request.method == 'POST':
        # Create form instance with POST data and existing employee instance
        form = EmployeeForm(request.POST, instance=employee)
        
        if form.is_valid():
            # Save the updated employee
            updated_employee = form.save()
            messages.success(request, f'Employee {updated_employee.name} updated successfully!')
            return redirect('employee_detail', employee_id=updated_employee.id)
    else:
        # Display form pre-filled with existing employee data
        form = EmployeeForm(instance=employee)
    
    return render(request, 'employees/update_employee.html', {
        'form': form,
        'employee': employee
    })


def delete_employee(request, employee_id):
    """
    View to soft delete an employee.
    
    Soft delete means: Don't remove from database, just change status to INACTIVE.
    """
    # Get the employee to delete
    employee = get_object_or_404(Employee, pk=employee_id)
    
    if request.method == 'POST':
        # Change status to INACTIVE (soft delete)
        employee.status = 'INACTIVE'
        employee.save()
        messages.success(request, f'Employee {employee.name} has been deactivated (soft deleted).')
        return redirect('list_active_employees')
    
    # For GET request, show confirmation page
    return render(request, 'employees/delete_employee.html', {'employee': employee})
