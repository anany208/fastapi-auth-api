from fastapi import FastAPI
from supabase_client import supabase

app = FastAPI(title="Auth API", version="1.0")


@app.get("/health")
def health():
    return {"status": "ok", "supabase_connected": bool(supabase)}
