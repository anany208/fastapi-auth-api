from fastapi import FastAPI, Depends, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from supabase_client import supabase
from auth_guard import get_current_user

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


@app.post("/auth/logout")
def logout(user=Depends(get_current_user)):
    supabase.auth.sign_out()
    return Response(status_code=204)


@app.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}


@app.get("/protected/profile")
def protected_profile(user=Depends(get_current_user)):
    return {
        "id": user.id,
        "email": user.email,
        "created_at": str(user.created_at),
    }


@app.get("/protected/dashboard")
def protected_dashboard(user=Depends(get_current_user)):
    return {"message": f"Welcome to your dashboard, {user.email}!"}
