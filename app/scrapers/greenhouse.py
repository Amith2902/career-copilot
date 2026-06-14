import requests

url = "https://boards-api.greenhouse.io/v1/boards/datadog/jobs"

response = requests.get(url)

print(response.status_code)

data = response.json()

print(f"Jobs Found: {len(data['jobs'])}")

for job in data["jobs"][:5]:
    print(job["title"])