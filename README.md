# RetailInsights | High-Volume Sales Analytics Pipeline

A modular ETL (Extract, Transform, Load) and Exploratory Data Analysis suite designed to process, clean, and analyze distributed retail sales records.

# System Architecture
This project implements a professional data engineering workflow, separating raw data ingestion from analytical visualization.

- **ETL Pipeline:** A centralized Python module (`src/data_pipeline.py`) that handles header collision resolution, vectorized data type optimization, and master dataset generation.
- **Exploratory Analysis:** Structured Jupyter notebooks focusing on temporal sales trends, product correlation, and revenue distribution.
- **Scalability:** Built using Pandas vectorized operations to ensure performance on large-scale datasets.

# Tech Stack & Tools
- **Language:** Python 3.9+
- **Data Engineering:** `Pandas`, `NumPy`, `Glob` (File I/O)
- **Visualization:** `Seaborn`, `Matplotlib`
- **Environment:** `Jupyter Lab` / `Virtualenv`
- **Logic Patterns:** Modular Pipeline Pattern, Functional Transformation.

# Getting Started
1. **Initialize Environment:**
 
    python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt


2. **Execute Data Pipeline:**

python src/data_pipeline.py
3. **Launch Analysis:**

jupyter notebook notebooks/analysis.ipynb

# Engineering Insights Extracted
Peak Hour Optimization: Identified peak ordering windows to inform targeted advertisement scheduling.

Basket Analysis: Mapped product correlations to determine common item pairings for recommendation logic.

City-Level Revenue: Analyzed geospatial sales density to identify high-conversion regional hubs.
