import datetime
from typing import List, Optional
from sqlalchemy import String, Integer, Float, Boolean, DateTime, ForeignKey, Text, JSON, Table, Column, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.db import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[Optional[str]] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(50), default="student") # student, officer, hr, admin
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    profile: Mapped[Optional["UserProfile"]] = relationship("UserProfile", back_populates="user", uselist=False)
    refresh_tokens: Mapped[List["RefreshToken"]] = relationship("RefreshToken", back_populates="user")
    oauth_accounts: Mapped[List["OAuthAccount"]] = relationship("OAuthAccount", back_populates="user")
    audit_logs: Mapped[List["AuditLog"]] = relationship("AuditLog", back_populates="user")
    student: Mapped[Optional["Student"]] = relationship("Student", back_populates="user", uselist=False)
    company: Mapped[Optional["Company"]] = relationship("Company", back_populates="user", uselist=False)

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(100))
    phone: Mapped[Optional[str]] = mapped_column(String(20))
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500))
    bio: Mapped[Optional[str]] = mapped_column(Text)
    address: Mapped[Optional[str]] = mapped_column(Text)

    user: Mapped["User"] = relationship("User", back_populates="profile")

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    token: Mapped[str] = mapped_column(String(500), unique=True, index=True)
    expires_at: Mapped[datetime.datetime] = mapped_column(DateTime)
    revoked: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    user: Mapped["User"] = relationship("User", back_populates="refresh_tokens")

class OAuthAccount(Base):
    __tablename__ = "oauth_accounts"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    provider: Mapped[str] = mapped_column(String(50)) # e.g., google
    provider_user_id: Mapped[str] = mapped_column(String(255), index=True)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    user: Mapped["User"] = relationship("User", back_populates="oauth_accounts")

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    action: Mapped[str] = mapped_column(String(255))
    ip_address: Mapped[Optional[str]] = mapped_column(String(45))
    user_agent: Mapped[Optional[str]] = mapped_column(String(500))
    details: Mapped[Optional[dict]] = mapped_column(JSON)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    user: Mapped[Optional["User"]] = relationship("User", back_populates="audit_logs")

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    roll_number: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    department: Mapped[str] = mapped_column(String(100))
    batch_year: Mapped[int] = mapped_column(Integer)
    cgpa: Mapped[float] = mapped_column(Float)
    backlogs: Mapped[int] = mapped_column(Integer, default=0)
    resume_url: Mapped[Optional[str]] = mapped_column(String(500))
    placement_status: Mapped[str] = mapped_column(String(50), default="unplaced") # unplaced, placed, dream_placed

    user: Mapped["User"] = relationship("User", back_populates="student")
    skills: Mapped[List["StudentSkill"]] = relationship("StudentSkill", back_populates="student")
    education: Mapped[List["StudentEducation"]] = relationship("StudentEducation", back_populates="student")
    projects: Mapped[List["StudentProject"]] = relationship("StudentProject", back_populates="student")
    experience: Mapped[List["StudentExperience"]] = relationship("StudentExperience", back_populates="student")
    resumes: Mapped[List["Resume"]] = relationship("Resume", back_populates="student")
    applications: Mapped[List["JobApplication"]] = relationship("JobApplication", back_populates="student")
    placements: Mapped[List["Placement"]] = relationship("Placement", back_populates="student")
    predictions: Mapped[List["PlacementPrediction"]] = relationship("PlacementPrediction", back_populates="student")
    skill_gap_analyses: Mapped[List["SkillGapAnalysis"]] = relationship("SkillGapAnalysis", back_populates="student")
    assessment_submissions: Mapped[List["AssessmentSubmission"]] = relationship("AssessmentSubmission", back_populates="student")
    offers: Mapped[List["Offer"]] = relationship("Offer", back_populates="student")

class StudentSkill(Base):
    __tablename__ = "student_skills"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    skill_name: Mapped[str] = mapped_column(String(100), index=True)
    proficiency_level: Mapped[str] = mapped_column(String(50)) # beginner, intermediate, expert

    student: Mapped["Student"] = relationship("Student", back_populates="skills")

class StudentEducation(Base):
    __tablename__ = "student_education"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    institution: Mapped[str] = mapped_column(String(255))
    degree: Mapped[str] = mapped_column(String(100))
    field_of_study: Mapped[str] = mapped_column(String(100))
    start_date: Mapped[datetime.date] = mapped_column(DateTime) # store as date
    end_date: Mapped[Optional[datetime.date]] = mapped_column(DateTime)
    grade: Mapped[str] = mapped_column(String(50))

    student: Mapped["Student"] = relationship("Student", back_populates="education")

class StudentProject(Base):
    __tablename__ = "student_projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    technologies: Mapped[str] = mapped_column(String(500)) # comma separated or JSON
    link: Mapped[Optional[str]] = mapped_column(String(500))
    role: Mapped[Optional[str]] = mapped_column(String(100))

    student: Mapped["Student"] = relationship("Student", back_populates="projects")

class StudentExperience(Base):
    __tablename__ = "student_experience"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    company: Mapped[str] = mapped_column(String(255))
    title: Mapped[str] = mapped_column(String(100))
    start_date: Mapped[datetime.date] = mapped_column(DateTime)
    end_date: Mapped[Optional[datetime.date]] = mapped_column(DateTime)
    description: Mapped[str] = mapped_column(Text)

    student: Mapped["Student"] = relationship("Student", back_populates="experience")

class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    industry: Mapped[str] = mapped_column(String(100))
    website: Mapped[Optional[str]] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(Text)
    logo_url: Mapped[Optional[str]] = mapped_column(String(500))
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)

    user: Mapped["User"] = relationship("User", back_populates="company")
    contacts: Mapped[List["CompanyContact"]] = relationship("CompanyContact", back_populates="company")
    jobs: Mapped[List["Job"]] = relationship("Job", back_populates="company")

class CompanyContact(Base):
    __tablename__ = "company_contacts"

    id: Mapped[int] = mapped_column(primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255))
    phone: Mapped[Optional[str]] = mapped_column(String(20))
    role: Mapped[str] = mapped_column(String(100))

    company: Mapped["Company"] = relationship("Company", back_populates="contacts")

class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255), index=True)
    description: Mapped[str] = mapped_column(Text)
    requirements: Mapped[str] = mapped_column(Text)
    skills_required: Mapped[str] = mapped_column(String(1000)) # e.g., JSON list or comma separated
    location: Mapped[str] = mapped_column(String(255))
    job_type: Mapped[str] = mapped_column(String(50)) # full-time, internship, contract
    salary_package: Mapped[float] = mapped_column(Float)
    min_cgpa: Mapped[float] = mapped_column(Float, default=0.0)
    max_backlogs: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String(50), default="open") # draft, open, closed
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    deadline: Mapped[datetime.datetime] = mapped_column(DateTime)

    company: Mapped["Company"] = relationship("Company", back_populates="jobs")
    applications: Mapped[List["JobApplication"]] = relationship("JobApplication", back_populates="job")
    placements: Mapped[List["Placement"]] = relationship("Placement", back_populates="job")
    skill_gap_analyses: Mapped[List["SkillGapAnalysis"]] = relationship("SkillGapAnalysis", back_populates="job")
    assessments: Mapped[List["Assessment"]] = relationship("Assessment", back_populates="job")
    offers: Mapped[List["Offer"]] = relationship("Offer", back_populates="job")

class JobApplication(Base):
    __tablename__ = "job_applications"

    id: Mapped[int] = mapped_column(primary_key=True)
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    resume_id: Mapped[Optional[int]] = mapped_column(ForeignKey("resumes.id", ondelete="SET NULL"))
    status: Mapped[str] = mapped_column(String(50), default="applied") # applied, resume_screened, assessment, interview, offered, rejected
    applied_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    updated_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    job: Mapped["Job"] = relationship("Job", back_populates="applications")
    student: Mapped["Student"] = relationship("Student", back_populates="applications")
    resume: Mapped[Optional["Resume"]] = relationship("Resume", back_populates="applications")
    interviews: Mapped[List["Interview"]] = relationship("Interview", back_populates="application")
    offers: Mapped[List["Offer"]] = relationship("Offer", back_populates="application")

class Resume(Base):
    __tablename__ = "resumes"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    file_path: Mapped[str] = mapped_column(String(500))
    raw_text: Mapped[Optional[str]] = mapped_column(Text)
    parsed_data: Mapped[Optional[dict]] = mapped_column(JSON)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    student: Mapped["Student"] = relationship("Student", back_populates="resumes")
    ai_scores: Mapped[List["AIResumeScore"]] = relationship("AIResumeScore", back_populates="resume")
    applications: Mapped[List["JobApplication"]] = relationship("JobApplication", back_populates="resume")

class AIResumeScore(Base):
    __tablename__ = "ai_resume_scores"

    id: Mapped[int] = mapped_column(primary_key=True)
    resume_id: Mapped[int] = mapped_column(ForeignKey("resumes.id", ondelete="CASCADE"))
    overall_score: Mapped[int] = mapped_column(Integer)
    ats_score: Mapped[int] = mapped_column(Integer)
    feedback: Mapped[str] = mapped_column(Text)
    recommendations: Mapped[Optional[dict]] = mapped_column(JSON)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    resume: Mapped["Resume"] = relationship("Resume", back_populates="ai_scores")

class SkillGapAnalysis(Base):
    __tablename__ = "skill_gap_analyses"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id", ondelete="CASCADE"))
    matching_skills: Mapped[Optional[dict]] = mapped_column(JSON) # list of matching
    missing_skills: Mapped[Optional[dict]] = mapped_column(JSON)  # list of missing
    recommendation_text: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    student: Mapped["Student"] = relationship("Student", back_populates="skill_gap_analyses")
    job: Mapped["Job"] = relationship("Job", back_populates="skill_gap_analyses")

class Assessment(Base):
    __tablename__ = "assessments"

    id: Mapped[int] = mapped_column(primary_key=True)
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    duration_minutes: Mapped[int] = mapped_column(Integer)
    total_marks: Mapped[int] = mapped_column(Integer)
    pass_percentage: Mapped[int] = mapped_column(Integer, default=40)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    job: Mapped["Job"] = relationship("Job", back_populates="assessments")
    questions: Mapped[List["AssessmentQuestion"]] = relationship("AssessmentQuestion", back_populates="assessment")
    submissions: Mapped[List["AssessmentSubmission"]] = relationship("AssessmentSubmission", back_populates="assessment")

class AssessmentQuestion(Base):
    __tablename__ = "assessment_questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id", ondelete="CASCADE"))
    question_text: Mapped[str] = mapped_column(Text)
    type: Mapped[str] = mapped_column(String(50)) # mcq, coding
    options: Mapped[Optional[dict]] = mapped_column(JSON) # options if MCQ
    correct_answer: Mapped[Optional[str]] = mapped_column(Text)
    boilerplate_code: Mapped[Optional[str]] = mapped_column(Text)
    test_cases: Mapped[Optional[dict]] = mapped_column(JSON) # input/output pairs for coding
    difficulty: Mapped[str] = mapped_column(String(50)) # easy, medium, hard

    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="questions")
    coding_submissions: Mapped[List["CodingSubmission"]] = relationship("CodingSubmission", back_populates="question")

class AssessmentSubmission(Base):
    __tablename__ = "assessment_submissions"

    id: Mapped[int] = mapped_column(primary_key=True)
    assessment_id: Mapped[int] = mapped_column(ForeignKey("assessments.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    status: Mapped[str] = mapped_column(String(50), default="submitted") # submitted, graded
    score: Mapped[int] = mapped_column(Integer, default=0)
    start_time: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    submit_time: Mapped[Optional[datetime.datetime]] = mapped_column(DateTime)

    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="submissions")
    student: Mapped["Student"] = relationship("Student", back_populates="assessment_submissions")
    coding_submissions: Mapped[List["CodingSubmission"]] = relationship("CodingSubmission", back_populates="submission")

class CodingSubmission(Base):
    __tablename__ = "coding_submissions"

    id: Mapped[int] = mapped_column(primary_key=True)
    submission_id: Mapped[int] = mapped_column(ForeignKey("assessment_submissions.id", ondelete="CASCADE"))
    question_id: Mapped[int] = mapped_column(ForeignKey("assessment_questions.id", ondelete="CASCADE"))
    language: Mapped[str] = mapped_column(String(50))
    code: Mapped[str] = mapped_column(Text)
    test_cases_passed: Mapped[int] = mapped_column(Integer, default=0)
    execution_time: Mapped[float] = mapped_column(Float, default=0.0)
    status: Mapped[str] = mapped_column(String(50)) # pass, fail, compile_error

    submission: Mapped["AssessmentSubmission"] = relationship("AssessmentSubmission", back_populates="coding_submissions")
    question: Mapped["AssessmentQuestion"] = relationship("AssessmentQuestion", back_populates="coding_submissions")

class Placement(Base):
    __tablename__ = "placements"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id", ondelete="CASCADE"))
    package_offered: Mapped[float] = mapped_column(Float)
    offer_letter_url: Mapped[Optional[str]] = mapped_column(String(500))
    date_of_placement: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    student: Mapped["Student"] = relationship("Student", back_populates="placements")
    job: Mapped["Job"] = relationship("Job", back_populates="placements")

class PlacementPrediction(Base):
    __tablename__ = "placement_predictions"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    probability: Mapped[float] = mapped_column(Float)
    predicted_status: Mapped[str] = mapped_column(String(50)) # placed, unplaced
    model_version: Mapped[str] = mapped_column(String(50))
    features_used: Mapped[Optional[dict]] = mapped_column(JSON)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    student: Mapped["Student"] = relationship("Student", back_populates="predictions")

class Interview(Base):
    __tablename__ = "interviews"

    id: Mapped[int] = mapped_column(primary_key=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("job_applications.id", ondelete="CASCADE"))
    interviewer_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    interview_type: Mapped[str] = mapped_column(String(100)) # HR, Technical, System Design
    scheduled_time: Mapped[datetime.datetime] = mapped_column(DateTime)
    duration_minutes: Mapped[int] = mapped_column(Integer, default=30)
    meeting_link: Mapped[Optional[str]] = mapped_column(String(500))
    status: Mapped[str] = mapped_column(String(50), default="scheduled") # scheduled, completed, cancelled

    application: Mapped["JobApplication"] = relationship("JobApplication", back_populates="interviews")
    interviewer: Mapped[Optional["User"]] = relationship("User")
    feedback: Mapped[List["InterviewFeedback"]] = relationship("InterviewFeedback", back_populates="interview")

class InterviewFeedback(Base):
    __tablename__ = "interview_feedback"

    id: Mapped[int] = mapped_column(primary_key=True)
    interview_id: Mapped[int] = mapped_column(ForeignKey("interviews.id", ondelete="CASCADE"))
    rating: Mapped[int] = mapped_column(Integer) # 1-10
    comments: Mapped[str] = mapped_column(Text)
    recommendation: Mapped[str] = mapped_column(String(100)) # hire, no_hire, strong_hire

    interview: Mapped["Interview"] = relationship("Interview", back_populates="feedback")

class Notification(Base):
    __tablename__ = "notifications"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    message: Mapped[str] = mapped_column(Text)
    type: Mapped[str] = mapped_column(String(50)) # system, email, push
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    component: Mapped[str] = mapped_column(String(100))
    action_details: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

class SystemSetting(Base):
    __tablename__ = "system_settings"

    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    value: Mapped[str] = mapped_column(Text)
    type: Mapped[str] = mapped_column(String(50)) # string, integer, boolean
    description: Mapped[Optional[str]] = mapped_column(Text)

class Offer(Base):
    __tablename__ = "offers"

    id: Mapped[int] = mapped_column(primary_key=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("job_applications.id", ondelete="CASCADE"))
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id", ondelete="CASCADE"))
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id", ondelete="CASCADE"))
    salary: Mapped[float] = mapped_column(Float)
    joining_date: Mapped[datetime.datetime] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(String(50), default="pending") # pending, accepted, rejected
    verification_qr_hash: Mapped[str] = mapped_column(String(255), unique=True, index=True)

    application: Mapped["JobApplication"] = relationship("JobApplication", back_populates="offers")
    student: Mapped["Student"] = relationship("Student", back_populates="offers")
    job: Mapped["Job"] = relationship("Job", back_populates="offers")

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    sender_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    receiver_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    message: Mapped[str] = mapped_column(Text)
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
