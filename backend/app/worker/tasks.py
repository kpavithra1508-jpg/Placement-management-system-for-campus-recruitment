from app.core.celery_app import celery_app
from app.services.services import AIService, OfferService
import time

@celery_app.task(name="tasks.analyze_resume")
def analyze_resume_task(resume_text: str, job_skills: list):
    # Simulate high complexity task
    time.sleep(2)
    parsed = AIService.parse_resume_text(resume_text)
    scores = AIService.calculate_ats_score(parsed.get("skills", []), job_skills)
    return scores

@celery_app.task(name="tasks.send_placement_email")
def send_placement_email_task(email: str, subject: str, message: str):
    # Simulate email server delay
    time.sleep(1)
    return {"status": "sent", "to": email, "subject": subject}

@celery_app.task(name="tasks.generate_offer_letter")
def generate_offer_letter_task(student_name: str, job_title: str, company_name: str, salary: float, qr_hash: str):
    time.sleep(1.5)
    pdf_bytes = OfferService.generate_offer_pdf(student_name, job_title, company_name, salary, qr_hash)
    # Normally we save this file to S3 or a local persistent volume
    return {"status": "generated", "size": len(pdf_bytes)}
