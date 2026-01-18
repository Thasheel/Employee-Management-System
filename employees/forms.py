"""
Django Forms for Employee Management
These forms handle validation and user input for employee operations.
"""
from django import forms
from .models import Employee, STATUS_CHOICES


class EmployeeForm(forms.ModelForm):
    """
    Form for creating and updating employees.
    
    This form automatically validates:
    - Email format (EmailField)
    - Email uniqueness (handled in clean_email method)
    - Required fields
    """
    
    class Meta:
        model = Employee
        fields = ['name', 'email', 'department', 'salary']
        widgets = {
            # Customize form field appearance
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address',
                'required': True
            }),
            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department name'
            }),
            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter salary',
                'step': '0.01',
                'min': '0'
            }),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'department': 'Department',
            'salary': 'Salary',
        }
    
    def clean_email(self):
        """
        Custom validation for email field.
        Ensures email is unique when creating a new employee.
        For updates, it allows the same email if it's the same employee.
        """
        email = self.cleaned_data.get('email')
        
        # Check if this is an update (instance exists) or create (no instance)
        if self.instance and self.instance.pk:
            # Update case: check if email exists for another employee
            existing_employee = Employee.objects.filter(email=email).exclude(pk=self.instance.pk).first()
            if existing_employee:
                raise forms.ValidationError("An employee with this email already exists.")
        else:
            # Create case: check if email already exists
            if Employee.objects.filter(email=email).exists():
                raise forms.ValidationError("An employee with this email already exists.")
        
        return email
