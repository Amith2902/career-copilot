from app.scrapers.companies import (
    GREENHOUSE_COMPANIES
)

from app.services.ingest_datadog import (
    ingest_company
)


for company in GREENHOUSE_COMPANIES:

    print(f"\nProcessing {company}")

    ingest_company(company)