# Quick Start Guide - Salon Management System

## 5-Minute Setup

### Prerequisites
- Python 3.9 or higher installed
- Git (optional)

### Step 1: Navigate to Project
```bash
cd "h:\Project\Salon Management System"
```

### Step 2: Create & Activate Virtual Environment
```bash
# Create venv
python -m venv venv

# Activate venv (Windows)
venv\Scripts\activate

# On Mac/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup Database
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### Step 5: Create Admin User
```bash
python manage.py createsuperuser

# Follow prompts to create username and password
```

### Step 6: Start Server
```bash
python manage.py runserver
```

### Step 7: Access Application
- **Web App**: http://localhost:8000/accounts/login/
- **Admin Panel**: http://localhost:8000/admin/

## Login
- Use the credentials you created in Step 5

## First Steps
1. Login with your superuser account
2. Go to Admin Panel to add initial data:
   - Add Employees
   - Add Services
   - Add Customers
3. Navigate to Dashboard to see statistics
4. Book appointments and create invoices

## Key URLs

| Feature | URL |
|---------|-----|
| Login | `/accounts/login/` |
| Dashboard | `/dashboard/` |
| Customers | `/customers/` |
| Employees | `/employees/` |
| Services | `/services/` |
| Appointments | `/appointments/` |
| Invoices | `/billing/` |
| Admin | `/admin/` |

## Common Commands

```bash
# Deactivate virtual environment
deactivate

# Create new Django app
python manage.py startapp app_name

# Create superuser
python manage.py createsuperuser

# Reset database (CAUTION)
python manage.py flush

# Check installed apps
python manage.py check

# View URLs
python manage.py show_urls
```

## Environment Configuration

Edit `.env` file for different databases:

### PostgreSQL (Production)
```
DB_ENGINE=django.db.backends.postgresql
DB_NAME=salon_db
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432
```

### SQLite (Default)
```
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
```

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Module Not Found
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Database Error
```bash
python manage.py migrate --run-syncdb
```

### Permission Denied (Mac/Linux)
```bash
chmod +x manage.py
```

## File Structure Overview

```
Salon Management System/
├── accounts/          ← Login/Logout
├── customers/         ← Customer CRUD
├── employees/         ← Employee CRUD
├── services/          ← Service CRUD
├── appointments/      ← Appointment CRUD
├── billing/           ← Invoice CRUD
├── dashboard/         ← Dashboard/Reports
├── config/            ← Django settings
├── templates/         ← HTML files
├── static/            ← CSS/JS files
├── manage.py          ← Django commands
├── requirements.txt   ← Dependencies
├── .env               ← Environment config
└── README.md          ← Documentation
```

## Next Steps

1. **Customize Settings**
   - Edit `config/settings.py` for your needs
   - Configure email in `.env`

2. **Add Data**
   - Use admin panel to add employees, services
   - Create sample customers and appointments

3. **Styling**
   - Modify `static/css/style.css` for branding
   - Edit templates for layout changes

4. **Deploy**
   - Use a production server (Gunicorn + Nginx)
   - Configure PostgreSQL
   - Set DEBUG=False
   - Use proper SECRET_KEY

## Support Resources

- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Python Documentation: https://docs.python.org/

---

**Happy Coding! 🎉**
