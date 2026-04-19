
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="E-Commerce Dashboard",
    layout="wide",
    page_icon="🛍️"
)

# ---------------- TITLE ----------------
st.title("🛍️ E-Commerce Analytics Dashboard")
st.markdown("Interactive insights into customer purchasing behavior")
st.markdown("---")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data.csv")

# Clean column names
df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace(r'[()]', '', regex=True)

# Feature Engineering
df['spending_level'] = np.where(
    df['purchase_amount_usd'] > df['purchase_amount_usd'].median(),
    'High', 'Low'
)

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("Filters")

gender = st.sidebar.multiselect(
    "Gender",
    df['gender'].unique(),
    default=df['gender'].unique()
)

category = st.sidebar.multiselect(
    "Category",
    df['category'].unique(),
    default=df['category'].unique()
)

filtered_df = df[
    (df['gender'].isin(gender)) &
    (df['category'].isin(category))
]

# ---------------- TABS ----------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "👥 Customer Insights",
    "💰 Sales Analysis",
    "🧠 Segmentation"
])

# ---------------- TAB 1 ----------------
with tab1:
    st.header("Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Avg Purchase", round(filtered_df['purchase_amount_usd'].mean(), 2))
    col2.metric("Customers", filtered_df.shape[0])
    col3.metric("Avg Purchases", round(filtered_df['previous_purchases'].mean(), 2))
    col4.metric("Avg Rating", round(filtered_df['review_rating'].mean(), 2))

    st.divider()

# ---------------- TAB 2 ----------------
with tab2:
    st.header("Customer Insights")

    st.subheader("Gender Distribution")
    gender_counts = filtered_df['gender'].value_counts().reset_index()
    gender_counts.columns = ['gender', 'count']

    fig = px.pie(
        gender_counts,
        names='gender',
        values='count',
        title="Gender Distribution"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Age vs Spending")

    fig = px.scatter(
        filtered_df,
        x='age',
        y='purchase_amount_usd',
        color='gender',
        title="Age vs Spending"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info("💡 Spending is consistent across age groups with no strong correlation.")

# ---------------- TAB 3 ----------------
with tab3:
    st.header("Sales Analysis")

    st.subheader("Category vs Spending")
    cat_data = filtered_df.groupby('category')['purchase_amount_usd'].mean().reset_index()

    fig = px.bar(cat_data, x='category', y='purchase_amount_usd', color='category')
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Frequency vs Spending")
    freq_data = filtered_df.groupby('frequency_of_purchases')['purchase_amount_usd'].mean().reset_index()

    fig = px.bar(freq_data, x='frequency_of_purchases', y='purchase_amount_usd',
                 color='frequency_of_purchases')
    st.plotly_chart(fig, use_container_width=True)

    st.info("💡 Discounts do not significantly impact spending behavior.")

# ---------------- TAB 4 ----------------
with tab4:
    st.header("Customer Segmentation")

    st.subheader("Spending Level Distribution")
    spend_data = filtered_df['spending_level'].value_counts().reset_index()
    spend_data.columns = ['spending_level', 'count']

    fig = px.pie(spend_data, names='spending_level', values='count')
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Subscription vs Spending Level")
    st.write(pd.crosstab(
        filtered_df['subscription_status'],
        filtered_df['spending_level'],
        normalize='index'
    ))

    st.info("💡 Customer retention matters more than discounts for higher spending.")