# 📊 YouTube Trending ETL Pipeline (PySpark + Hadoop)

This project is an end-to-end **Data Engineering ETL pipeline** built using  
**PySpark, Hadoop (Winutils), VS Code, and Parquet-based data modeling**.

It processes raw YouTube Trending data from CSV → cleans + transforms it →  
generates analytics datasets for insights such as **most viewed videos**,  
**top categories**, and **channel performance**.

---

## 🚀 Project Architecture

Raw Data (CSV)
│
▼
[ ingest.py ] → Load raw data using PySpark
│
▼
[ transform.py ] → Clean & transform (remove NULLs, cast types, fix schema)
│
▼
[ load.py ] → Generate insights + save analytics datasets
│
▼
Analytics-ready Parquet Files


---

## 🛠 Technologies Used
- **Python 3.10**
- **PySpark**
- **Hadoop (Winutils)**
- **Parquet File Format**
- **VS Code (Dev Environment)**

---

## 🔥 ETL Pipeline Details

### **1️⃣ Ingestion**
- Reads raw CSV using PySpark  
- Handles multi-line fields  
- Infers schema  
- Converts publication and trending dates  
- Loads into a DataFrame

### **2️⃣ Transformation**
- Removes NULL video IDs  
- Converts column types  
- Cleans malformed rows  
- Prepares data for analytics  
- Saves output as **Parquet** for performance

### **3️⃣ Loading (Analytics)**
Generated insights include:

✔️ **Top 10 most viewed videos**  
✔️ **Total videos per category**  
✔️ **Daily trending video count**  
✔️ **Channel-level popularity metrics**

Saves analytics to **analytics/** folder

