# Class Assignment Help — Week 1 + Week 2

This Django starter project implements the Week 1 project initialization/folder structure and Week 2 shared public layout, redesigned home page, and customer entry points.

## Included
- Django project `config` and six separate apps: `content`, `accounts`, `orders`, `adminpanel`, `payments`, `contact`.
- Django settings, root URL configuration, SQLite development database configuration, static and media settings.
- Shared template inheritance using `base.html` and included header, navigation, and footer templates.
- Responsive public home page with hero banner, introduction, service highlights, benefits, process, pricing call-to-action, FAQ preview, and contact call-to-action.
- Dedicated Services and Pricing pages.
- Register, Login, Contact, and Start Order placeholder pages with valid URL patterns.
- `requirements.txt` and `.gitignore`.

## Setup (Windows)
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Important scope note
Register/Login, order submission/upload, payment processing, customer tracking, contact form processing, and admin management are entry-point/module scaffolds only. Their functional workflows belong to later development weeks. GitHub repository creation and push must be performed using your GitHub account; this ZIP includes the project files and Git ignore setup but does not publish to GitHub.
