from django.contrib import admin
from .models import Employee

# Register Employee model in Django admin for easy management
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'department', 'salary', 'status', 'created_at']
    list_filter = ['status', 'department']
    search_fields = ['name', 'email', 'department']
