# Employee Management System

A simple Employee Management System built with Django and basic HTML. This is a beginner-friendly project that demonstrates basic CRUD operations using Django.

## Features

- **Add Employee**: Create new employees with name, email, department, and salary
- **View Employee Details**: View individual employee information by ID
- **List Active Employees**: Display all employees with ACTIVE status
- **Update Employee**: Modify employee information
- **Soft Delete**: Deactivate employees (status changed to INACTIVE) without removing from database

## Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite (default Django database)
- **Frontend**: Basic HTML with Django templates

## Installation

1. **Install Python** (3.8 or higher recommended)

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations** (create database tables):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for Django admin):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Open your browser and go to: `http://127.0.0.1:8000/`

## Project Structure

```
employee_management/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── employee_management/      # Main project directory
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
└── employees/                # Employee management app
    ├── __init__.py
    ├── admin.py             # Django admin configuration
    ├── apps.py              # App configuration
    ├── models.py            # Employee model
    ├── forms.py             # Django forms for validation
    ├── views.py             # Function-based views
    ├── urls.py              # URL routing for employees app
    └── templates/           # HTML templates
        └── employees/
            ├── base.html
            ├── add_employee.html
            ├── list_active_employees.html
            ├── employee_detail.html
            ├── update_employee.html
            └── delete_employee.html
```

## Employee Model

The Employee model has the following fields:

- **id**: Auto-generated primary key
- **name**: Employee's full name (required)
- **email**: Email address (unique, required)
- **department**: Department name (optional)
- **salary**: Employee's salary (optional, DecimalField)
- **status**: Employee status - ACTIVE or INACTIVE (default: ACTIVE)
- **created_at**: Timestamp when record was created
- **updated_at**: Timestamp when record was last updated

## URL Routes

- `/` - Home page (lists active employees)
- `/add/` - Add new employee
- `/employees/` - List all active employees
- `/employee/<id>/` - View employee details
- `/employee/<id>/update/` - Update employee
- `/employee/<id>/delete/` - Soft delete employee
- `/admin/` - Django admin interface

## Usage Examples

### Adding an Employee
1. Navigate to "Add Employee" from the navigation menu
2. Fill in the form (name and email are required)
3. Click "Add Employee"
4. You'll be redirected to the employee detail page

### Viewing Active Employees
1. Go to the home page or click "Active Employees" in navigation
2. All employees with ACTIVE status will be displayed
3. Click "View" to see details, "Update" to modify, or "Delete" to soft delete

### Updating an Employee
1. Go to employee detail page
2. Click "Update Employee"
3. Modify the fields
4. Click "Update Employee" to save changes

### Soft Deleting an Employee
1. Go to employee detail page
2. Click "Delete Employee"
3. Confirm the deletion
4. Employee status will change to INACTIVE and won't appear in active employees list

## Notes for Beginners

- **Soft Delete**: When you "delete" an employee, the record is not removed from the database. Instead, the status is changed to INACTIVE. This is a common practice to maintain data history.

- **Email Uniqueness**: The system ensures that each employee has a unique email address. If you try to add an employee with an existing email, you'll get a validation error.

- **Django Forms**: Forms are used for validation and user input. They automatically check for required fields and data types.

- **Function-Based Views**: All views are function-based (not class-based) to keep things simple and beginner-friendly.

- **Django ORM**: The database queries use Django's ORM (Object-Relational Mapping), which makes database operations easier and more Pythonic.

## Troubleshooting

- **Database errors**: Make sure you've run migrations (`python manage.py migrate`)
- **Import errors**: Ensure Django is installed (`pip install -r requirements.txt`)
- **Port already in use**: If port 8000 is busy, use `python manage.py runserver 8080` (or any other port)

## License

This is a learning project. Feel free to use and modify as needed.
