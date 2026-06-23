# URL Shortener

A production-style URL shortening service built with FastAPI, PostgreSQL, Redis, HTML, CSS, and JavaScript. Users can create short links, define custom aliases, track click statistics, and benefit from Redis-based caching for faster URL redirection.

---

## Features

- Generate short URLs from long URLs
- Support custom aliases
- Automatic Base62 short-code generation
- Redirect shortened URLs to original links
- Track total click counts
- View URL statistics
- Redis caching for faster lookups
- Responsive pastel-themed frontend
- PostgreSQL database persistence
- REST APIs with FastAPI

---

## Tech Stack

### Backend

- FastAPI
- SQLAlchemy
- PostgreSQL
- Redis
- Python

### Frontend

- HTML
- CSS
- JavaScript

### Utilities

- Base62 Encoding
- dotenv
- Jinja2 Templates

---

## Project Structure

```text
url-shortener
│
├── app
│   ├── routers
│   │   └── url.py
│   │
│   ├── services
│   │   └── shortener.py
│   │
│   ├── utils
│   │   └── base62.py
│   │
│   ├── cache.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── static
│   ├── style.css
│   └── script.js
│
├── templates
│   ├── index.html
│   └── stats.html
│
├── .env
├── requirements.txt
└── README.md
```

---

## API Endpoints

### Create Short URL

```http
POST /shorten
```

Request Body

```json
{
  "original_url": "https://github.com",
  "custom_code": "github"
}
```

Response

```json
{
  "short_url": "http://127.0.0.1:8000/github"
}
```

---

### Redirect

```http
GET /{short_code}
```

Example

```
http://127.0.0.1:8000/github
```

Redirects to

```
https://github.com
```

---

### URL Statistics

```http
GET /stats/{short_code}
```

Response

```json
{
  "original_url": "https://github.com",
  "short_code": "github",
  "click_count": 12,
  "created_at": "2026-06-23"
}
```

---

## Installation

Clone the repository

```bash
git clone <repo-url>
cd url-shortener
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Start PostgreSQL and Redis, then run:

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000
```

---

## Future Improvements

- QR code generation
- User authentication
- URL expiration support
- Analytics dashboard
- Docker deployment
- Rate limiting
- Custom domains
- Kubernetes deployment

---

## Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Generated URL

![Generated URL](screenshots/result.png)

### Statistics Page

![Statistics](screenshots/stats.png)

### Redis Cache

![Redis](screenshots/redis.png)

### PostgreSQL Database

![Database](screenshots/database.png)

---

## Author

**Ayush Kumar Sahu**  
Mathematics and Computing, IIT Kharagpur

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.