from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.base import BaseRepository
from app.models.models import User, Student, Job, JobApplication, Resume, Offer, Placement

class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User)

    async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        result = await db.execute(select(User).filter(User.email == email))
        return result.scalars().first()

class StudentRepository(BaseRepository[Student]):
    def __init__(self):
        super().__init__(Student)

    async def get_by_roll_number(self, db: AsyncSession, roll_number: str) -> Optional[Student]:
        result = await db.execute(select(Student).filter(Student.roll_number == roll_number))
        return result.scalars().first()

    async def get_by_user_id(self, db: AsyncSession, user_id: int) -> Optional[Student]:
        result = await db.execute(select(Student).filter(Student.user_id == user_id))
        return result.scalars().first()

class JobRepository(BaseRepository[Job]):
    def __init__(self):
        super().__init__(Job)

    async def get_active_jobs(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Job]:
        result = await db.execute(
            select(Job).filter(Job.status == "open").offset(skip).limit(limit)
        )
        return list(result.scalars().all())

class JobApplicationRepository(BaseRepository[JobApplication]):
    def __init__(self):
        super().__init__(JobApplication)

    async def get_by_student_and_job(self, db: AsyncSession, student_id: int, job_id: int) -> Optional[JobApplication]:
        result = await db.execute(
            select(JobApplication).filter(
                JobApplication.student_id == student_id,
                JobApplication.job_id == job_id
            )
        )
        return result.scalars().first()

    async def get_applications_by_job(self, db: AsyncSession, job_id: int) -> List[JobApplication]:
        result = await db.execute(select(JobApplication).filter(JobApplication.job_id == job_id))
        return list(result.scalars().all())

user_repo = UserRepository()
student_repo = StudentRepository()
job_repo = JobRepository()
application_repo = JobApplicationRepository()
