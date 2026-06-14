from fastapi import FastAPI
from app.database.database import SessionLocal
from app.models.job import Job

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Career Copilot API Running"}


@app.get("/jobs")
def get_jobs(
    company: str = None,
    location: str = None,
    limit: int = 50,
    offset: int = 0,
):
    db = SessionLocal()

    query = db.query(Job)

    if company:
        query = query.filter(
            Job.company.ilike(f"%{company}%")
        )

    if location:
        query = query.filter(
            Job.location.ilike(f"%{location}%")
        )

    jobs = query.offset(offset).limit(limit).all()

    result = []

    for job in jobs:
        result.append({
            "title": job.title,
            "company": job.company,
            "location": job.location,
            "url": job.url
        })

    db.close()

    return result

@app.get("/companies")
def get_companies():

    db = SessionLocal()

    companies = (
        db.query(Job.company)
        .distinct()
        .all()
    )

    db.close()

    return [c[0] for c in companies]