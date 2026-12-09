# 👥 HR Analytics: Employee Attrition Analysis & Dashboard

An end-to-end data analysis project that explores **why employees leave a company** and which factors (overtime, department, age, income, job role) are linked to attrition. The project includes data cleaning and exploration in Python, and an interactive dashboard built with Streamlit and Plotly.

🔗 **Live Dashboard:** [Add your Streamlit link here]

---

## 🎯 Problem Statement

> Why are employees leaving the company, and which factors (overtime, salary, department, age, tenure) are linked to attrition?

High attrition is costly for companies because of recruitment, training and lost productivity. Identifying the main drivers helps HR teams take action early.

---

## 📂 Dataset

- **Name:** IBM HR Analytics Employee Attrition & Performance
- **Source:** [Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Size:** 1,470 employees, 35 columns
- **Key columns:** Age, Attrition, Department, JobRole, OverTime, MonthlyIncome, YearsAtCompany, JobSatisfaction, Gender, BusinessTravel

> Note: This is a fictional dataset created by IBM data scientists for learning purposes.

---

## 🛠️ Tools & Technologies

| Purpose | Tool |
|---|---|
| Language | Python 3.12 |
| Data analysis | pandas |
| Visualization | Plotly, Matplotlib, Seaborn |
| Dashboard | Streamlit |
| Notebook | Jupyter (VS Code) |
| Version control | Git & GitHub |

---

## 🔄 Project Workflow

1. **Data loading:** Imported the CSV into a pandas DataFrame
2. **Data exploration:** Checked shape, data types, missing values and duplicates
3. **Data cleaning:** Dropped columns with no analytical value (`EmployeeCount`, `StandardHours`, `Over18`, `EmployeeNumber`) and created a numeric `AttritionFlag` column (Yes = 1, No = 0)
4. **Feature engineering:** Created `AgeGroup` bands (18-25, 26-35, 36-45, 46-55, 56+)
5. **Analysis:** Calculated attrition rates by department, overtime, age group, job role and income
6. **Dashboard:** Built an interactive Streamlit app with filters, KPI cards and charts

---

## 🔍 Key Insights

> Replace or confirm the numbers below with what your own dashboard shows.

- **Overall attrition rate is 16.1%** (237 of 1,470 employees left).
- **Overtime is the strongest driver.** Employees working overtime leave at about **30%**, compared with about **10%** for those who don't, roughly **3x higher**.
- **Sales has the highest attrition** among departments (about 20.6%), followed by Human Resources (about 19%) and Research & Development (about 13.8%).
- **Sales Representatives are the highest-risk job role**, with attrition near 40%.
- **Lower income is linked to leaving.** Employees who left had a noticeably lower average monthly income than those who stayed.
- **Younger employees leave more often.** Attrition is highest in the youngest age group and falls with age.

---

## 💡 Recommendations

1. Review overtime policies and workload distribution, especially in high-attrition roles.
2. Run retention programs and exit interviews for Sales roles.
3. Review compensation for lower-paid and early-career employees.
4. Offer career growth paths and mentoring to younger employees.

---

## 📊 Dashboard Features

- **Filters:** Department, OverTime and Gender
- **KPI cards:** Total employees, attrition rate, average monthly income, average years at company
- **Overview tab:** Stayed vs left (donut chart), attrition by department and overtime
- **Deep Dive tab:** Attrition by age group, income comparison (box plot), attrition by job role
- **Insights tab:** Automatically generated findings that update with the filters
- **Download button:** Export the filtered data as CSV

---

## 📁 Project Structure

```
HR-Attrition-Analysis/
│── Data/
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv
│── Notebook/
│   └── Hr_analysis.ipynb
│── sql/
│   └── queries.sql
│── images/
│   ├── overview.png
│   ├── deep_dive.png
│   └── insights.png
│── app.py
│── requirements.txt
│── README.md
```

---

## ▶️ How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/HR-Attrition-Analysis.git
   cd HR-Attrition-Analysis
   ```

2. **Install the libraries**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the dashboard**
   ```bash
   python -m streamlit run app.py
   ```

4. The dashboard opens at `http://localhost:8503`.

To explore the analysis step by step, open `Notebook/Hr_analysis.ipynb` in VS Code or Jupyter.

---

## 🚀 Future Improvements

- Add SQL-based analysis for the same business questions
- Build a Power BI version of the dashboard
- Train a simple machine learning model to predict attrition risk
- Add more factors such as job satisfaction, work-life balance and years since last promotion

---

## 👤 Author

**Sumit Vishwakarma**
Aspiring Data Analyst | Python | SQL | Data Visualization

- LinkedIn: https://www.linkedin.com/in/sumit-vishwakarma23/
- GitHub: [sumitt2306](https://github.com/settings/profile)
- Email: sumitvishwakarma200614@gmail.com

---

⭐ If you found this project useful, please give it a star!
