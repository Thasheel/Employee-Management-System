"""
URL routing for the employees app.
Maps URLs to view functions.
"""
from django.urls import path
from . import views

# URL patterns for employee management
urlpatterns = [
    # Home page - redirects to list of active employees
    path('', views.list_active_employees, name='home'),
    
    # Add new employee
    path('add/', views.add_employee, name='add_employee'),
    
    # List all active employees
    path('employees/', views.list_active_employees, name='list_active_employees'),
    
    # View employee details by ID
    path('employee/<int:employee_id>/', views.employee_detail, name='employee_detail'),
    
    # Update employee
    path('employee/<int:employee_id>/update/', views.update_employee, name='update_employee'),
    
    # Delete employee (soft delete)
    path('employee/<int:employee_id>/delete/', views.delete_employee, name='delete_employee'),
]
