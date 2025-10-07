# src/dashboard_app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sqlite3
import numpy as np
import os

def load_data():
    """Load data from SQL database"""
    try:
        if not os.path.exists('amazon_analytics.db'):
            st.error("Database not found. Please run main.py first.")
            return pd.DataFrame(), pd.DataFrame()
            
        with sqlite3.connect('amazon_analytics.db') as conn:
            transactions = pd.read_sql("SELECT * FROM transactions", conn)
            
            # Try to get monthly revenue
            try:
                monthly_revenue = pd.read_sql("""
                    SELECT strftime('%Y-%m', order_date) as month, 
                           SUM(original_price_inr) as revenue,
                           COUNT(*) as transactions
                    FROM transactions 
                    GROUP BY strftime('%Y-%m', order_date)
                    ORDER BY month
                """, conn)
            except:
                monthly_revenue = pd.DataFrame()
                
        return transactions, monthly_revenue
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame(), pd.DataFrame()

def main():
    st.set_page_config(
        page_title="Amazon India Analytics",
        page_icon="📊",
        layout="wide"
    )
    
    st.title("🏪 Amazon India E-Commerce Analytics")
    st.markdown("Business Intelligence Dashboard")
    
    # Load data
    transactions, monthly_revenue = load_data()
    
    if transactions.empty:
        st.warning("No data available. Please run main.py first to generate data.")
        return
    
    # Sidebar
    st.sidebar.header("Filters")
    
    # Category filter
    categories = ['All'] + sorted(transactions['category'].unique().tolist())
    selected_category = st.sidebar.selectbox('Category', categories)
    
    # City filter  
    cities = ['All'] + sorted(transactions['customer_city'].unique().tolist())
    selected_city = st.sidebar.selectbox('City', cities)
    
    # Apply filters
    filtered_data = transactions.copy()
    if selected_category != 'All':
        filtered_data = filtered_data[filtered_data['category'] == selected_category]
    if selected_city != 'All':
        filtered_data = filtered_data[filtered_data['customer_city'] == selected_city]
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["📈 Overview", "📊 Analysis", "👥 Customers"])
    
    with tab1:
        st.header("Business Overview")
        
        # KPI metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_revenue = filtered_data['original_price_inr'].sum()
            st.metric("Total Revenue", f"₹{total_revenue:,.0f}")
            
        with col2:
            total_orders = len(filtered_data)
            st.metric("Total Orders", f"{total_orders:,}")
            
        with col3:
            avg_order = filtered_data['original_price_inr'].mean()
            st.metric("Avg Order Value", f"₹{avg_order:,.0f}")
            
        with col4:
            unique_customers = filtered_data['customer_id'].nunique()
            st.metric("Unique Customers", f"{unique_customers:,}")
        
        # Revenue trend
        if not monthly_revenue.empty:
            st.subheader("Revenue Trend")
            fig = px.line(monthly_revenue, x='month', y='revenue')
            st.plotly_chart(fig, use_container_width=True)
        
        # Category performance
        st.subheader("Category Performance")
        col1, col2 = st.columns(2)
        
        with col1:
            category_revenue = filtered_data.groupby('category')['original_price_inr'].sum().sort_values()
            fig = px.bar(category_revenue, orientation='h', title="Revenue by Category")
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            category_orders = filtered_data.groupby('category').size().sort_values()
            fig = px.pie(values=category_orders.values, names=category_orders.index, 
                        title="Orders by Category")
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.header("Detailed Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Payment methods
            st.subheader("Payment Methods")
            payment_counts = filtered_data['payment_method'].value_counts()
            fig = px.pie(values=payment_counts.values, names=payment_counts.index)
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            # Delivery performance
            st.subheader("Delivery Performance")
            fig = px.histogram(filtered_data, x='delivery_days', 
                             title="Delivery Days Distribution")
            st.plotly_chart(fig, use_container_width=True)
        
        # Ratings analysis
        st.subheader("Customer Ratings")
        fig = px.histogram(filtered_data, x='customer_rating', 
                         nbins=20, title="Rating Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.header("Customer Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Age distribution
            st.subheader("Customer Age Distribution")
            fig = px.histogram(filtered_data, x='customer_age', 
                             nbins=20, title="Age Distribution")
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            # Prime vs Non-Prime
            st.subheader("Prime Member Analysis")
            prime_stats = filtered_data.groupby('is_prime_member').agg({
                'original_price_inr': ['mean', 'count']
            }).round(2)
            st.dataframe(prime_stats)
        
        # City analysis
        st.subheader("Geographic Distribution")
        city_stats = filtered_data.groupby('customer_city').agg({
            'original_price_inr': 'sum',
            'customer_id': 'nunique'
        }).sort_values('original_price_inr', ascending=False).head(10)
        
        fig = px.bar(city_stats, x=city_stats.index, y='original_price_inr',
                    title="Top 10 Cities by Revenue")
        st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()