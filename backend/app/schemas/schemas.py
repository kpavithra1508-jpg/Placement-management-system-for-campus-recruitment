from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# ----------------- User Schemas -----------------
class UserBase(BaseModel):
    email: EmailStr
    role: str = "student"

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    first_name: str
    last_name: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    role: str

class UserProfileResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    first_name: str
    last_name: str
    phone: Optional[str] = None
    avatar_url: Optional[str] = None
    bio: Optional[str] = None
    address: Optional[str] = None

    class Config:
        from_attributes = True

# ----------------- Student Schemas -----------------
class StudentBase(BaseModel):
    roll_number: str
    department: str
    batch_year: int
    cgpa: float
    backlogs: int = 0

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    cgpa: Optional[float] = None
    backlogs: Optional[int] = None
    placement_status: Optional[str] = None

# ----------------- Job Schemas -----------------
class JobBase(BaseModel):
    title: str
    description: str
    requirements: str
    skills_required: str
    location: str
    job_type: str
    salary_package: float
    min_cgpa: float = 0.0
    max_backlogs: int = 0
    deadline: datetime

class JobCreate(JobBase):
    pass

class JobResponse(JobBase):
    id: int
    company_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

# ----------------- Application Schemas -----------------
class ApplicationCreate(BaseModel):
    job_id: int
    resume_id: Optional[int] = None

class ApplicationResponse(BaseModel):
    id: int
    job_id: int
    student_id: int
    resume_id: Optional[int]
    status: str
    applied_at: datetime

    class Config:
        from_attributes = True

# ----------------- AI / Resume Schemas -----------------
class AIResumeScoreResponse(BaseModel):
    resume_id: int
    overall_score: int
    ats_score: int
    feedback: str
    recommendations: Optional[Dict[str, Any]] = None

class SkillGapResponse(BaseModel):
    matching_skills: List[str]
    missing_skills: List[str]
    recommendation_text: str

# ----------------- Interview Schemas -----------------
class InterviewCreate(BaseModel):
    application_id: int
    interview_type: str
    scheduled_time: datetime
    duration_minutes: int = 30
    meeting_link: Optional[str] = None

class InterviewResponse(BaseModel):
    id: int
    application_id: int
    interviewer_id: Optional[int]
    interview_type: str
    scheduled_time: datetime
    duration_minutes: int
    meeting_link: Optional[str]
    status: str

    class Config:
        from_attributes = True

# ----------------- Offer Schemas -----------------
class OfferResponse(BaseModel):
    id: int
    application_id: int
    student_id: int
    job_id: int
    salary: float
    joining_date: datetime
    status: str
    verification_qr_hash: str

    class Config:
        from_attributes = True

# ----------------- Prediction Schemas -----------------
class PredictionResponse(BaseModel):
    student_id: int
    probability: float
    predicted_status: str
    model_version: str

# ----------------- Reports & Audit Schemas -----------------
class AuditLogResponse(BaseModel):
    id: int
    action: str
    created_at: datetime
    details: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True
