# 🛒 E-Commerce Product Intelligence Pipeline & Analytics Dashboard

An end-to-end product intelligence pipeline for e-commerce data, surfacing category-level risk and revenue insights via an automated PM briefing tool.

## 📌 Project Overview
* **Data Engineering & Cleaning:** Processed a simulated Meesho-style e-commerce dataset modeled on real seller/category structures, imputing missing unit prices and categories via product-level medians (recovering ~2-4% of records that would otherwise be dropped due to missing values) and standardizing payment method variants.
* **Exploratory Analytics:** Identified that 3 core categories (Home & Kitchen, Electronics, and Beauty) generated 69.4% of total delivered revenue, while Grocery recorded the highest return/cancellation rate at 25.8% (~1.5x higher than Fashion), suggesting quality/fulfillment issues concentrated in perishable-adjacent categories.
* **Interactive Dashboard:** Built a Streamlit web application with real-time filtering across product categories and price bands, designed for scalability to larger datasets and instant visual reporting.
* **Product Insight Engine:** Implemented rule-based logic to flag high-return categories and underperforming price bands, generating an automated 1-page Product Manager briefing on demand.

## 🛠️ Tech Stack
* **Language:** Python
* **Data Processing & Analysis:** Pandas, NumPy
* **Frontend & Web Dashboard:** Streamlit
* **Environment:** VS Code