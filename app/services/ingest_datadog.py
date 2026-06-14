from app.database.database import SessionLocal
from app.models.job import Job

from app.scrapers.greenhouse import (
    fetch_company_jobs
)


def ingest_company(company_name):

    db = SessionLocal()

    jobs = fetch_company_jobs(company_name)

    inserted = 0
    skipped = 0

    for job in jobs:

        existing = (
            db.query(Job)
            .filter(
                Job.greenhouse_id == job["id"]
            )
            .first()
        )

        if existing:
            skipped += 1
            continue

        db_job = Job(
            greenhouse_id=job["id"],
            title=job["title"],
            company=company_name,
            location=job["location"]["name"],
            url=job["absolute_url"],
            description=""
        )

        db.add(db_job)

        inserted += 1

    db.commit()

    print(
        f"{company_name}: Inserted={inserted}, Skipped={skipped}"
    )

    db.close()