"""
Employee Model
This model represents an employee in the system.
"""
from django.db import models


# Status choices for employees
STATUS_CHOICES = [
    ('ACTIVE', 'Active'),
    ('INACTIVE', 'Inactive'),
]


class Employee(models.Model):
    """
    Employee Model
    
    Fields:
    - id: Auto-generated primary key (AutoField)
    - name: Employee's full name (required)
    - email: Employee's email address (unique, required)
    - department: Department the employee belongs to
    - salary: Employee's salary (DecimalField)
    - status: Current status of employee (ACTIVE or INACTIVE)
    """
    
    # Employee name - required field
    name = models.CharField(max_length=100, help_text="Employee's full name")
    
    # Email - must be unique and required
    email = models.EmailField(unique=True, help_text="Employee's email address (must be unique)")
    
    # Department - optional field
    department = models.CharField(max_length=100, blank=True, help_text="Department name")
    
    # Salary - stored as decimal for precision
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, 
                                 help_text="Employee's salary")
    
    # Status - choices are ACTIVE or INACTIVE, default is ACTIVE
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE',
                             help_text="Employee status")
    
    # Timestamps for tracking when records are created/updated
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        # Order employees by name by default
        ordering = ['name']
    
    def __str__(self):
        """String representation of the Employee object"""
        return f"{self.name} ({self.email})"
