import requests


def fetch_company_jobs(company_name):

    url = (
        f"https://boards-api.greenhouse.io/v1/boards/{company_name}/jobs"
    )

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed: {company_name}")
        return []

    jobs = response.json()["jobs"]

    print(
        f"{company_name}: {len(jobs)} jobs"
    )

    return jobs