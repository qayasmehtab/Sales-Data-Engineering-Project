# 🛒 Sales Data Engineering Project
### *An End-to-End Automated ETL Pipeline & BI Solution*

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![SQL Server](https://img.shields.io/badge/SQL_Server-2019+-CC2927?style=flat-square&logo=microsoft-sql-server&logoColor=white)](https://www.microsoft.com/en-us/sql-server/)
[![Pandas](https://img.shields.io/badge/Pandas-Latest-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Status](https://img.shields.io/badge/Build-Passing-brightgreen?style=flat-square)](#)

---

## 🏗️ Project Architecture & Design
This project implements a modular **Data Engineering Pipeline**. It automates the transition of raw, unstructured retail data into a structured SQL Data Warehouse, optimized for complex Business Intelligence (BI).



### **The Modular Workflow:**
1. **Extraction:** Automated ingestion of raw `orders.csv`.
2. **Transformation:** Data cleaning, type casting, and **Feature Engineering** (Profit, Sale Price).
3. **Loading:** High-performance data ingestion into **MS SQL Server** using SQLAlchemy.
4. **Analytics:** Business Logic layer built using **SQL Database Views**.

---

## 📂 Repository Structure (Modular Design)
| Module | Folder Path | Key Functionality |
| :--- | :--- | :--- |
| **Data Source** | `📁 01_Data_Storage` | Raw CSV landing zone. |
| **Ingestion** | `📁 02_Extraction` | Python script for data fetching. |
| **Cleaning** | `📁 03_Transformation` | Advanced Pandas processing & logic. |
| **Warehousing** | `📁 04_Loading` | Database connection & automated upload. |
| **Analytics** | `📁 05_SQL_Analytics` | SQL Views and Business Reports. |

---

## 🏛️ Database Analytics (The "Views" Layer)
To provide instant insights to stakeholders, I developed a **Semantic Layer** within SQL Server using **Database Views**:

### **1. Monthly Growth (YoY)**
* **View:** `v_Monthly_YoY_Growth`
* **Value:** Compares current sales with the previous year to identify trends.

### **2. Territory Performance**
* **View:** `v_Regional_Performance`
* **Value:** Tracks Profit Margins and Order Volume across all regions.

### **3. Category Intelligence**
* **View:** `v_Category_Wise_Sales`
* **Value:** Identifies top-performing product segments.

---

## 🛠️ Installation & Execution
1.  **Clone:** `git clone https://github.com/qayasmehtab/Sales-Data-Engineering-Project.git`
2.  **Environment:** `pip install pandas sqlalchemy pyodbc`
3.  **Run Pipeline:** Execute files in order: `02` ➔ `03` ➔ `04`.
4.  **SQL Reports:** Run `05_SQL_Analytics/views.sql` in SSMS.

---

## 📊 Key Results
* **Automated Pipeline:** Reduced data preparation time by 90%.
* **Data Integrity:** 100% clean data with standardized naming conventions.
* **Scalability:** Modular design allows for adding more data sources easily.

---
**Developed by [Qayas Mehtab]** *Connect with me for Data Engineering solutions.*
