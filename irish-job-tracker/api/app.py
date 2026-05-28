"""
api/app.py
----------
A simple REST API built with Flask.
Run: python api/app.py
Then open: http://localhost:5000

Endpoints:
  GET /                        → welcome message
  GET /top-skills              → top N in-demand skills
  GET /salary-by-role          → avg salary per role
  GET /listings-by-county      → job count per county
  GET /remote-breakdown        → remote/hybrid/on-site split
  GET /junior-roles            → junior role salary + demand
  GET /companies               → top hiring companies
"""

import sqlite3
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH  = os.path.join(BASE_DIR, "db", "jobs.db")


def query_db(sql, params=()):
    """Run a SQL query and return rows as a list of dicts."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.execute(sql, params)
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


# ── Routes ──────────────────────────────────────────────

@app.route("/")
def index():
    return jsonify({
        "project": "Irish Job Market Tracker",
        "version": "1.0",
        "endpoints": [
            "/top-skills",
            "/salary-by-role",
            "/listings-by-county",
            "/remote-breakdown",
            "/junior-roles",
            "/companies"
        ]
    })


@app.route("/top-skills")
def top_skills():
    """Top N most in-demand skills. Use ?limit=10 to set N."""
    limit = request.args.get("limit", 10, type=int)
    data = query_db("""
        SELECT skill, COUNT(*) as demand
        FROM skills
        GROUP BY skill
        ORDER BY demand DESC
        LIMIT ?
    """, (limit,))
    return jsonify({"top_skills": data, "limit": limit})


@app.route("/salary-by-role")
def salary_by_role():
    """Average, min, and max salary per role."""
    data = query_db("""
        SELECT role,
               ROUND(AVG(salary_eur), 0)  as avg_salary,
               MIN(salary_eur)             as min_salary,
               MAX(salary_eur)             as max_salary,
               COUNT(*)                    as listings
        FROM jobs
        GROUP BY role
        ORDER BY avg_salary DESC
    """)
    return jsonify({"salary_by_role": data})


@app.route("/listings-by-county")
def listings_by_county():
    """Number of job listings per Irish county."""
    data = query_db("""
        SELECT county, COUNT(*) as listings,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM jobs), 1) as pct
        FROM jobs
        GROUP BY county
        ORDER BY listings DESC
    """)
    return jsonify({"listings_by_county": data})


@app.route("/remote-breakdown")
def remote_breakdown():
    """Split between Remote, Hybrid, and On-site roles."""
    data = query_db("""
        SELECT remote_option,
               COUNT(*) as count,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM jobs), 1) as pct
        FROM jobs
        GROUP BY remote_option
        ORDER BY count DESC
    """)
    return jsonify({"remote_breakdown": data})


@app.route("/junior-roles")
def junior_roles():
    """Salary and demand data for Junior roles specifically."""
    data = query_db("""
        SELECT role,
               ROUND(AVG(salary_eur), 0) as avg_salary,
               MIN(salary_eur)            as min_salary,
               MAX(salary_eur)            as max_salary,
               COUNT(*)                   as listings,
               ROUND(AVG(applicants), 0)  as avg_applicants
        FROM jobs
        WHERE role LIKE '%Junior%'
        GROUP BY role
        ORDER BY avg_salary DESC
    """)
    return jsonify({"junior_roles": data})


@app.route("/companies")
def companies():
    """Top hiring companies with average salary."""
    limit = request.args.get("limit", 10, type=int)
    data = query_db("""
        SELECT c.name as company,
               COUNT(*) as listings,
               ROUND(AVG(j.salary_eur), 0) as avg_salary
        FROM jobs j
        JOIN companies c ON j.company_id = c.company_id
        GROUP BY c.name
        ORDER BY listings DESC
        LIMIT ?
    """, (limit,))
    return jsonify({"top_companies": data, "limit": limit})


# ── Run ──────────────────────────────────────────────────

if __name__ == "__main__":
    print("🚀 Irish Job Tracker API running at http://localhost:5000")
    print("   Try: http://localhost:5000/top-skills")
    app.run(debug=True, port=5000)
