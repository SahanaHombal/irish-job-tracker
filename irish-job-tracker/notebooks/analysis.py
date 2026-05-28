"""
notebooks/analysis.py
---------------------
Run this as a script: python notebooks/analysis.py
Or paste each section into a Jupyter notebook cell by cell.

This answers the 4 key business questions:
  Q1. Top 10 most in-demand skills in Ireland
  Q2. Average salary by role
  Q3. Job listings by county
  Q4. Remote vs On-site vs Hybrid breakdown
"""

import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH  = os.path.join(BASE_DIR, "db", "jobs.db")
EXP_DIR  = os.path.join(BASE_DIR, "exports")
os.makedirs(EXP_DIR, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# ── Q1: Top 10 In-Demand Skills ─────────────────────────
print("=" * 50)
print("Q1: TOP 10 MOST IN-DEMAND SKILLS IN IRELAND")
print("=" * 50)

q1 = pd.read_sql("""
    SELECT skill, COUNT(*) as demand
    FROM skills
    GROUP BY skill
    ORDER BY demand DESC
    LIMIT 10
""", conn)

print(q1.to_string(index=False))
q1.to_csv(f"{EXP_DIR}/top_skills.csv", index=False)

# ── Q2: Average Salary by Role ──────────────────────────
print("\n" + "=" * 50)
print("Q2: AVERAGE SALARY BY ROLE (€)")
print("=" * 50)

q2 = pd.read_sql("""
    SELECT role,
           ROUND(AVG(salary_eur), 0)  as avg_salary,
           MIN(salary_eur)             as min_salary,
           MAX(salary_eur)             as max_salary,
           COUNT(*)                    as listings
    FROM jobs
    GROUP BY role
    ORDER BY avg_salary DESC
""", conn)

print(q2.to_string(index=False))
q2.to_csv(f"{EXP_DIR}/salary_by_role.csv", index=False)

# ── Q3: Listings by County ──────────────────────────────
print("\n" + "=" * 50)
print("Q3: JOB LISTINGS BY COUNTY")
print("=" * 50)

q3 = pd.read_sql("""
    SELECT county, COUNT(*) as listings,
           ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM jobs), 1) as pct
    FROM jobs
    GROUP BY county
    ORDER BY listings DESC
""", conn)

print(q3.to_string(index=False))
q3.to_csv(f"{EXP_DIR}/listings_by_county.csv", index=False)

# ── Q4: Remote vs Hybrid vs On-site ─────────────────────
print("\n" + "=" * 50)
print("Q4: REMOTE / HYBRID / ON-SITE BREAKDOWN")
print("=" * 50)

q4 = pd.read_sql("""
    SELECT remote_option,
           COUNT(*) as count,
           ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM jobs), 1) as pct
    FROM jobs
    GROUP BY remote_option
    ORDER BY count DESC
""", conn)

print(q4.to_string(index=False))
q4.to_csv(f"{EXP_DIR}/remote_breakdown.csv", index=False)

# ── Bonus: Top Hiring Companies ─────────────────────────
print("\n" + "=" * 50)
print("BONUS: TOP 10 HIRING COMPANIES")
print("=" * 50)

q5 = pd.read_sql("""
    SELECT c.name as company, COUNT(*) as listings,
           ROUND(AVG(j.salary_eur), 0) as avg_salary
    FROM jobs j
    JOIN companies c ON j.company_id = c.company_id
    GROUP BY c.name
    ORDER BY listings DESC
    LIMIT 10
""", conn)

print(q5.to_string(index=False))
q5.to_csv(f"{EXP_DIR}/top_companies.csv", index=False)

# ── Bonus: Junior Roles Focus ───────────────────────────
print("\n" + "=" * 50)
print("BONUS: JUNIOR ROLES — SALARY & DEMAND")
print("=" * 50)

q6 = pd.read_sql("""
    SELECT role,
           ROUND(AVG(salary_eur), 0) as avg_salary,
           COUNT(*) as listings,
           ROUND(AVG(applicants), 0) as avg_applicants
    FROM jobs
    WHERE role LIKE '%Junior%'
    GROUP BY role
    ORDER BY avg_salary DESC
""", conn)

print(q6.to_string(index=False))
q6.to_csv(f"{EXP_DIR}/junior_roles.csv", index=False)

conn.close()
print(f"\n✅ All results exported to /exports/ folder")
print("   → These CSVs are your Power BI / Excel data source!")
