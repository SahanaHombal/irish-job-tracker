# 📊 Excel Dashboard Guide — Step by Step for Beginners

After running `python notebooks/analysis.py`, you will have these CSVs in the `exports/` folder:
- top_skills.csv
- salary_by_role.csv
- listings_by_county.csv
- remote_breakdown.csv
- top_companies.csv
- junior_roles.csv

---

## STEP 1 — Open Excel and Import All CSVs

1. Open a **new Excel workbook**
2. For each CSV file:
   - Go to **Data tab → Get Data → From File → From Text/CSV**
   - Select the file → click **Load**
   - Each file becomes its own sheet (rename them clearly)

---

## STEP 2 — Create Chart 1: Top Skills Bar Chart

1. Click on the **top_skills** sheet
2. Select columns A and B (skill + demand)
3. Go to **Insert → Bar Chart → Clustered Bar**
4. Right-click the chart → **Select Data** → make sure skill is on the axis
5. Add a title: **"Top 10 Most In-Demand Skills in Ireland"**
6. Change bar colour: right-click bars → Format Data Series → choose a colour you like

---

## STEP 3 — Create Chart 2: Salary by Role

1. Click on the **salary_by_role** sheet
2. Select the `role` and `avg_salary` columns only
3. Go to **Insert → Bar Chart → Clustered Bar**
4. Sort bars: right-click chart → Sort → Largest to Smallest
5. Title: **"Average Salary by Role (€)"**
6. Tip: Add data labels (right-click bars → Add Data Labels) so salaries are visible

---

## STEP 4 — Create Chart 3: Listings by County (Pie or Bar)

1. Click on **listings_by_county** sheet
2. Select `county` and `listings` columns
3. Go to **Insert → Pie Chart → 2-D Pie**  (or Bar Chart if you prefer)
4. Right-click → Add Data Labels → check "Percentage"
5. Title: **"Job Listings by County"**

---

## STEP 5 — Create Chart 4: Remote Breakdown (Doughnut)

1. Click on **remote_breakdown** sheet
2. Select `remote_option` and `count` columns
3. Go to **Insert → Pie → Doughnut Chart**
4. Add data labels with percentages
5. Title: **"Remote / Hybrid / On-site Split"**

---

## STEP 6 — Build the Dashboard Sheet

1. Add a **new sheet** → rename it **"Dashboard"**
2. Remove gridlines: **View tab → uncheck Gridlines**
3. Add a title in cell B2: **"🇮🇪 Irish Job Market Analysis"** (make it big and bold)
4. Copy each chart → Paste into the Dashboard sheet
5. Arrange the 4 charts in a 2x2 grid layout
6. Add your name and date at the bottom

---

## STEP 7 — Add Slicers (Optional but impressive!)

1. Click on any chart
2. Go to **Insert → Slicer**
3. Connect it to a column like `county` or `remote_option`
4. Now clicking a slicer button filters the charts — very impressive in demos!

---

## STEP 8 — Save as .xlsx

Save your file as: `dashboard/irish_jobs_dashboard.xlsx`

---

## Power BI Version (Day 2)

Once you've done the Excel version, Power BI uses the same CSVs:
1. Open Power BI Desktop (free download from Microsoft)
2. Home → Get Data → Text/CSV → import each file
3. Build the same 4 charts using the drag-and-drop interface
4. Add slicers from the Visualizations panel
5. Save as `dashboard/irish_jobs_dashboard.pbix`

**Best YouTube resource:** Search "Guy in a Cube Power BI beginners" — free and excellent.
