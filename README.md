# Akara Express 🟡🟤

A modern, mobile-first Django website for booking and pre-ordering akara in Nigeria.
Warm, clean design in golden yellow, deep brown, white, and dark green — built for
speed, trust, and easy ordering.

## Tech Stack

- **Backend:** Python 3.11+, Django 5
- **Frontend:** Django Templates, Tailwind CSS (via CDN, no build step required), vanilla JS
- **Database:** SQLite for local development, PostgreSQL for production
- **Static/Media:** WhiteNoise (static files), local filesystem for media (swap for S3 in production if needed)
- **Auth:** Django's built-in authentication system (used for both admin and customer login)

## Features

- Responsive, mobile-first storefront (hero, menu, about, contact, testimonials, FAQ)
- Session-based "booking basket" — add items, adjust quantity, checkout
- Booking form with pickup date/time, payment method, special instructions
- Auto-generated booking number + confirmation page with order summary & WhatsApp share
- Order tracking page (by booking number + phone) with a visual status stepper
- Order history for logged-in customers
- Dark mode toggle (persisted with `localStorage`)
- Sticky navbar, smooth scroll, scroll-reveal animations, client-side menu search
- Full Django Admin dashboard to manage bookings, menu items, categories, prices,
  testimonials, FAQs, business info, and contact messages
- Production-ready settings via environment variables (DEBUG, ALLOWED_HOSTS, DB, security headers)

## Project Structure

```
akara_express/
├── akara_express/       # Project settings, URLs, WSGI/ASGI
├── core/                 # Business info, About/Contact/Home, testimonials, FAQ
├── menu/                 # Categories & menu items
├── bookings/             # Cart, booking form, confirmation, tracking, order history
├── templates/             # All HTML templates (base + per-app)
├── static/                # CSS & JS (Tailwind via CDN, no build step)
├── media/                 # Uploaded images (menu photos, testimonial photos)
├── manage.py
├── requirements.txt
└── .env.example
```

## Getting Started (Local Development)

1. **Clone & create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   # edit .env with your own secret key and business details
   ```
   By default the app reads settings from `os.environ`. Either export the variables
   in `.env.example` manually, or install `python-dotenv` and load it at the top of
   `manage.py` / `settings.py` if you prefer automatic loading.

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create an admin user**
   ```bash
   python manage.py createsuperuser
   ```

6. **(Optional) Seed sample menu items, FAQs & testimonials**
   ```bash
   python manage.py seed_data
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```
   Visit `http://127.0.0.1:8000/` for the storefront and
   `http://127.0.0.1:8000/admin/` for the admin dashboard.

## Managing the Business from Django Admin

Everything editable lives in `/admin/`:

- **Business Information** — name, phone, WhatsApp number, email, address, opening hours, social links, Google Maps embed URL, "About" text
- **Menu → Categories / Menu Items** — add/edit items, prices (₦), photos, availability, featured flag
- **Bookings → Bookings** — view/update status (Pending → Confirmed → Preparing → Ready → Completed), payment method, items, totals
- **Testimonials** — approve/publish customer reviews with star ratings
- **FAQs** — manage the FAQ list shown on the Contact page
- **Contact Messages** — messages submitted via the Contact form

## Switching to PostgreSQL

Set these in your environment (or `.env`):
```
DB_ENGINE=postgresql
DB_NAME=akara_express
DB_USER=akara_user
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```
Then run `python manage.py migrate` again against the new database.

## Deploying to Production

1. Set `DJANGO_DEBUG=False` and a strong `DJANGO_SECRET_KEY`.
2. Set `DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_TRUSTED_ORIGINS` to your real domain(s).
3. Configure PostgreSQL as above.
4. Collect static files:
   ```bash
   python manage.py collectstatic --noinput
   ```
5. Run with Gunicorn behind Nginx (or your platform of choice, e.g. Railway, Render, Heroku, a VPS):
   ```bash
   gunicorn akara_express.wsgi:application --bind 0.0.0.0:8000
   ```
6. WhiteNoise serves static files directly from Gunicorn, so no separate static file
   server is required for most small-to-medium deployments.
7. Point your domain's DNS at the server and enable HTTPS (e.g. via Let's Encrypt /
   your platform's managed TLS). The security settings in `settings.py` (HSTS, secure
   cookies, SSL redirect) activate automatically once `DEBUG=False`.

## WhatsApp Integration

The confirmation page includes a "Send via WhatsApp" button that opens a pre-filled
message to the business's WhatsApp number (`BUSINESS_WHATSAPP` / Business Info in
admin) summarizing the booking. The Contact page and footer also link directly to
`wa.me/<number>` for quick customer chats.

## Notes on the Frontend Approach

Tailwind CSS is loaded via CDN (`cdn.tailwindcss.com`) with a small inline config
defining the Akara color palette (`akara-gold`, `akara-brown`, `akara-green`,
`akara-cream`) and fonts. This avoids requiring Node.js/npm for styling while keeping
the design fully customizable. For a larger production build, you can migrate to a
compiled Tailwind setup (`tailwindcss` CLI or PostCSS) without changing the HTML
class names.

## Extending Further

- Add Django REST Framework if you want a mobile app or SPA frontend later.
- Add `django-allauth` for social login.
- Add Celery + a task queue for automated WhatsApp/SMS/email notifications.
- Add `django-storages` + S3 for scalable media storage in production.
