# 🛍️ Myntra Fashion Tech Analytics & Style Recommendation Engine

An end-to-end e-commerce data intelligence pipeline analyzing catalog pricing dynamics, inventory distribution, demographic price spread, and content-based product recommendations using **Python, SQLite, SQL, and Tableau**.

---

## 📌 Executive Summary & Live Assets

* 🔗 **Live Interactive Tableau Dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/shuvangi.bagchi/viz/MyntraFashionTechAnalyticsDashboard/TITLEMYNTRAFASHIONCATALOGPRICINGINTELLIGENCEENGINE?publish=yes)
* 📊 **Dataset Analyzed:** Multi-brand fashion e-commerce catalog consisting of product listing metadata, category tiers, stock availability, and price points.

## 💡 Key Business Insights & Analytical Findings

### 1. Catalog Price Distribution & Luxury Thresholds
* **Statistical IQR Analysis:** Using Interquartile Range (IQR) detection in Python, the price ceiling for mass-market catalog listings was identified at **₹2,774.00**.
* **Luxury Tier Segment:** Exactly **1,167 products (9.34% of the catalog)** sit above this statistical threshold, constituting a high-margin premium segment that warrants isolated marketing and promotion strategies.

### 2. High-Value Active Inventory ("Value Deals")
* **Percentile Segmentation:** ANSI SQL queries utilizing `NTILE(100)` isolated active, in-stock products (`in_stock = 1`) positioned below the 50th price percentile (median). 
* **Merchandising Application:** These listings serve as direct inputs for home-screen "Value Deals" carousels to accelerate inventory turnover without promoting out-of-stock items.

### 3. Demographic Price Spreads & Premium Outliers
* **Gender Tier Variance:** Box plot distributions confirm significant price variance across Men's and Women's categories compared to Unisex and Kids' tiers.
* **Category Benchmark Variance:** Advanced SQL CTEs joining category averages back to individual line items identified premium products priced **$\ge$30% above their gender category mean**, preventing unintended deep sitewide markdowns.

---

## 🛠️ Tech Stack & System Architecture

```text
+-----------------------+     +-----------------------+     +-----------------------+
|  Raw Data Ingestion   | --> |  ETL & Python Cleaning | --> |  SQLite Database DB   |
|   (CSV / Metadata)    |     |   (Pandas / Regex)    |     | (Relational Schema)   |
+-----------------------+     +-----------------------+     +-----------------------+
                                                                        |
                                                                        v
+-----------------------+     +-----------------------+     +-----------------------+
|   Tableau Public BI   | <-- |   Python ML Engine    | <-- | Advanced SQL Engine   |
| (Interactive Visuals) |     | (TF-IDF & Cosine Sim) |     |  (CTEs & Window Func) |
+-----------------------+     +-----------------------+     +-----------------------+

# Sample Output from recommend_apparel_style(product_index=0, top_n=3)
=== BASE PRODUCT ===
Title: Men Black Solid Mock-Neck Jacket | Brand: Roadster | Price: ₹1499

=== TOP 3 RECOMMENDED MATCHING STYLES ===
1. Men Black Biker Jacket | Brand: Roadster | Price: ₹1899
2. Men Charcoal Grey Solid Puffer Jacket | Brand: HRX | Price: ₹1699
3. Men Navy Blue Lightweight Jacket | Brand: Mast & Harbour | Price: ₹1299

Repository Structure

myntra-fashion-analytics/
├── data/
│   └── myntra_cleaned.csv            # Processed CSV dataset
├── images/                           # Visual assets & dashboard screenshots
│   ├── tableau_dashboard.png
│   ├── kpi_scorecards.png
│   ├── top_10_brands.png
│   ├── price_distribution_boxplot.png
│   ├── brand_pricing_heatmap.png
│   └── python_price_distribution.png
├── notebooks/
│   └── fashion_eda_and_rec.ipynb     # Jupyter notebook for Python EDA & ML model
├── scripts/
│   ├── setup_db.py                   # Automated SQLite database builder script
│   └── sql_queries.sql               # Production-ready SQL queries (CTEs, Window Functions)
├── .gitignore                        # Git exclusion rules
├── myntra_fashion.db                 # SQLite database file (generated via setup_db.py)
└── README.md                         # Project documentation
