# rapido-operations-revenue-analytics
End-to-end Rapido ride analytics using Python, ETL, SQLite, Star Schema, DAX, and Power BI.
# Rapido Operations & Revenue Intelligence Platform

An end-to-end ride analytics project built using **Python, ETL, SQLite, Star Schema, DAX, and Power BI** to analyze ride demand, cancellations, fleet performance, surge, and revenue.

## 📌 Project Overview

This project demonstrates an end-to-end data analytics workflow starting from synthetic ride data generation and data transformation to data warehousing and interactive Power BI reporting.

The project uses **10,000+ synthetic ride records** representing ride operations across different services, locations, payment methods, and ride statuses.

## 🛠️ Tech Stack

- **Python** — Data generation, cleaning, transformation, and ETL
- **Pandas** — Data processing
- **NumPy** — Data generation and numerical operations
- **SQLite** — Analytical data warehouse
- **Star Schema** — Data warehouse modeling
- **DAX** — Power BI calculations
- **Power BI** — Interactive dashboard and visualization

## 🔄 Data Pipeline

```text
Synthetic Ride Data
        ↓
generate_data.py
        ↓
Raw Trip Dataset
        ↓
etl_pipeline.py
        ↓
Data Cleaning & Transformation
        ↓
Star Schema
        ↓
SQLite Data Warehouse
        ↓
Power BI / DAX
        ↓
Operations & Revenue Dashboard
🏗️ Data Warehouse Architecture

The project follows a Star Schema consisting of a central fact table and supporting dimension tables.

                 ┌──────────────┐
                 │   dim_date   │
                 └──────┬───────┘
                        │
┌────────────────┐      │      ┌──────────────┐
│ dim_location   │──────┼──────│   dim_time   │
└────────────────┘      │      └──────────────┘
                        │
                 ┌──────▼───────┐
                 │  fact_trips  │
                 └──────────────┘
Fact Table
fact_trips.csv — Ride-level analytical data
Dimension Tables
dim_date.csv — Date-related attributes
dim_time.csv — Time-related attributes
dim_location.csv — Location-related attributes
📊 Analysis Areas

The Power BI dashboard focuses on:

Ride demand analysis
Revenue performance
Cancellation analysis
Fleet performance
Surge analysis
Location-wise operations
Payment and ride-status analysis
Time-based ride patterns
📁 Project Structure
rapido-operations-revenue-analytics/
│
├── README.md
├── generate_data.py
├── etl_pipeline.py
│
├── raw_rapido_trips.csv
├── fact_trips.csv
├── dim_date.csv
├── dim_time.csv
├── dim_location.csv
│
├── rapido_dw.db
└── project.pbix
🚀 How to Run
1. Clone the Repository
git clone https://github.com/Codexsur/rapido-operations-revenue-analytics.git
cd rapido-operations-revenue-analytics
2. Install Dependencies
pip install pandas numpy
3. Generate the Synthetic Dataset
python generate_data.py
4. Run the ETL Pipeline
python etl_pipeline.py

The ETL pipeline transforms the raw ride data into dimension and fact tables and loads the analytical data into SQLite.

5. Open the Power BI Dashboard

Open the following file in Microsoft Power BI Desktop:

project.pbix
📈 Key Project Outcomes
Generated 10,000+ synthetic ride records for analytical use.
Built an end-to-end Python ETL pipeline.
Implemented a Star Schema for analytical reporting.
Created a SQLite data warehouse for structured analytics.
Developed DAX-based Power BI analysis.
Built an interactive dashboard focused on operations, demand, cancellations, fleet, surge, and revenue.
🎯 Skills Demonstrated

Python | Pandas | NumPy | ETL | Data Cleaning | Data Transformation | SQLite | Star Schema | Data Warehousing | DAX | Power BI | Business Analytics

👨‍💻 Author

Suraj Dalai

GitHub: @Codexsur

Project Repository: Rapido Operations & Revenue Analytics


After pasting and saving `README.md`, run these **3 commands**:

```powershell
git add README.md
git commit -m "Improve project documentation"
git push

Then refresh GitHub and your README will be displayed properly.
