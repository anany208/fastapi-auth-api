# FastAPI Authentication API with Supabase

A modular REST API built with **FastAPI** and **Supabase Auth** implementing user signup, JWT login, reusable `HTTPBearer` route protection, and logout.

## Tech Stack

- **Framework:** FastAPI & Uvicorn
- **Authentication:** Supabase Auth (`supabase-py`)
- **Validation & Config:** Pydantic, `python-dotenv`

## Project Structure

```text
fastapi-auth-api/
├── main.py              # API routes (public, auth, and protected endpoints)
├── auth_guard.py        # Reusable HTTPBearer JWT verification dependency
├── supabase_client.py   # Supabase client initialization
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── swagger.png          # Swagger UI authorized endpoint verification
└── .gitignore           # Excludes .env and __pycache__
```
