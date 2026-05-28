import pandas as pd
import random
from faker import Faker

fake = Faker('en_IE')
random.seed(42)

companies = [
    "Google Ireland", "Meta Dublin", "Amazon AWS Ireland", "Microsoft Ireland",
    "Accenture Ireland", "Deloitte Ireland", "AIB", "Bank of Ireland",
    "Stripe Ireland", "HubSpot Dublin", "Workday Ireland", "Salesforce Dublin",
    "Oracle Ireland", "IBM Ireland", "Mastercard Dublin", "LinkedIn Dublin",
    "Wayfair Ireland", "Indeed Dublin", "Zendesk Dublin", "Intercom"
]

roles = [
    "Junior Data Analyst", "Data Analyst", "Junior Software Developer",
    "Software Developer", "Business Analyst", "Junior BI Developer",
    "Data Engineer", "Frontend Developer", "Backend Developer", "Full Stack Developer"
]

counties = [
    "Dublin", "Dublin", "Dublin", "Dublin", "Cork", "Cork",
    "Galway", "Limerick", "Waterford", "Kildare", "Meath", "Remote"
]

skills_pool = {
    "Junior Data Analyst":     ["SQL", "Excel", "Power BI", "Python", "Tableau", "Data Cleaning", "Pivot Tables", "Statistics"],
    "Data Analyst":            ["SQL", "Python", "Power BI", "Tableau", "Excel", "ETL", "Data Modelling", "DAX"],
    "Junior Software Developer":["Python", "JavaScript", "Git", "HTML", "CSS", "REST APIs", "SQL", "Agile"],
    "Software Developer":      ["Python", "JavaScript", "Java", "Git", "Docker", "REST APIs", "SQL", "CI/CD"],
    "Business Analyst":        ["Excel", "SQL", "Power BI", "Agile", "JIRA", "Stakeholder Management", "Visio"],
    "Junior BI Developer":     ["Power BI", "SQL", "DAX", "Excel", "Data Modelling", "ETL"],
    "Data Engineer":           ["Python", "SQL", "Spark", "AWS", "ETL", "Airflow", "Docker"],
    "Frontend Developer":      ["JavaScript", "React", "HTML", "CSS", "TypeScript", "Git", "REST APIs"],
    "Backend Developer":       ["Python", "Java", "SQL", "Docker", "REST APIs", "Git", "AWS"],
    "Full Stack Developer":    ["JavaScript", "React", "Node.js", "SQL", "Git", "Docker", "REST APIs"]
}

salary_ranges = {
    "Junior Data Analyst":     (28000, 38000),
    "Data Analyst":            (38000, 55000),
    "Junior Software Developer":(30000, 42000),
    "Software Developer":      (45000, 70000),
    "Business Analyst":        (35000, 55000),
    "Junior BI Developer":     (30000, 42000),
    "Data Engineer":           (50000, 75000),
    "Frontend Developer":      (40000, 62000),
    "Backend Developer":       (45000, 68000),
    "Full Stack Developer":    (48000, 72000)
}

records = []
for i in range(500):
    role = random.choice(roles)
    low, high = salary_ranges[role]
    salary = random.randint(low, high)
    skills = random.sample(skills_pool[role], k=random.randint(3, 6))
    county = random.choice(counties)
    posted_days_ago = random.randint(1, 180)
    posted_date = pd.Timestamp.today() - pd.Timedelta(days=posted_days_ago)

    records.append({
        "job_id": i + 1,
        "company": random.choice(companies),
        "role": role,
        "county": county,
        "salary_eur": salary,
        "experience_years_required": random.randint(0, 3) if "Junior" in role else random.randint(2, 6),
        "skills_required": ", ".join(skills),
        "remote_option": random.choice(["Yes", "No", "Hybrid"]),
        "posted_date": posted_date.strftime("%Y-%m-%d"),
        "applicants": random.randint(5, 300)
    })

df = pd.DataFrame(records)
df.to_csv("/home/claude/irish-job-tracker/data/irish_jobs.csv", index=False)
print(f"Dataset created: {len(df)} rows")
print(df.head())
print("\nColumns:", list(df.columns))
