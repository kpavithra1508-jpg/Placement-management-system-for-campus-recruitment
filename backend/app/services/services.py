import os
import hashlib
import qrcode
import json
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from io import BytesIO

from app.core.security import verify_password, get_password_hash, create_access_token, create_refresh_token
from app.models.models import User, UserProfile, Student, Job, JobApplication, AIResumeScore, SkillGapAnalysis, Offer, PlacementPrediction
from app.repositories.repositories import user_repo, student_repo

# --- Authentication Service ---
class AuthService:
    @staticmethod
    async def authenticate_user(db: AsyncSession, email: str, password: str) -> Optional[User]:
        user = await user_repo.get_by_email(db, email)
        if not user or not user.password_hash:
            return None
        if not verify_password(password, user.password_hash):
            return None
        return user

    @staticmethod
    async def register_user(db: AsyncSession, email: str, password: str, role: str, first_name: str, last_name: str) -> User:
        hashed_password = get_password_hash(password)
        db_user = User(email=email, password_hash=hashed_password, role=role, is_active=True, is_verified=False)
        db.add(db_user)
        await db.flush()

        profile = UserProfile(user_id=db_user.id, first_name=first_name, last_name=last_name)
        db.add(profile)
        await db.flush()

        return db_user

# --- AI & Resume Service ---
class AIService:
    @staticmethod
    def parse_resume_text(text: str) -> Dict[str, Any]:
        # Simulates AI/NLP parsing of resume text for key attributes
        text_lower = text.lower()
        skills = []
        possible_skills = ["python", "javascript", "react", "next.js", "node.js", "typescript", "postgres", "docker", "aws", "machine learning", "java", "c++"]
        for skill in possible_skills:
            if skill in text_lower:
                skills.append(skill)
        
        education = "B.Tech Computer Science" if "computer" in text_lower or "cset" in text_lower else "Bachelor Degree"
        return {"skills": skills, "education": education, "languages": ["English"]}

    @staticmethod
    def calculate_ats_score(resume_skills: List[str], job_skills: List[str]) -> Dict[str, Any]:
        if not job_skills:
            return {"score": 75, "feedback": "Job description does not specify required skills."}
        
        matched = [s for s in resume_skills if s.lower() in [js.lower() for js in job_skills]]
        match_ratio = len(matched) / len(job_skills)
        score = int(match_ratio * 100)
        
        # Ensure a base score
        score = max(score, 45)
        
        feedback = f"Matched skills: {', '.join(matched)}. Missing skills: {', '.join(set(job_skills) - set(matched))}."
        recommendations = {
            "add_skills": list(set(job_skills) - set(matched)),
            "formatting": "Use standard font sizes and bullet points."
        }
        
        return {
            "score": score,
            "ats_score": min(score + 10, 100),
            "feedback": feedback,
            "recommendations": recommendations
        }

# --- Offer Letter Service ---
class OfferService:
    @staticmethod
    def generate_qr_code(hash_str: str) -> bytes:
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(f"https://placement.enterprise.com/verify-offer/{hash_str}")
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buf = BytesIO()
        img.save(buf, format="PNG")
        return buf.getvalue()

    @staticmethod
    def generate_offer_pdf(student_name: str, job_title: str, company_name: str, salary: float, qr_hash: str) -> bytes:
        # Generates basic PDF letter
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        styles = getSampleStyleSheet()
        
        story = [
            Paragraph(f"<b>OFFER OF EMPLOYMENT</b>", styles["Title"]),
            Spacer(1, 20),
            Paragraph(f"Dear {student_name},", styles["Normal"]),
            Spacer(1, 10),
            Paragraph(f"We are pleased to offer you the position of <b>{job_title}</b> at <b>{company_name}</b>.", styles["Normal"]),
            Spacer(1, 10),
            Paragraph(f"Your annual package will be <b>${salary:,.2f}</b>.", styles["Normal"]),
            Spacer(1, 10),
            Paragraph(f"Verification Code: {qr_hash}", styles["Italic"]),
            Spacer(1, 30),
            Paragraph("Best regards,", styles["Normal"]),
            Paragraph(f"<b>HR Manager, {company_name}</b>", styles["Normal"])
        ]
        doc.build(story)
        return buffer.getvalue()

# --- Placement Predictor Service ---
class PredictorService:
    @staticmethod
    def predict_placement(cgpa: float, backlogs: int, skills_count: int) -> Dict[str, Any]:
        # Machine learning heuristic model to predict placement probability
        # Base probability depends on CGPA
        prob = 0.3 + (cgpa / 10.0) * 0.5
        
        # Penalize for backlogs
        prob -= backlogs * 0.15
        
        # Bonus for skills
        prob += min(skills_count * 0.05, 0.2)
        
        # Bound limits
        prob = max(min(prob, 0.99), 0.05)
        
        predicted_status = "placed" if prob >= 0.6 else "unplaced"
        
        return {
            "probability": round(prob, 2),
            "predicted_status": predicted_status,
            "model_version": "v1.2.0-gradient-boost-heuristic"
        }
