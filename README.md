# 📊 Customer Segmentation Web App

## 🚀 Project Overview

This project is an end-to-end **Customer Segmentation System** built using Machine Learning and deployed as an interactive web application. It segments customers based on purchasing behavior using **RFM (Recency, Frequency, Monetary) analysis** and **K-Means clustering**.

---

## 🎯 Objective

To group customers into meaningful segments for **targeted marketing, customer retention, and business decision-making**.

---

## 🧠 Key Features

* 📂 Upload your own dataset (CSV)
* 🔍 Automatic data cleaning and preprocessing
* 📊 RFM feature engineering
* 🤖 Customer segmentation using K-Means
* 📈 Interactive visualizations (scatter plots, distributions)
* 📌 KPI metrics (Total Customers, Revenue, Avg Spending)
* 🎛️ Filter customers by segment
* 🔐 Simple login authentication system

---

## 🧪 Technologies Used

* **Python**
* **Pandas, NumPy**
* **Scikit-learn**
* **Matplotlib, Seaborn**
* **Streamlit (Web App)**

---

## 📊 Customer Segments

* 💎 **VIP Customers** → High value, frequent buyers
* 🔁 **Loyal Customers** → Regular and repeat buyers
* 🙂 **Regular Customers** → Moderate activity
* ❌ **Lost Customers** → Inactive users

---

## ⚙️ How It Works

1. Data Cleaning (handle missing values, remove invalid data)
2. Feature Engineering (create TotalPrice & RFM features)
3. Data Scaling using StandardScaler
4. Apply K-Means clustering (k=4)
5. Assign meaningful segment labels
6. Visualize and analyze customer behavior

---

## 💻 Project Structure

```
Customer-Segmentation/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── requirements.txt
├── users.csv
└── README.md
```

---

## ▶️ How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 🌍 Live Demo

👉https://customer-segmentation-app-aqpkmccq82t9xz8khqmghk.streamlit.app/
---

## 📈 Business Impact

* Helps identify high-value customers
* Improves marketing strategies
* Enables personalized offers
* Supports customer retention

---

## 🧠 Learning Outcome

This project demonstrates how to combine **data analysis + machine learning + web deployment** to solve real-world business problems.

---

## 🙌 Author

**Vivek Sharma**

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
