"""
makes a messy job-postings dataset to practice cleaning on.
the hard parts on purpose: salary written a dozen different ways
($50k-70k, "60000", "negotiable", ""), a skills column that's one
messy comma string, inconsistent job-type categories, duplicate
postings (same job listed twice), and messy whitespace/casing.
"""
import csv
import random
from pathlib import Path

random.seed(21)

OUT = Path(__file__).parent / "jobs_messy.csv"

titles = ["Data Analyst", "data analyst ", "Junior ML Engineer", "ML engineer",
          "Backend Developer", "backend developer", "Frontend Developer",
          "QA Engineer", " qa engineer", "DevOps Engineer"]
companies = ["TechCorp", "techcorp ", "DataLab", "DATALAB", "Cloudify",
             " cloudify", "Webify", "Webify Inc", "Nimbus", "nimbus"]
cities = ["Tashkent", "tashkent", "Remote", "remote ", "Samarkand", "SAMARKAND"]
jobtypes = ["Full-time", "full time", "FULL-TIME", "Part-time", "part time",
            "Contract", "contract ", "Internship", "intern"]

skill_pool = ["Python", "SQL", "pandas", "Docker", "AWS", "React", "Java",
              "git", "Linux", "scikit-learn", "Excel", "Kubernetes"]


def messy_salary():
    base = random.choice([40, 50, 60, 70, 80, 90, 100])
    return random.choice([
        f"${base}k-{base + 20}k",
        f"{base * 1000}-{(base + 20) * 1000}",
        f"${base},000",
        f"{base}000",
        f"{base}k",
        "negotiable",
        "",
        "  ",
    ])


rows = []
for i in range(1, 251):
    title = random.choice(titles)
    company = random.choice(companies)
    city = random.choice(cities)
    jobtype = random.choice(jobtypes)
    salary = messy_salary()

    # skills: a messy comma string with random spacing and casing
    skills = random.sample(skill_pool, random.randint(2, 5))
    sep = random.choice([", ", ",", " , ", ";"])
    skills_str = sep.join(skills)

    exp = random.choice(["1+ years", "2 years", "3+ yrs", "entry level",
                         "no experience", "5 years", ""])

    rows.append([i, title, company, city, jobtype, salary, skills_str, exp])

# duplicate some postings (same job listed twice with a new id)
for _ in range(20):
    src = random.choice(rows[:60])
    rows.append([len(rows) + 1] + src[1:])

random.shuffle(rows)

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["job_id", "title", "company", "city", "job_type",
                "salary", "skills", "experience"])
    w.writerows(rows)

print(f"wrote {len(rows)} rows -> {OUT}")
