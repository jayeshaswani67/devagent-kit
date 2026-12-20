
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.review import router

app = FastAPI(
    title="DevAgent Kit",
    description="AI Code Review Assistant",
    version="1.0.0"
)

# CORS must be configured before including the API routes
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "DevAgent Kit API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}
