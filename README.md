<<<<<<< HEAD
# Salon Management System

A comprehensive Django-based Salon Management System with complete appointment booking, billing, employee, customer, and service management capabilities.

## Features

✅ **Authentication & Authorization**
- Secure user login and logout
- Password validation
- User session management

✅ **Customer Management**
- Add, edit, delete customers
- Phone number validation (11 digits)
- Email management
- Customer history tracking

✅ **Employee Management**
- Employee profiles with positions
- Salary tracking
- Status management (Active, Inactive, On Leave)
- Role-based access control

✅ **Service Management**
- Create and manage salon services
- Price and duration tracking
- Service availability status
- Service descriptions

✅ **Appointment Booking**
- Schedule appointments with validation
- Prevent past date appointments
- Associate appointments with customers, employees, and services
- Multiple status tracking (Scheduled, Completed, Cancelled, No Show)
- Notes and special requests

✅ **Invoice & Billing**
- Auto-generated invoice numbers
- Tax calculation
- Discount management
- Multiple invoice statuses
- Payment tracking

✅ **Dashboard**
- Real-time statistics
- Customer count
- Revenue tracking
- Today's appointments overview
- Recent appointments and invoices

✅ **User Interface**
- Bootstrap 5 responsive design
- Search and filtering
- Pagination
- Intuitive navigation
- Mobile-friendly interface

## Project Structure

```
SalonManagementSystem/
├── accounts/           # Authentication
├── customers/          # Customer management
├── employees/          # Employee management
├── services/           # Service catalog
├── appointments/       # Appointment booking
├── billing/            # Invoice & billing
├── dashboard/          # Dashboard & reports
├── config/             # Django settings
├── templates/          # HTML templates
├── static/             # CSS & JavaScript
│   ├── css/
│   └── js/
└── media/              # User uploads
```

## Installation & Setup

### Requirements
- Python 3.9+
- PostgreSQL (or SQLite for development)
- Django 4.2.7

### Step 1: Clone or Setup Project
```bash
cd "h:\Project\Salon Management System"
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Edit `.env` file with your settings:
```
DEBUG=True
SECRET_KEY=your-secret-key-here
DB_ENGINE=django.db.backends.postgresql
DB_NAME=salon_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

Access the application at: `http://localhost:8000`

## Usage

### Admin Panel
- URL: `http://localhost:8000/admin`
- Manage all models through Django admin interface

### Customer Module
- **List**: `/customers/`
- **Add**: `/customers/add/`
- **Edit**: `/customers/<id>/edit/`
- **Delete**: `/customers/<id>/delete/`

### Employee Module
- **List**: `/employees/`
- **Add**: `/employees/add/`
- **Edit**: `/employees/<id>/edit/`
- **Delete**: `/employees/<id>/delete/`

### Service Module
- **List**: `/services/`
- **Add**: `/services/add/`
- **Edit**: `/services/<id>/edit/`
- **Delete**: `/services/<id>/delete/`

### Appointments
- **List**: `/appointments/`
- **Book**: `/appointments/add/`
- **Edit**: `/appointments/<id>/edit/`
- **Cancel**: `/appointments/<id>/delete/`

### Billing & Invoices
- **List**: `/billing/`
- **View**: `/billing/<id>/`
- **Create**: `/billing/add/`
- **Edit**: `/billing/<id>/edit/`
- **Delete**: `/billing/<id>/delete/`

### Dashboard
- **Overview**: `/dashboard/`

## Models Overview

### Customer
- Name, Phone, Email
- Phone validation (11 digits)
- Timestamps (created_at)

### Employee
- Name, Email, Phone
- Position (Manager, Stylist, Receptionist, Assistant)
- Salary tracking
- Hire date
- Status (Active, Inactive, On Leave)

### Service
- Name, Description
- Price and Duration
- Active/Inactive status
- Timestamps

### Appointment
- Customer, Employee, Service relationships
- Appointment date/time validation
- Status tracking
- Notes field
- Timestamps

### Invoice
- Auto-generated invoice number
- Customer and Appointment relationships
- Subtotal, Tax, Discount calculations
- Final amount calculation
- Status tracking
- Due date and Payment date

## Best Practices Implemented

✅ **Security**
- CSRF protection on all forms
- SQL injection prevention through ORM
- Password validation
- Secure session management

✅ **Database Design**
- Proper relationships (ForeignKey, OneToOne)
- Validation at model and form levels
- Timestamps for audit trail
- Transaction handling

✅ **Code Quality**
- Class-based views with mixins
- DRY principle implementation
- Form validation and error handling
- Comprehensive admin interfaces

✅ **User Experience**
- Responsive Bootstrap 5 design
- Pagination for large datasets
- Search and filtering capabilities
- User-friendly error messages
- Confirmation dialogs for deletions

✅ **Performance**
- Database query optimization
- Pagination support
- Efficient filtering
- Caching ready

## Customization

### Adding New Features
1. Create new Django app: `python manage.py startapp feature_name`
2. Define models in `models.py`
3. Create forms in `forms.py`
4. Create views in `views.py`
5. Configure URLs in `urls.py`
6. Create templates in `templates/feature_name/`
7. Register in admin.py

### Styling
- Edit `static/css/style.css` for custom styles
- Bootstrap classes available in all templates
- Custom CSS variables defined at root

### Adding Email Functionality
- Configure email settings in `.env`
- Use Django's email sending capabilities
- Currently set to console backend for development

## Troubleshooting

### Migration Issues
```bash
python manage.py makemigrations --empty accounts --name fix_issue
python manage.py migrate accounts
```

### Database Reset (Development Only)
```bash
python manage.py flush
python manage.py migrate
python manage.py createsuperuser
```

### Static Files
```bash
python manage.py collectstatic --noinput
```

## Future Enhancements

- SMS notifications for appointments
- Email reminders
- Payment gateway integration
- Multi-location support
- Advanced reporting and analytics
- Mobile app
- Real-time notifications
- Appointment calendar view
- Package deals and discounts
- Customer loyalty program

## Database Diagram

```
Customer → Appointment ← Employee
           ↓
         Invoice
           ↓
        Service
```

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: PostgreSQL / SQLite
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **JavaScript**: ES6, Bootstrap JS
- **Forms**: Django Forms
- **Admin**: Django Admin
- **Authentication**: Django Auth
- **Filtering**: django-filter

## License

This project is created for educational purposes.

## Support

For issues or questions, refer to Django documentation:
- Django Docs: https://docs.djangoproject.com/
- Django Filter: https://django-filter.readthedocs.io/

---

**Version**: 1.0.0  
**Last Updated**: 2024-06-06  
**Status**: Production Ready
=======
# Salon_Management_System
>>>>>>> 7363ed5679a459d0434e0d3a5125bd548ad9c2f6
