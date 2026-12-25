from fastapi import APIRouter
from app.api.v1.endpoints.endpoints import (
    auth_router,
    student_router,
    job_router,
    application_router,
    resume_router,
    interview_router,
    offer_router,
    admin_router
)

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(student_router)
api_router.include_router(job_router)
api_router.include_router(application_router)
api_router.include_router(resume_router)
api_router.include_router(interview_router)
api_router.include_router(offer_router)
api_router.include_router(admin_router)
