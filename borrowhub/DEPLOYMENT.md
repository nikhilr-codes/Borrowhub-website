# 🚀 DEPLOYMENT GUIDE | BorrowHub

BorrowHub is designed to be easily deployable to platforms like **Render**, **Railway**, or **PythonAnywhere**. Follow these steps to take your project live.

## 1. Environment Variables (`.env`)
The project uses `django-environ`. On your production server, you MUST set the following Environment Variables (found in the Dashboard of your host):

- `DEBUG`: Set to `False`
- `SECRET_KEY`: A long, random string (e.g., `django-insecure-...`)
- `ALLOWED_HOSTS`: Your domain name (e.g., `borrowhub-app.onrender.com`)
- `DATABASE_URL`: Your production MySQL/PostgreSQL connection string.
- `EMAIL_HOST_USER`: Your Gmail/SMTP email.
- `EMAIL_HOST_PASSWORD`: Your App-specific password.

## 2. Static File Serving
BorrowHub uses **WhiteNoise** to serve CSS/JS in production.
- Run `python manage.py collectstatic --noinput` to prepare files.
- Ensure `whitenoise` is in your `requirements.txt`.

## 3. Database Migration
When deploying for the first time:
1. Run `python manage.py makemigrations`
2. Run `python manage.py migrate`

## 4. Recommended Hosting
- **Render.com (Easiest)**: 
    - Create a "Web Service".
    - Connect your GitHub Repo.
    - Set Build Command: `pip install -r requirements.txt; python manage.py migrate; python manage.py collectstatic --noinput`
    - Set Start Command: `gunicorn borrowhub.wsgi`

---
© 2026 BorrowHub | Finalized for Deployment.
