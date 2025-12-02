# Backend Task — Users API

A Django-based REST API for user management with JWT authentication, role-based access control, and complete validation.

## Features

- User registration with strong password validation
- JWT-based authentication (login with email or username)
- Role-based access control (User / Admin)
- Users list endpoint (admin only)
- User update and deletion (owner or admin)
- Email uniqueness validation
- Database persistence with SQLite (production-ready for PostgreSQL/MySQL)

## Quick Setup

1. Create and activate a Python virtualenv (optional but recommended).
2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run migrations and create a superuser:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Run the server:

```powershell
python manage.py runserver 127.0.0.1:8000
```

API Endpoints

- POST /api/register/
  - Registers a new user.
  - Required JSON body: `username`, `email`, `password`, `password_confirm`.
  - Password rules: at least 8 chars, include at least one digit and one uppercase letter.
  - Response on success: 201 with created user's `username` and `email`.

- POST /api/login/
  - Returns JWT access and refresh tokens.
  - Accepts JSON body: either `{"username":..., "password":...}` or `{ "email":..., "password":... }`.
  - The token response includes `role` and `username` in the JSON body.

- POST /api/token/refresh/
  - Standard JWT refresh endpoint from `djangorestframework-simplejwt`.

- GET /api/users/
  - Returns list of users. Requires authentication and admin role.

- GET /api/users/<id>/, PUT/PATCH, DELETE
  - Retrieve/update/delete specific user. Requires owner or admin (only admin can act on any user).

- GET /api/users/me/
  - Retrieve current authenticated user's details. Requires authentication.

Validation rules

- All registration fields are required.
- Email must be unique (model enforces `unique=True`).
- Password must be at least 8 characters, include at least one digit and one uppercase letter.
- `role` is assigned server-side and cannot be set by the client during registration.

Testing with Postman / curl / PowerShell

Register (curl):

```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","email":"alice@example.com","password":"Aa123456","password_confirm":"Aa123456"}'
```

Login (PowerShell example):

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/login/' -Method POST -Body (ConvertTo-Json @{email='alice@example.com'; password='Aa123456'}) -ContentType 'application/json'
```

Using the token for authenticated requests:

```powershell
$tok = (Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/login/' -Method POST -Body (ConvertTo-Json @{email='alice@example.com'; password='Aa123456'}) -ContentType 'application/json').access
Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/users/' -Headers @{ Authorization = "Bearer $tok" }
```

Notes and security

- In production, set `DEBUG = False` and configure `ALLOWED_HOSTS` and secret management appropriately.
- For production deployments use a real DB (Postgres/MySQL) — the project currently uses SQLite for quick setup.
- `role` field is managed server-side; to create admin accounts use the Django admin or `createsuperuser`.

## Postman Collection

A pre-configured Postman collection (`postman_collection.json`) is included for testing all endpoints. Import it and set the `base_url` variable to `http://127.0.0.1:8000`.

## Running Tests

```powershell
python manage.py test --verbosity 2
```

## Project Structure

```
accounts/          - User app
├── models.py      - Custom User model
├── views.py       - API views
├── serializers.py - Request/response serialization and validation
├── permissions.py - Role-based permissions
├── urls.py        - Endpoint routing
└── tests.py       - Unit tests
```

## Security Notes

- In production, set `DEBUG = False` and configure `ALLOWED_HOSTS` appropriately
- Use environment variables for `SECRET_KEY` and sensitive settings
- Deploy with a production-grade database (PostgreSQL/MySQL)
- `role` field is managed server-side only; use `createsuperuser` to create admin accounts 
