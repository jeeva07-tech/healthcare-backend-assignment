# Healthcare Backend — Django Assignment

## Stack
- Django
- Django REST Framework
- PostgreSQL
- SimpleJWT
- Environment variables

## Setup

1. Create PostgreSQL database:
   `healthcare_db`

2. Create and activate a virtual environment:
   `python -m venv venv`
   Windows: `venv\Scripts\activate`

3. Install:
   `pip install -r requirements.txt`

4. Copy `.env.example` to `.env` and update PostgreSQL credentials.

5. Run migrations:
   `python manage.py makemigrations api`
   `python manage.py migrate`

6. Optional admin:
   `python manage.py createsuperuser`

7. Start server:
   `python manage.py runserver`

Base URL: `http://127.0.0.1:8000`

## API

### Register
POST `/api/auth/register/`
```json
{"name":"John Doe","email":"john@example.com","password":"StrongPass123"}
```

### Login
POST `/api/auth/login/`
```json
{"email":"john@example.com","password":"StrongPass123"}
```

Use the returned access token:
`Authorization: Bearer <access_token>`

### Patients
POST/GET `/api/patients/`
GET/PUT/DELETE `/api/patients/<id>/`

### Doctors
POST/GET `/api/doctors/`
GET/PUT/DELETE `/api/doctors/<id>/`

### Mappings
POST/GET `/api/mappings/`
GET `/api/mappings/<patient_id>/`
DELETE `/api/mappings/<id>/delete/`

## Notes
- Patient records are scoped to the authenticated user.
- Patient-doctor mapping only permits a user to map doctors to their own patients.
- Duplicate patient-doctor assignments are rejected by a database uniqueness constraint.
- Sensitive configuration is read from `.env`.
