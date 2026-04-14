
import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Customer Segmentation", layout="wide")

st.title("📊 Customer Segmentation Dashboard")

# Load saved files
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Upload file
file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:
    df = pd.read_csv(file, encoding='latin1')

    st.subheader("Raw Data")
    st.dataframe(df.head())

    # Cleaning
    df = df.dropna(subset=['CustomerID'])
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Feature Engineering
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
    latest_date = df['InvoiceDate'].max()

    rfm = df.groupby('CustomerID').agg({
        'InvoiceDate': lambda x: (latest_date - x.max()).days,
        'InvoiceNo': 'count',
        'TotalPrice': 'sum'
    })

    rfm.columns = ['Recency', 'Frequency', 'Monetary']

    # Scaling
    rfm_scaled = scaler.transform(rfm)

    # Prediction
    rfm['Cluster'] = model.predict(rfm_scaled)

    # Segment labeling
    def segment_customer(row):
        if row['Recency'] < 30 and row['Frequency'] > 100:
            return 'VIP Customers'
        elif row['Frequency'] > 50:
            return 'Loyal Customers'
        elif row['Recency'] > 200:
            return 'Lost Customers'
        else:
            return 'Regular Customers'

    rfm['Segment'] = rfm.apply(segment_customer, axis=1)

    # KPI
    st.subheader("Key Metrics")
    col1, col2, col3 = st.columns(3)

    col1.metric("Customers", rfm.shape[0])
    col2.metric("Revenue", f"{rfm['Monetary'].sum():,.0f}")
    col3.metric("Avg Spend", f"{rfm['Monetary'].mean():,.2f}")

    # Visualization
    st.subheader("Customer Segments")
    fig, ax = plt.subplots()
    sns.scatterplot(x='Frequency', y='Monetary', hue='Segment', data=rfm, ax=ax)
    st.pyplot(fig)

    # Distribution
    st.subheader("Segment Distribution")
    fig2, ax2 = plt.subplots()
    rfm['Segment'].value_counts().plot(kind='bar', ax=ax2)
    st.pyplot(fig2)

    # Final data
    st.subheader("Segmented Data")
    st.dataframe(rfm.head())

else:
    st.info("Upload your dataset to begin")