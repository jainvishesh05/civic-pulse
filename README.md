# Civic Pulse

A Django-based web application for reporting and tracking hyperlocal community issues.

## 🎯 Project Overview

Civic Pulse is designed to help communities report, track, and resolve local issues efficiently. This project is built using Django and follows a phased development approach.

## 📋 Phase 1: Django Backend Setup

This phase focuses on setting up the basic Django project structure with essential configurations.

### 🚀 Quick Start

1. **Clone and Setup Environment**
   ```bash
   # Clone the repository
   git clone https://github.com/YOUR_USERNAME/civic-pulse.git
   cd civic-pulse
   
   # Create virtual environment
   python -m venv issueEnv
   
   # Activate virtual environment
   # On Windows:
   issueEnv\Scripts\activate
   # On macOS/Linux:
   source issueEnv/bin/activate
   
   # Install dependencies
   pip install Django==4.2.7 Pillow python-decouple django-cors-headers djangorestframework
   ```

2. **Initialize Django Project**
   ```bash
   # Create Django project
   django-admin startproject issue_reporter .
   
   # Run migrations
   python manage.py migrate
   
   # Create superuser
   python manage.py createsuperuser
   
   # Start development server
   python manage.py runserver
   ```

3. **Verify Installation**
   - Visit `http://127.0.0.1:8000/` to see Django welcome page
   - Visit `http://127.0.0.1:8000/admin/` to access admin panel

## 📁 Project Structure

```
issue_reporter/
├── issue_reporter/          # Django project directory
│   ├── __init__.py
│   ├── settings.py         # Project settings
│   ├── urls.py            # URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── README.md             # This file
└── issueEnv/             # Virtual environment (ignored by git)
```

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite (development)
- **Python**: 3.8+
- **Additional Packages**:
  - Pillow (image processing)
  - python-decouple (environment variables)
  - django-cors-headers (CORS support)
  - djangorestframework (API development)

## 📝 Development Notes

- Time zone is configured to `Asia/Kolkata`
- Static files are configured for development
- Admin interface is enabled
- All essential Django apps are included

## 🔄 Next Steps

After completing Phase 1, the next phases will include:
- Phase 2: User Authentication & Authorization
- Phase 3: Issue Reporting Models & API
- Phase 4: Frontend Integration
- Phase 5: Advanced Features

## 📞 Support

For questions or issues, please refer to the Django documentation or create an issue in the project repository.
