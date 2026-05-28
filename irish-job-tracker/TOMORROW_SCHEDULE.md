# 🗓️ Tomorrow's Schedule — Irish Job Tracker Project Day

## ✅ Pre-work done tonight:
- [x] Dataset generated (data/irish_jobs.csv — 500 rows)
- [x] ETL pipeline working (pipeline/etl.py)
- [x] SQL database loaded (db/jobs.db — 500 jobs, 2288 skills)
- [x] Analysis complete (notebooks/analysis.py)
- [x] Flask API built (api/app.py — 6 endpoints)
- [x] README written
- [x] Export CSVs ready for Excel/Power BI

---

## Tomorrow — Step by Step

### 09:00–09:30 | GitHub Setup (30 min)
- [ ] Create a GitHub account if you don't have one
- [ ] Create new repo: "irish-job-tracker" (public)
- [ ] git init, git add ., git commit -m "Initial commit", git push
- Commands:
  ```
  git init
  git add .
  git commit -m "Initial project setup with ETL pipeline and Flask API"
  git remote add origin https://github.com/YOUR_USERNAME/irish-job-tracker.git
  git push -u origin main
  ```

### 09:30–10:30 | Explore & Understand the Data (1 hr)
- [ ] Open db/schema.sql — read the SQL queries
- [ ] Run them one by one in DB Browser for SQLite (free app)
  - Download: https://sqlitebrowser.org/
- [ ] Open exports/*.csv in Excel and just read the data
- [ ] Understand what each table contains

### 10:30–12:00 | Run & Customise Analysis (1.5 hrs)
- [ ] Run: python notebooks/analysis.py
- [ ] Add 1 new SQL query of your own to analysis.py
  - Idea: "Which role has the most applicants on average?"
  - Idea: "What % of Dublin jobs are remote?"
- [ ] Export results

### 12:00–13:00 | Lunch Break 🍽️

### 13:00–15:30 | Excel Dashboard (2.5 hrs)
- [ ] Follow dashboard/DASHBOARD_GUIDE.md step by step
- [ ] Import all 4 CSVs from exports/
- [ ] Build Chart 1: Top Skills Bar Chart
- [ ] Build Chart 2: Salary by Role
- [ ] Build Chart 3: Listings by County
- [ ] Build Chart 4: Remote Breakdown
- [ ] Arrange on Dashboard sheet
- [ ] Save as dashboard/irish_jobs_dashboard.xlsx

### 15:30–17:00 | Test the Flask API (1.5 hrs)
- [ ] Run: python api/app.py
- [ ] Open browser → http://localhost:5000
- [ ] Test each endpoint:
  - http://localhost:5000/top-skills
  - http://localhost:5000/salary-by-role
  - http://localhost:5000/junior-roles
- [ ] Add 1 new endpoint of your own (e.g. /jobs-by-remote?type=Hybrid)

### 17:00–17:30 | Final Push & Polish (30 min)
- [ ] Update README.md with your actual findings
- [ ] git add . && git commit -m "Complete analysis, dashboard, and API"
- [ ] git push
- [ ] Done! 🎉

---

## 🔧 Tools to install before tomorrow morning:
1. Python 3 — https://python.org
2. DB Browser for SQLite — https://sqlitebrowser.org/
3. VS Code — https://code.visualstudio.com/
4. Git — https://git-scm.com/

## 📦 Python packages (run this once):
```
pip install pandas flask faker
```

---

## 💡 Interview Talking Points (memorise these!)

"I built an end-to-end data pipeline in Python that collects, cleans,
and loads Irish job market data into a SQLite database. I then used SQL
to answer key business questions and built a Power BI dashboard to visualise
the insights. I also exposed the data through a REST API built with Flask."

Skills you can now claim:
- Python (Pandas, Flask)
- SQL (SQLite, schema design, aggregations, joins)
- ETL pipelines
- Data cleaning
- REST API development
- Excel dashboards
- Power BI (after Day 2)
- Git / GitHub
