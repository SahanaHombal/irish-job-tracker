-- ============================================
-- Irish Job Tracker - Database Schema
-- ============================================

CREATE TABLE IF NOT EXISTS companies (
    company_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS jobs (
    job_id                    INTEGER PRIMARY KEY,
    company_id                INTEGER,
    role                      TEXT NOT NULL,
    county                    TEXT NOT NULL,
    salary_eur                INTEGER,
    experience_years_required INTEGER,
    skills_required           TEXT,
    remote_option             TEXT CHECK(remote_option IN ('Yes','No','Hybrid')),
    posted_date               TEXT,
    applicants                INTEGER,
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);

CREATE TABLE IF NOT EXISTS skills (
    skill_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id    INTEGER,
    skill     TEXT NOT NULL,
    FOREIGN KEY (job_id) REFERENCES jobs(job_id)
);

-- ============================================
-- Useful Queries (run these in your analysis)
-- ============================================

-- 1. Top 10 most in-demand skills overall
-- SELECT skill, COUNT(*) as demand
-- FROM skills
-- GROUP BY skill
-- ORDER BY demand DESC
-- LIMIT 10;

-- 2. Average salary by role
-- SELECT role, ROUND(AVG(salary_eur), 0) as avg_salary, COUNT(*) as listings
-- FROM jobs
-- GROUP BY role
-- ORDER BY avg_salary DESC;

-- 3. Job listings by county
-- SELECT county, COUNT(*) as listings
-- FROM jobs
-- GROUP BY county
-- ORDER BY listings DESC;

-- 4. Remote vs On-site breakdown
-- SELECT remote_option, COUNT(*) as count,
--        ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM jobs), 1) as pct
-- FROM jobs
-- GROUP BY remote_option;

-- 5. Top hiring companies
-- SELECT c.name, COUNT(*) as listings
-- FROM jobs j JOIN companies c ON j.company_id = c.company_id
-- GROUP BY c.name
-- ORDER BY listings DESC
-- LIMIT 10;

-- 6. Junior roles salary comparison
-- SELECT role, ROUND(AVG(salary_eur),0) as avg_salary
-- FROM jobs
-- WHERE role LIKE '%Junior%'
-- GROUP BY role
-- ORDER BY avg_salary DESC;
