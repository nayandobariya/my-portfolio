# Nayan Dobariya — Portfolio

Personal portfolio for **Nayan Dobariya**, Software Developer & SaaS Builder based in Ahmedabad, Gujarat, India. Built with Python & Django.

Featured product work includes [Woodix](https://www.woodix.software).

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py seed_portfolio
python manage.py runserver
```

Create a staff user for `/manage/login/` and `/admin/`:

```bash
python manage.py createsuperuser
```

## Running tests

```bash
python manage.py test portfolio.tests -v 2
```

## Deployment (Render)

`render.yaml` installs dependencies, collects compressed static files with WhiteNoise, runs database migrations, seeds missing portfolio entries (without overwriting edited rows), and starts Gunicorn:

```bash
gunicorn portfolio_website.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --threads 2 --timeout 60
```

Configure `SECRET_KEY`, `DEBUG=false`, `DATABASE_URL`, and optional `CLOUDINARY_*` and `EMAIL_*` environment variables in Render. Never commit `.env` files or secrets.

## Media & Images

- Set `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, and `CLOUDINARY_API_SECRET` in production for persistent profile/project image uploads.
- When no screenshot or profile photo is uploaded (or if an image fails to load), the UI renders crisp CSS-based visual covers and monograms with zero broken image icons.
