# URL Shortener API

A RESTful URL shortening service built with **Django** and **Django REST Framework (DRF)** that converts long URLs into compact short codes, handles concurrent traffic safely, prevents duplicate URLs, and tracks access metrics.

## Features

- **Automatic Short Code Generation:** Generates short codes via a custom service (`services.py`) with retry loops inside atomic database transactions (`transaction.atomic()`) to safely handle collisions.
- **Duplicate URL Protection & Concurrency Safety:** Enforces uniqueness on `original_url` at both the validation layer and the database level (`unique=True`), catching `IntegrityError` race conditions and returning the existing `short_url` cleanly.
- **Read-Only & Creation Validation:** Keeps `short_url`, `created_at`, and `access_cnt` protected on updates while rejecting manual `short_url` values on creation so codes are always generated automatically.
- **Hit Tracking & Lookup:** Resolves short codes, increments `access_cnt`, and supports CRUD operations plus analytics queries ordered by usage.
- **Django Admin Integration:** Registers the `URL` model in Django Admin for straightforward inspection and management.

## Project Structure

```text
.
├── manage.py
├── .gitignore
├── README.md
└── Shortener/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py        # URL model with unique constraints and tracking fields
    ├── serializers.py   # Custom validation, ModelSerializer logic, and transaction handling
    ├── services.py      # Short code generation logic
    ├── urls.py          # App URL routing
    └── views.py         # API views for create, retrieve, update, delete, and analytics
```

## Setup & Installation (PowerShell)

1. **Clone the repository and enter the project directory:**

   ```powershell
   git clone [https://github.com/nurik008/URL-Shortener.git](https://github.com/nurik008/URL-Shortener.git)
   cd URL-Shortener
   ```

2. **Create and activate a virtual environment:**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**

   ```powershell
   pip install django djangorestframework
   ```

4. **Apply migrations and run the development server:**

   ```powershell
   python manage.py migrate
   python manage.py runserver
   ```

## API Request Examples (PowerShell)

> Note: Adjust the `/api` prefix or route paths below if your root `urls.py` or app `urls.py` uses different URL patterns.

### 1. Create a Short URL (`POST`)

```powershell
Invoke-RestMethod -Uri "[http://127.0.0.1:8000/api/shorten/](http://127.0.0.1:8000/api/shorten/)" `
  -Method Post `
  -ContentType "application/json" `
  -Body (@{ original_url = "[https://www.djangoproject.com/start/](https://www.djangoproject.com/start/)" } | ConvertTo-Json)
```

### 2. Retrieve a URL (`GET`)

```powershell
# Via URL path
Invoke-RestMethod -Uri "[http://127.0.0.1:8000/api/urls/](http://127.0.0.1:8000/api/urls/)<short_code>/" -Method Get

# Via query string (if supported by your view/URLs)
Invoke-RestMethod -Uri "[http://127.0.0.1:8000/api/retrieve/?short_url=](http://127.0.0.1:8000/api/retrieve/?short_url=)<short_code>" -Method Get
```

### 3. Full Update (`PUT`)

Test updating `original_url` while sending read-only fields (`short_url`, `created_at`, `access_cnt`) to verify they remain protected:

```powershell
Invoke-RestMethod -Uri "[http://127.0.0.1:8000/api/urls/](http://127.0.0.1:8000/api/urls/)<short_code>/" `
  -Method Put `
  -ContentType "application/json" `
  -Body (@{
      original_url = "[https://docs.djangoproject.com/en/stable/](https://docs.djangoproject.com/en/stable/)"
      short_url    = "custom1"
      created_at   = "2000-01-01T00:00:00Z"
      access_cnt   = 999999
    } | ConvertTo-Json)
```

### 4. Partial Update (`PATCH`)

```powershell
Invoke-RestMethod -Uri "[http://127.0.0.1:8000/api/urls/](http://127.0.0.1:8000/api/urls/)<short_code>/" `
  -Method Patch `
  -ContentType "application/json" `
  -Body (@{ original_url = "[https://docs.djangoproject.com/en/stable/](https://docs.djangoproject.com/en/stable/)" } | ConvertTo-Json)
```

## Pushing to GitHub (PowerShell)

### First-Time Push

```powershell
git init
git add .
git commit -m "Initial commit: Django URL shortener API"
git branch -M main
git remote add origin [https://github.com/nurik008/URL-Shortener.git](https://github.com/nurik008/URL-Shortener.git)
git push -u origin main
```

### Handling "Refusing to Merge Unrelated Histories"

- **If you want to keep remote files (such as `README.md` or `.gitignore`) and merge histories:**

  ```powershell
  git pull origin main --allow-unrelated-histories
  git push -u origin main
  ```

- **If you want your local `main` branch to replace an unrelated remote history:**

  ```powershell
  git push -u origin main --force-with-lease
  ```

### Ongoing Updates

```powershell
git status
git add .
git commit -m "Describe your changes"
git push
```

## Tech Stack

- **Python**
- **Django**
- **Django REST Framework**