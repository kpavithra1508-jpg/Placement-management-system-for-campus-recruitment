from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from typing import List, Dict, Any, Optional
import datetime
import uuid

from app.core.db import get_db
from app.api.v1.deps import get_current_user, RoleChecker
from app.models.models import (
    User, Student, StudentSkill, StudentEducation, StudentProject, StudentExperience,
    Company, Job, JobApplication, Resume, AIResumeScore, SkillGapAnalysis, Offer,
    Placement, PlacementPrediction, Interview, InterviewFeedback, SystemSetting, AuditLog
)
from app.schemas.schemas import (
    UserCreate, UserLogin, Token, UserProfileResponse, StudentCreate, StudentUpdate,
    JobCreate, JobResponse, ApplicationCreate, ApplicationResponse, AIResumeScoreResponse,
    SkillGapResponse, InterviewCreate, InterviewResponse, OfferResponse, PredictionResponse,
    AuditLogResponse
)
from app.services.services import AuthService, AIService, OfferService, PredictorService
from app.core.security import create_access_token, create_refresh_token

auth_router = APIRouter(prefix="/auth", tags=["Authentication"])
student_router = APIRouter(prefix="/students", tags=["Student Management"])
job_router = APIRouter(prefix="/jobs", tags=["Job Management"])
application_router = APIRouter(prefix="/applications", tags=["Applications"])
resume_router = APIRouter(prefix="/resumes", tags=["AI Resume Parser & ATS"])
interview_router = APIRouter(prefix="/interviews", tags=["Interview Scheduling"])
offer_router = APIRouter(prefix="/offers", tags=["Offer Letters & QR"])
admin_router = APIRouter(prefix="/admin", tags=["Admin Panel"])

# ----------------- Auth Routers -----------------
@auth_router.post("/register", response_model=UserProfileResponse)
async def register(obj_in: UserCreate, db: AsyncSession = Depends(get_db)):
    # Check if user exists
    res = await db.execute(select(User).filter(User.email == obj_in.email))
    if res.scalars().first():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = await AuthService.register_user(
        db, obj_in.email, obj_in.password, obj_in.role, obj_in.first_name, obj_in.last_name
    )
    return UserProfileResponse(
        id=user.id, email=user.email, role=user.role,
        first_name=obj_in.first_name, last_name=obj_in.last_name
    )

@auth_router.post("/login", response_model=Token)
async def login(obj_in: UserLogin, db: AsyncSession = Depends(get_db)):
    user = await AuthService.authenticate_user(db, obj_in.email, obj_in.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    access_token = create_access_token(subject=user.id)
    refresh_token = create_refresh_token(subject=user.id)
    return Token(access_token=access_token, refresh_token=refresh_token, role=user.role)

@auth_router.get("/me", response_model=UserProfileResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return UserProfileResponse(
        id=current_user.id,
        email=current_user.email,
        role=current_user.role,
        first_name=current_user.profile.first_name if current_user.profile else "",
        last_name=current_user.profile.last_name if current_user.profile else "",
        phone=current_user.profile.phone if current_user.profile else None,
        avatar_url=current_user.profile.avatar_url if current_user.profile else None,
        bio=current_user.profile.bio if current_user.profile else None,
        address=current_user.profile.address if current_user.profile else None
    )

# ----------------- Student Routers -----------------
@student_router.post("/profile", response_model=StudentUpdate)
async def create_or_update_student(
    obj_in: StudentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["student"]))
):
    res = await db.execute(select(Student).filter(Student.user_id == current_user.id))
    student = res.scalars().first()
    if student:
        student.roll_number = obj_in.roll_number
        student.department = obj_in.department
        student.batch_year = obj_in.batch_year
        student.cgpa = obj_in.cgpa
        student.backlogs = obj_in.backlogs
    else:
        student = Student(
            user_id=current_user.id,
            roll_number=obj_in.roll_number,
            department=obj_in.department,
            batch_year=obj_in.batch_year,
            cgpa=obj_in.cgpa,
            backlogs=obj_in.backlogs
        )
        db.add(student)
    await db.flush()
    return student

@student_router.get("/profile")
async def get_student_profile(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    res = await db.execute(select(Student).filter(Student.user_id == current_user.id))
    student = res.scalars().first()
    if not student:
        raise HTTPException(status_code=404, detail="Student profile not found")
    return student

# ----------------- Job Routers -----------------
@job_router.post("", response_model=JobResponse)
async def create_job(
    obj_in: JobCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["hr", "officer"]))
):
    # Find company for HR
    res = await db.execute(select(Company).filter(Company.user_id == current_user.id))
    company = res.scalars().first()
    if not company:
        # Create a mock company for profile
        company = Company(user_id=current_user.id, name=f"{current_user.profile.first_name}'s Org", industry="Tech")
        db.add(company)
        await db.flush()

    job = Job(
        company_id=company.id,
        title=obj_in.title,
        description=obj_in.description,
        requirements=obj_in.requirements,
        skills_required=obj_in.skills_required,
        location=obj_in.location,
        job_type=obj_in.job_type,
        salary_package=obj_in.salary_package,
        min_cgpa=obj_in.min_cgpa,
        max_backlogs=obj_in.max_backlogs,
        deadline=obj_in.deadline
    )
    db.add(job)
    await db.flush()
    return job

@job_router.get("", response_model=List[JobResponse])
async def list_jobs(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Job).filter(Job.status == "open"))
    return list(res.scalars().all())

# ----------------- Application Routers -----------------
@application_router.post("", response_model=ApplicationResponse)
async def apply_to_job(
    obj_in: ApplicationCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["student"]))
):
    res_student = await db.execute(select(Student).filter(Student.user_id == current_user.id))
    student = res_student.scalars().first()
    if not student:
        raise HTTPException(status_code=400, detail="Student profile required to apply")

    job_res = await db.execute(select(Job).filter(Job.id == obj_in.job_id))
    job = job_res.scalars().first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # Check cgpa constraint
    if student.cgpa < job.min_cgpa:
        raise HTTPException(status_code=400, detail="CGPA requirement not met")

    # Check backlog constraint
    if student.backlogs > job.max_backlogs:
        raise HTTPException(status_code=400, detail="Too many backlogs for this job")

    # Check duplicate application
    dup_res = await db.execute(
        select(JobApplication).filter(
            JobApplication.job_id == job.id, JobApplication.student_id == student.id
        )
    )
    if dup_res.scalars().first():
        raise HTTPException(status_code=400, detail="Already applied to this job")

    application = JobApplication(
        job_id=job.id,
        student_id=student.id,
        resume_id=obj_in.resume_id,
        status="applied"
    )
    db.add(application)
    await db.flush()
    return application

@application_router.get("/my-applications", response_model=List[ApplicationResponse])
async def get_my_applications(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["student"]))
):
    res_student = await db.execute(select(Student).filter(Student.user_id == current_user.id))
    student = res_student.scalars().first()
    if not student:
        return []
    res = await db.execute(select(JobApplication).filter(JobApplication.student_id == student.id))
    return list(res.scalars().all())

# ----------------- AI / Resume Routers -----------------
@resume_router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["student"]))
):
    res_student = await db.execute(select(Student).filter(Student.user_id == current_user.id))
    student = res_student.scalars().first()
    if not student:
        raise HTTPException(status_code=400, detail="Student profile not initialized")

    file_bytes = await file.read()
    raw_text = file_bytes.decode("utf-8", errors="ignore")
    parsed_info = AIService.parse_resume_text(raw_text)

    # Save resume
    resume = Resume(
        student_id=student.id,
        file_path=f"uploads/{uuid.uuid4()}_{file.filename}",
        raw_text=raw_text,
        parsed_data=parsed_info
    )
    db.add(resume)
    await db.flush()

    # Generate initial AI ATS score
    score_details = AIService.calculate_ats_score(parsed_info.get("skills", []), ["python", "react", "postgres", "docker"])
    ai_score = AIResumeScore(
        resume_id=resume.id,
        overall_score=score_details["score"],
        ats_score=score_details["ats_score"],
        feedback=score_details["feedback"],
        recommendations=score_details["recommendations"]
    )
    db.add(ai_score)
    await db.flush()

    return {"resume_id": resume.id, "ats_score": score_details["ats_score"], "feedback": score_details["feedback"]}

# ----------------- Interview Routers -----------------
@interview_router.post("", response_model=InterviewResponse)
async def schedule_interview(
    obj_in: InterviewCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["hr", "officer"]))
):
    interview = Interview(
        application_id=obj_in.application_id,
        interviewer_id=current_user.id,
        interview_type=obj_in.interview_type,
        scheduled_time=obj_in.scheduled_time,
        duration_minutes=obj_in.duration_minutes,
        meeting_link=obj_in.meeting_link,
        status="scheduled"
    )
    db.add(interview)
    await db.flush()
    return interview

# ----------------- Offer & QR Routers -----------------
@offer_router.get("/{offer_id}/verify/{qr_hash}")
async def verify_offer(
    offer_id: int,
    qr_hash: str,
    db: AsyncSession = Depends(get_db)
):
    res = await db.execute(select(Offer).filter(Offer.id == offer_id, Offer.verification_qr_hash == qr_hash))
    offer = res.scalars().first()
    if not offer:
        raise HTTPException(status_code=404, detail="Offer not valid or tempered.")
    return {"status": "verified", "salary": offer.salary, "joining_date": offer.joining_date}

# ----------------- Prediction Routers -----------------
@student_router.post("/predict-placement", response_model=PredictionResponse)
async def run_prediction(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["student"]))
):
    res_student = await db.execute(select(Student).filter(Student.user_id == current_user.id))
    student = res_student.scalars().first()
    if not student:
        raise HTTPException(status_code=400, detail="Student profile not found")

    # Count skills
    skills_res = await db.execute(select(StudentSkill).filter(StudentSkill.student_id == student.id))
    skills_count = len(skills_res.scalars().all())

    pred = PredictorService.predict_placement(student.cgpa, student.backlogs, skills_count)
    
    prediction = PlacementPrediction(
        student_id=student.id,
        probability=pred["probability"],
        predicted_status=pred["predicted_status"],
        model_version=pred["model_version"]
    )
    db.add(prediction)
    await db.flush()

    return PredictionResponse(
        student_id=student.id,
        probability=prediction.probability,
        predicted_status=prediction.predicted_status,
        model_version=prediction.model_version
    )

# ----------------- Admin Panel & Logs Routers -----------------
@admin_router.get("/audit-logs", response_model=List[AuditLogResponse])
async def list_audit_logs(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(RoleChecker(["admin", "officer"]))
):
    res = await db.execute(select(AuditLog).order_by(AuditLog.created_at.desc()).limit(100))
    return list(res.scalars().all())
