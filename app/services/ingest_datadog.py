import requests

from app.database.database import SessionLocal
from app.models.job import Job


def fetch_jobs():

    url = (
        "https://boards-api.greenhouse.io/v1/boards/datadog/jobs"
    )

    response = requests.get(url)

    return response.json()["jobs"]


def ingest():

    db = SessionLocal()

    jobs = fetch_jobs()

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
            company="Datadog",
            location=job["location"]["name"],
            url=job["absolute_url"],
            description=""
        )

        db.add(db_job)

        inserted += 1

    db.commit()

    print(f"Inserted: {inserted}")
    print(f"Skipped: {skipped}")

    db.close()


if __name__ == "__main__":
    ingest()