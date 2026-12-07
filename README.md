
# Book Review API

A RESTful Book Review API built using Python, Django REST Framework, and SQLite. It allows authenticated users to manage books and submit reviews with ratings.

## Features

- JWT authentication using Simple JWT
- Book CRUD operations
- Review CRUD operations
- Custom permissions and ownership validation
- Nested serializers for displaying book reviews
- Average book rating using Django ORM aggregation
- Rating validation (1–5)
- One review per user per book
- Filtering, searching, and ordering
- Pagination
- Django Admin integration
- Swagger and ReDoc API documentation
- Automated API tests

## Tech Stack

- Python 3.10
- Django
- Django REST Framework
- SQLite
- Simple JWT
- django-filter
- drf-spectacular

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Siddhartha921/book-review-api.git
cd book-review-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create a superuser

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/token/` | Obtain JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |
| GET | `/api/books/` | List books |
| POST | `/api/books/` | Create a book |
| GET | `/api/books/{id}/` | Retrieve a book |
| PUT/PATCH | `/api/books/{id}/` | Update a book |
| DELETE | `/api/books/{id}/` | Delete a book |
| GET | `/api/reviews/` | List reviews |
| POST | `/api/reviews/` | Create a review |
| GET | `/api/reviews/{id}/` | Retrieve a review |
| PUT/PATCH | `/api/reviews/{id}/` | Update a review |
| DELETE | `/api/reviews/{id}/` | Delete a review |

## API Documentation

After starting the server:

- Swagger UI: http://127.0.0.1:8000/api/docs/
- ReDoc: http://127.0.0.1:8000/api/redoc/
- Django Admin: http://127.0.0.1:8000/admin/

## Filtering and Searching

Examples:

```text
/api/books/?author=James Clear
/api/books/?search=Atomic
/api/books/?ordering=title
/api/reviews/?rating=5
/api/reviews/?book=1
```

## Running Tests

```bash
python manage.py test books
```

## Database

SQLite is used as the development database.

## Author

**Siddhartha Yaganti**

GitHub: https://github.com/Siddhartha921
