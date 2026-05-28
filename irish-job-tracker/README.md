# 🇮🇪 Irish Job Market Tracker

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Flask](https://img.shields.io/badge/API-Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Excel](https://img.shields.io/badge/Dashboard-Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-00d4aa?style=flat-square)

> An end-to-end data pipeline and REST API analysing **500 Irish tech job listings** — built to demonstrate skills for Junior Data Analyst and Junior Software Developer roles in Ireland.

---

## 📊 Live Dashboard

Open `dashboard/index.html` in your browser to see the interactive web dashboard.

---

## 🎯 Business Questions Answered

| # | Question | Answer |
|---|----------|--------|
| 1 | What are the top 10 most in-demand skills? | SQL (289), Python (170), REST APIs (157) |
| 2 | What is the average salary by role? | Data Engineer €62k → Junior Data Analyst €32k |
| 3 | Which counties have the most listings? | Dublin 32%, Cork 16%, Kildare 10% |
| 4 | What is the remote/hybrid/on-site split? | 34% Remote, 33% Hybrid, 33% On-site |
| 5 | Which companies sponsor visas for junior roles? | Google, Amazon, Microsoft, Meta, HubSpot + more |

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Data Generation** | Python + Faker | Realistic Irish job dataset |
| **Database** | SQLite | Structured storage with 3 normalised tables |
| **ETL Pipeline** | Python + Pandas | Extract → Clean → Load |
| **Analysis** | SQL + Pandas | Answering business questions |
| **Dashboard** | Excel + HTML/Chart.js | Visual reporting |
| **API** | Flask (Python) | 6 REST endpoints serving live data |
| **Version Control** | Git + GitHub | Full project history |

---

## 📁 Project Structure

```
irish-job-tracker/
├── 📂 data/
│   ├── generate_dataset.py     # Generates 500 realistic Irish job listings
│   └── irish_jobs.csv          # Raw dataset
├── 📂 db/
│   ├── schema.sql              # Database schema + commented SQL queries
│   └── jobs.db                 # SQLite database (auto-generated)
├── 📂 pipeline/
│   └── etl.py                  # ETL: CSV → Clean → SQLite (3 tables, 2288 skill rows)
├── 📂 notebooks/
│   └── analysis.py             # Core analysis answering 6 business questions
├── 📂 api/
│   └── app.py                  # Flask REST API with 6 endpoints
├── 📂 dashboard/
│   ├── index.html              # Interactive web dashboard
│   ├── irish_jobs_dashboard.xlsx
│   └── DASHBOARD_GUIDE.md
├── 📂 exports/
│   └── *.csv                   # Query results for Excel/Power BI
└── README.md
```

---

## 🚀 How to Run

```bash
pip install pandas flask faker
python data/generate_dataset.py
python pipeline/etl.py
python notebooks/analysis.py
python api/app.py   # → http://localhost:5000
```

Open `dashboard/index.html` in any browser for the visual dashboard.

---

## 🔌 API Endpoints

```
GET /                        → Project info + endpoint list
GET /top-skills?limit=10     → Top N in-demand skills
GET /salary-by-role          → Avg/min/max salary per role
GET /listings-by-county      → Job count per county
GET /remote-breakdown        → Remote / Hybrid / On-site split
GET /junior-roles            → Junior roles salary & demand
GET /companies?limit=10      → Top hiring companies
```

---

## 📈 Key Findings

- **SQL** is Ireland's most in-demand tech skill — 289 of 500 listings require it
- **67%** of Irish tech roles offer remote or hybrid work
- **Dublin** holds 32% of listings — Cork (16%) is a strong alternative
- Junior roles attract **~150 applicants** on average — portfolio quality matters
- **Data Engineers** earn nearly **2x** more than Junior Data Analysts (€62k vs €32k)

---

## 💼 Skills Demonstrated

**Data Analyst:** SQL (JOINs, aggregations), Python (Pandas, ETL), data cleaning, Excel dashboards, insight generation

**Software Developer:** Python, REST API design (Flask), database schema design, Git/GitHub, clean modular code

---

## 👤 About

**Sahana Hombal** — Aspiring Data Analyst & Software Developer based in Ireland.

[![GitHub](https://img.shields.io/badge/GitHub-SahanaHombal-181717?style=flat-square&logo=github)](https://github.com/SahanaHombal)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com)
