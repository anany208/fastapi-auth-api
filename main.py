from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from supabase_client import supabase

app = FastAPI(title="Auth API", version="1.0")


class AuthCredentials(BaseModel):
    email: str = ""
    password: str = ""


@app.get("/health")
def health():
    return {"status": "ok", "supabase_connected": bool(supabase)}


@app.post("/auth/signup")
def signup(payload: AuthCredentials):
    if not payload.email.strip() or not payload.password.strip():
        return JSONResponse(status_code=400, content={"error": "Email and password are required"})
    try:
        res = supabase.auth.sign_up(
            {"email": payload.email.strip(), "password": payload.password})
        if not res.user:
            return JSONResponse(status_code=400, content={"error": "Signup failed"})
        return JSONResponse(
            status_code=201,
            content={"user": {"id": res.user.id, "email": res.user.email}},
        )
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})


@app.post("/auth/login")
def login(payload: AuthCredentials):
    if not payload.email.strip() or not payload.password.strip():
        return JSONResponse(status_code=400, content={"error": "Email and password are required"})
    try:
        res = supabase.auth.sign_in_with_password(
            {"email": payload.email.strip(), "password": payload.password}
        )
        if not res.session:
            return JSONResponse(status_code=401, content={"error": "Invalid login credentials"})
        return {
            "access_token": res.session.access_token,
            "refresh_token": res.session.refresh_token,
            "token_type": "bearer",
        }
    except Exception:
        return JSONResponse(status_code=401, content={"error": "Invalid login credentials"})


@app.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}


@app.get("/protected/profile")
def protected_profile(request: Request):
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer ") or not auth_header.removeprefix("Bearer ").strip():
        return JSONResponse(status_code=401, content={"error": "Access token required"})
    token = auth_header.removeprefix("Bearer ").strip()
    try:
        user_res = supabase.auth.get_user(token)
        if not user_res or not user_res.user:
            return JSONResponse(status_code=401, content={"error": "Invalid or expired token"})
        u = user_res.user
        return {
            "id": u.id,
            "email": u.email,
            "created_at": str(u.created_at),
        }
    except Exception:
        return JSONResponse(status_code=401, content={"error": "Invalid or expired token"})
