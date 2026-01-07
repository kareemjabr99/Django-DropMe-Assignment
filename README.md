# DropMe Backend Assignment --- Django REST API

This project implements **Task 1 and Task 2** of the backend internship
assignment using **Django** and **Django REST Framework** with **JWT
authentication**.

It provides: - User authentication (JWT) - Recycling deposit logging
with reward points calculation - User recycling summary (total weight
and points) - Recycling Vending Machine (RVM) discovery and status
listing

------------------------------------------------------------------------

## Setup Instructions

### 1. Clone the repository

``` bash
git clone https://github.com/kareemjabr99/Django-DropMe-Assignment.git
cd dropme_backend
```

### 2. Create and activate virtual environment

``` bash
python -m venv venv
source venv/bin/activate  # macOS / Linux
# venv\Scripts\activate   # Windows
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Run database migrations

``` bash
python manage.py migrate
```

### 5. Create admin user (for admin panel)

``` bash
python manage.py createsuperuser
```

### 6. Run development server

``` bash
python manage.py runserver
```

Server will be available at:\
http://127.0.0.1:8000/

Admin panel:\
http://127.0.0.1:8000/admin/

------------------------------------------------------------------------

## Authentication (JWT)

All protected endpoints require JWT authentication.

### Register

POST `/api/auth/register/`

Request body:

``` json
{
  "username": "new_user",
  "email": "user@example.com",
  "password": "strongpassword123"
}
```

------------------------------------------------------------------------

### Login

POST `/api/auth/login/`

Request body:

``` json
{
  "username": "new_user",
  "password": "strongpassword123"
}
```

Response:

``` json
{
  "refresh": "...",
  "access": "..."
}
```

Use the **access token** in all protected requests:

Header:

    Authorization: Bearer <access_token>

------------------------------------------------------------------------

## Task 1 --- Recycling Deposit & Rewards

### Create Deposit

POST `/api/recycling/deposit/`

Headers:

    Authorization: Bearer <access_token>

Request body:

``` json
{
  "rvm": 1,
  "weight_grams": 2500,
  "material_type": "metal"
}
```

Reward calculation rules: - Plastic → 1 point per kg - Metal → 3 points
per kg - Glass → 2 points per kg

Response:

``` json
{
  "message": "Deposit recorded successfully",
  "activity_id": 5,
  "rvm_location": "RVM Downtown",
  "points_awarded": 7
}
```

Notes: - Weight must be greater than zero. - Deposits are not allowed on
inactive machines. - Reward points are calculated server-side.

------------------------------------------------------------------------

### User Recycling Summary

GET `/api/recycling/summary/`

Headers:

    Authorization: Bearer <access_token>

Response:

``` json
{
  "total_weight_grams": 2500,
  "total_points": 7
}
```

------------------------------------------------------------------------

## Task 2 --- RVM Discovery & Status

### List Active Machines

GET `/api/machines/active/`

Headers:

    Authorization: Bearer <access_token>

Response:

``` json
[
  {
    "id": 1,
    "location": "RVM Downtown",
    "status": "active",
    "last_usage": "2026-01-07T19:02:11Z"
  }
]
```

------------------------------------------------------------------------

### Filter by Recent Activity

GET `/api/machines/active/?within_hours=24`

Returns only machines that were used in the last X hours.

------------------------------------------------------------------------

## Design Notes

-   Weight is stored in grams to avoid floating point precision issues.
-   Reward points are calculated server-side to prevent client
    manipulation.
-   Time-based filtering uses timezone-aware timestamps via Django
    utilities.
-   All filtering and ordering is performed at the database level for
    performance.
-   JWT authentication is used for stateless and scalable API security.

------------------------------------------------------------------------

## Technologies Used

-   Python 3
-   Django
-   Django REST Framework
-   SimpleJWT (JWT Authentication)
-   SQLite (development database)

------------------------------------------------------------------------

## Project Structure

    config/        → project settings and URLs
    accounts/      → user registration and auth logic
    recycling/     → deposits and user summary
    machines/      → RVM models and discovery endpoints

------------------------------------------------------------------------


Thank you for reviewing my submission.
