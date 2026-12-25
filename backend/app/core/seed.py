from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.models import User, UserProfile, Student, Company, Job, SystemSetting
from app.core.config import settings
from app.core.security import get_password_hash
import datetime

async def seed_data(db: AsyncSession):
    # Check if admin exists
    result = await db.execute(select(User).filter(User.email == "admin@placement.com"))
    if result.scalars().first():
        return # already seeded

    if not all([
        settings.DEMO_ADMIN_PASSWORD,
        settings.DEMO_OFFICER_PASSWORD,
        settings.DEMO_HR_PASSWORD,
        settings.DEMO_STUDENT_PASSWORD,
    ]):
        print("Skipping demo seed data: DEMO_*_PASSWORD environment variables are not all configured.")
        return

    # Seed Admin User
    admin = User(email="admin@placement.com", password_hash=get_password_hash(settings.DEMO_ADMIN_PASSWORD), role="admin", is_active=True, is_verified=True)
    db.add(admin)
    await db.flush()
    db.add(UserProfile(user_id=admin.id, first_name="Super", last_name="Admin", phone="1234567890"))

    # Seed Placement Officer
    officer = User(email="officer@placement.com", password_hash=get_password_hash(settings.DEMO_OFFICER_PASSWORD), role="officer", is_active=True, is_verified=True)
    db.add(officer)
    await db.flush()
    db.add(UserProfile(user_id=officer.id, first_name="John", last_name="Doe", phone="2345678901"))

    # Seed Company HR User
    hr_user = User(email="hr@google.com", password_hash=get_password_hash(settings.DEMO_HR_PASSWORD), role="hr", is_active=True, is_verified=True)
    db.add(hr_user)
    await db.flush()
    db.add(UserProfile(user_id=hr_user.id, first_name="Google", last_name="HR", phone="3456789012"))

    # Seed Company profile
    company = Company(user_id=hr_user.id, name="Google LLC", industry="Technology", website="https://google.com", description="Search Engine Giant", is_verified=True)
    db.add(company)
    await db.flush()

    # Seed Student User
    student_user = User(email="student@university.edu", password_hash=get_password_hash(settings.DEMO_STUDENT_PASSWORD), role="student", is_active=True, is_verified=True)
    db.add(student_user)
    await db.flush()
    db.add(UserProfile(user_id=student_user.id, first_name="Alice", last_name="Smith", phone="4567890123"))

    # Seed Student profile
    student = Student(user_id=student_user.id, roll_number="CS-2026-001", department="Computer Science", batch_year=2026, cgpa=8.5, backlogs=0)
    db.add(student)

    # Seed a Job
    job = Job(
        company_id=company.id,
        title="Software Engineer - Frontend",
        description="Looking for an amazing frontend developer skilled in React and Next.js.",
        requirements="B.Tech in CS or equivalent, knowledge of HTML/CSS/React.",
        skills_required="react, javascript, html, css",
        location="Mountain View, CA",
        job_type="full-time",
        salary_package=120000.00,
        min_cgpa=7.5,
        max_backlogs=0,
        deadline=datetime.datetime.utcnow() + datetime.timedelta(days=30)
    )
    db.add(job)

    # Seed System settings
    db.add(SystemSetting(key="allow_student_registration", value="true", type="boolean", description="Allow new students to sign up online"))
    db.add(SystemSetting(key="academic_year", value="2026", type="integer", description="Current active placement academic year"))

    await db.commit()
    print("Database seeding completed successfully.")
