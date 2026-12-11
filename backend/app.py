from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from routes.auth import router as auth_router
from routes.profile import router as profile_router
from routes.cv import router as cv_router
from routes.history import router as history_router
from routes.fake_job import router as fake_job_router
from routes.job_matching import router as job_matching_router
from routes.career import router as career_router
from routes.cv_analysis import router as cv_analysis_router


app = FastAPI(
    title="JobShield AI API",
    description="AI-powered Job and Career Assistance Platform",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register Routers
app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(cv_router)
app.include_router(history_router)
app.include_router(fake_job_router)
app.include_router(job_matching_router)
app.include_router(career_router)
app.include_router(cv_analysis_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to JobShield AI API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "JobShield AI"
    }