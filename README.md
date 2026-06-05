# 🎓 Students Performance Dashboard
**EDA Project | SAP ID: 70175650 | University of Lahore**
**Course: Exploratory Data Analysis | Instructor: Ali Hassan Sherazi**

---

## 📌 Project Overview
An interactive data visualization dashboard analyzing the **Students Performance in Exams** dataset.
The dashboard presents 10 different chart types with fully linked interactive filters.

---

## 📁 Folder Structure
```
dashboard_project/
├── data/
│   └── StudentsPerformance.csv       ← Place dataset here (exact filename)
├── notebooks/
│   └── analysis.ipynb                ← EDA notebook
├── app.py                            ← Main Streamlit dashboard
├── charts.py                         ← All 10 chart functions
├── filters.py                        ← Filter logic
├── requirements.txt                  ← Python dependencies
└── README.md                         ← This file
```

---

## ⚙️ Installation & Setup

### Step 1 – Install Python dependencies
```bash
pip install -r requirements.txt
```

### Step 2 – Place the dataset
Copy `StudentsPerformance.csv` into the `data/` folder.
**Do NOT rename the file.**

### Step 3 – Run the dashboard
```bash
streamlit run app.py
```

Then open your browser at: `http://localhost:8501`

---

## 📊 Charts Included
| # | Chart Type   | Insight Shown                                  |
|---|-------------|------------------------------------------------|
| 1 | Pie Chart   | Gender distribution of students                |
| 2 | Histogram   | Average score frequency distribution           |
| 3 | Line Chart  | Score trends by parental education level       |
| 4 | Bar Chart   | Score comparison by test preparation course    |
| 5 | Scatter Plot| Relationship between math and reading scores   |
| 6 | Box Plot    | Score spread and outliers per subject          |
| 7 | Heatmap     | Feature correlation matrix                     |
| 8 | Area Chart  | Cumulative score trends across score ranges    |
| 9 | Count Plot  | Student count by race/ethnicity                |
|10 | Violin Plot | Score distribution by gender per subject       |

---

## 🔧 Filters Available
1. **Gender** – Category dropdown
2. **Race/Ethnicity** – Multi-select
3. **Parental Education** – Category dropdown
4. **Lunch Type** – Category dropdown
5. **Test Preparation** – Category dropdown
6. **Math Score Range** – Numerical slider
7. **Average Score Range** – Numerical slider
8. **Search** – Text keyword filter on parental education
9. **Reset** – Clears all filters

All filters are connected to all 10 charts simultaneously.

---

## 🔍 Key Insights
- Students who completed the **test preparation course** scored significantly higher across all subjects.
- **Female students** outperform males in reading and writing; males score slightly higher in math.
- **Parental education level** has a positive correlation with student performance.
- Students with **standard lunch** consistently score higher than those with free/reduced lunch.
- Strong positive correlation (>0.95) between reading and writing scores.

---

## 📦 Dataset
- **Name:** Students Performance in Exams
- **Source:** Kaggle – spscientist
- **Records:** 1000 students
- **Features:** gender, race/ethnicity, parental level of education, lunch, test preparation course, math score, reading score, writing score
