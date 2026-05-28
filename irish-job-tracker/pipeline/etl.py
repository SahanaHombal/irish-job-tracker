"""
pipeline/etl.py
---------------
ETL Pipeline: Load irish_jobs.csv → Clean → Store in SQLite
Run: python pipeline/etl.py
"""

import sqlite3
import pandas as pd
import os

# ── Paths ──────────────────────────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH  = os.path.join(BASE_DIR, "data", "irish_jobs.csv")
DB_PATH   = os.path.join(BASE_DIR, "db", "jobs.db")
SQL_PATH  = os.path.join(BASE_DIR, "db", "schema.sql")

# ── Step 1: Extract ─────────────────────────────────────
print("📥 Extracting data from CSV...")
df = pd.read_csv(CSV_PATH)
print(f"   Loaded {len(df)} rows, {len(df.columns)} columns")

# ── Step 2: Transform / Clean ───────────────────────────
print("\n🔧 Transforming data...")

# Fix column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Drop duplicates
before = len(df)
df = df.drop_duplicates(subset="job_id")
print(f"   Removed {before - len(df)} duplicate rows")

# Handle missing values
df["salary_eur"] = df["salary_eur"].fillna(df["salary_eur"].median())
df["remote_option"] = df["remote_option"].fillna("Unknown")
df["county"] = df["county"].str.strip()
df["role"] = df["role"].str.strip()

# Validate salary range (Ireland realistic: 20k–120k)
df = df[(df["salary_eur"] >= 20000) & (df["salary_eur"] <= 120000)]
print(f"   Rows after salary validation: {len(df)}")

# Parse dates
df["posted_date"] = pd.to_datetime(df["posted_date"], errors="coerce")
df = df.dropna(subset=["posted_date"])
df["posted_date"] = df["posted_date"].dt.strftime("%Y-%m-%d")

print(f"   Clean dataset: {len(df)} rows ready to load")

# ── Step 3: Load into SQLite ────────────────────────────
print("\n📦 Loading into SQLite database...")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create tables from schema (strip comment blocks first)
with open(SQL_PATH) as f:
    raw = f.read()
# Remove comment lines so we don't split on semicolons inside comments
import re
schema_clean = re.sub(r'--[^\n]*', '', raw)
for statement in schema_clean.split(";"):
    s = statement.strip()
    if s.upper().startswith("CREATE"):
        cursor.execute(s)

# Load companies
companies = df["company"].unique()
for company in companies:
    cursor.execute(
        "INSERT OR IGNORE INTO companies (name) VALUES (?)", (company,)
    )

# Build company lookup
cursor.execute("SELECT company_id, name FROM companies")
company_map = {name: cid for cid, name in cursor.fetchall()}

# Load jobs
for _, row in df.iterrows():
    cursor.execute("""
        INSERT OR REPLACE INTO jobs
        (job_id, company_id, role, county, salary_eur,
         experience_years_required, skills_required,
         remote_option, posted_date, applicants)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        int(row["job_id"]),
        company_map[row["company"]],
        row["role"], row["county"],
        int(row["salary_eur"]),
        int(row["experience_years_required"]),
        row["skills_required"], row["remote_option"],
        row["posted_date"], int(row["applicants"])
    ))

# Load normalised skills (one row per skill per job)
cursor.execute("DELETE FROM skills")
for _, row in df.iterrows():
    if pd.notna(row["skills_required"]):
        for skill in str(row["skills_required"]).split(","):
            skill = skill.strip()
            if skill:
                cursor.execute(
                    "INSERT INTO skills (job_id, skill) VALUES (?, ?)",
                    (int(row["job_id"]), skill)
                )

conn.commit()

# ── Verify ───────────────────────────────────────────────
print("\n✅ Verification:")
for table in ["companies", "jobs", "skills"]:
    count = cursor.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"   {table}: {count} rows")

conn.close()
print("\n🎉 ETL complete! Database saved to db/jobs.db")
