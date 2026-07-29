from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.base import Base
from app.database.session import engine
from app.routers.auth import router as auth_router
from app.routers.ai import router as ai_router
from app.routers.progress import router as progress_router
from app.routers.history import router as history_router

app = FastAPI(title="AI Code Mentor", version="1.0.0")

origins = ["http://localhost:5173", "http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(ai_router)
app.include_router(progress_router)
app.include_router(history_router)


@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "AI Code Mentor API is running"}
