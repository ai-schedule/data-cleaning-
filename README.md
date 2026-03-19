# 📊 Data Science Project: Customer Churn & Netflix Analysis

## 🚀 Overview

This project presents an end-to-end data analysis of two real-world datasets:

1. 📞 Telecom Customer Churn Dataset  
2. 📺 Netflix Titles Dataset  

The goal is to apply data preprocessing, feature engineering, and exploratory data analysis (EDA) to extract meaningful insights and understand patterns in both business and entertainment domains.

---

## 🎯 Objectives

- Clean and preprocess raw datasets
- Perform feature engineering
- Visualize patterns using graphs
- Extract actionable insights
- Understand real-world data behavior

---

## 📂 Datasets Used

### 📞 Customer Churn Dataset
- Source: Kaggle
- Contains customer demographics, services, billing, and churn status
- Goal: Identify factors influencing customer churn

---

### 📺 Netflix Dataset
- Source: Kaggle
- Contains metadata of movies and TV shows
- Goal: Analyze content trends, genres, and growth

---

## ⚙️ Methodology

### 1. Data Understanding
- Explored data using `.head()`, `.info()`, `.describe()`

### 2. Data Cleaning
- Handled missing values
- Fixed incorrect data types
- Removed duplicates

### 3. Feature Engineering

#### Churn Dataset:
- Created `TenureGroup`
- Created `AvgMonthlySpend`

#### Netflix Dataset:
- Extracted `year_added`
- Created `release_decade`
- Created `is_movie`

---

## 📊 Exploratory Data Analysis (EDA)

### 📞 Churn Analysis:
- Churn distribution
- Contract vs Churn
- Monthly Charges vs Churn
- Tenure vs Churn
- Correlation Heatmap

### 📺 Netflix Analysis:
- Movies vs TV Shows (Pie Chart)
- Content Growth Over Time (Line Plot)
- Top Genres (Bar Plot)
- Top Countries (Bar Plot)

---

## 🔮 Bonus: Trend Prediction

A simple trend analysis was performed to predict Netflix content growth for the next two years using linear approximation.

---

## 💡 Key Insights

### 📞 Churn Dataset:
- Month-to-month contracts have highest churn
- Higher monthly charges increase churn risk
- New customers churn more frequently
- Fiber users show higher churn
- Long-term customers generate more revenue

### 📺 Netflix Dataset:
- Movies dominate the platform
- Rapid content growth after 2016
- Drama and Comedy are most popular
- USA leads content production

---

## 📁 Project Files

- 📓 Jupyter Notebook (Analysis Code)
- 📄 Report File (Detailed Explanation)
- 📊 Presentation PPT (Summary Slides)
- 📁 Cleaned Dataset (Churn CSV)

---

## 🏁 Conclusion

This project demonstrates how data analysis helps in understanding customer behavior and content trends. It highlights the importance of data-driven decision-making in both business and entertainment industries.

---

## 🔮 Future Scope

- Apply machine learning for churn prediction
- Build recommendation systems for Netflix
- Use advanced analytics like time series forecasting

---

## 👩‍💻 Author

**Maanya Verma**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
