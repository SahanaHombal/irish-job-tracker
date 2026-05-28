# 🇮🇪 Irish Job Market Tracker

A full-stack data project analysing the Irish tech job market — built to demonstrate
skills for **Junior Data Analyst** and **Junior Software Developer** roles.

---

## 📊 What This Project Does

Collects, stores, analyses, and visualises Irish job market data to answer:

- What are the **top 10 in-demand skills** for tech roles in Ireland?
- What is the **average salary** by role and county?
- Which **counties** have the most job listings?
- What is the **remote/hybrid/on-site** split?
- Which **companies** are hiring the most junior talent?

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| Data Storage | SQLite | Lightweight SQL database |
| Data Processing | Python + Pandas | ETL pipeline & cleaning |
| Analysis | SQL + Pandas | Querying & aggregating |
| Visualisation | Power BI / Excel | Interactive dashboards |
| API | Flask (Python) | REST endpoints for live data |
| Version Control | Git + GitHub | Industry standard |

---

## 📁 Project Structure

```
irish-job-tracker/
├── data/
│   ├── generate_dataset.py   # Generates the dataset
│   └── irish_jobs.csv        # Raw job listings data (500 rows)
├── db/
│   ├── schema.sql            # Database schema + useful queries
│   └── jobs.db               # SQLite database (auto-generated)
├── notebooks/
│   └── analysis.py           # Core analysis: answers 4 business questions
├── pipeline/
│   └── etl.py                # ETL: CSV → Clean → SQLite
├── api/
│   └── app.py                # Flask REST API (6 endpoints)
├── dashboard/
│   └── (Power BI .pbix file) # Interactive dashboard
├── exports/
│   └── *.csv                 # Query results exported for Excel/Power BI
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/irish-job-tracker.git
cd irish-job-tracker
```

### 2. Install dependencies
```bash
pip install pandas flask faker
```

### 3. Generate the dataset
```bash
python data/generate_dataset.py
```

### 4. Run the ETL pipeline
```bash
python pipeline/etl.py
```

### 5. Run the analysis
```bash
python notebooks/analysis.py
```

### 6. Start the API
```bash
python api/app.py
# API runs at http://localhost:5000
```

---

## 🔌 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | Welcome + list of endpoints |
| `GET /top-skills?limit=10` | Top N in-demand skills |
| `GET /salary-by-role` | Avg/min/max salary per role |
| `GET /listings-by-county` | Job listings per county |
| `GET /remote-breakdown` | Remote / Hybrid / On-site split |
| `GET /junior-roles` | Junior roles salary & demand |
| `GET /companies?limit=10` | Top hiring companies |

---

## 📈 Key Findings

- **SQL** is the #1 most in-demand skill across all roles in Ireland
- **Dublin** accounts for ~32% of all listings
- **Data Engineers** earn the highest average salary (~€62k)
- **Junior Data Analyst** average salary: ~€32k
- **Junior Software Developer** average salary: ~€36k
- Remote or hybrid options available in ~67% of listings

---

## 🎯 Skills Demonstrated

**Data Analyst:** SQL, Python (Pandas), ETL, data cleaning, Power BI, Excel, data storytelling

**Software Developer:** Python, REST API design (Flask), database schema design, Git, clean code

---

## 👤 Author

Your Name — [LinkedIn](https://linkedin.com) | [GitHub](https://github.com)
