# src/eda_solutions.py
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

class EDASolutions:
    def __init__(self, df):
        self.df = df.copy()
        self.setup_plotting()
        
    def setup_plotting(self):
        """Setup plotting parameters"""
        plt.style.use('default')
        sns.set_palette("husl")
        
    def create_all_visualizations(self):
        """Create comprehensive EDA visualizations"""
        print("📊 Creating EDA visualizations...")
        
        # Create outputs directory
        os.makedirs('outputs', exist_ok=True)
        
        self.revenue_trend_analysis()
        self.category_analysis() 
        self.customer_analysis()
        self.payment_analysis()
        
        print("✅ EDA visualizations completed!")
    
    def revenue_trend_analysis(self):
        """Revenue trend analysis"""
        try:
            # Monthly revenue
            monthly_revenue = self.df.groupby(self.df['order_date'].dt.to_period('M'))['original_price_inr'].sum()
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
            
            # Revenue trend
            ax1.plot(monthly_revenue.index.astype(str), monthly_revenue.values)
            ax1.set_title('Monthly Revenue Trend')
            ax1.set_xlabel('Month')
            ax1.set_ylabel('Revenue (₹)')
            ax1.tick_params(axis='x', rotation=45)
            
            # Yearly revenue
            yearly_revenue = self.df.groupby(self.df['order_date'].dt.year)['original_price_inr'].sum()
            ax2.bar(yearly_revenue.index, yearly_revenue.values)
            ax2.set_title('Yearly Revenue')
            ax2.set_xlabel('Year')
            ax2.set_ylabel('Revenue (₹)')
            
            plt.tight_layout()
            plt.savefig('outputs/revenue_trends.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            print(f"Error in revenue analysis: {e}")
    
    def category_analysis(self):
        """Category performance analysis"""
        try:
            category_stats = self.df.groupby('category').agg({
                'original_price_inr': ['sum', 'mean', 'count'],
                'customer_rating': 'mean'
            }).round(2)
            
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
            
            # Revenue by category
            revenue_by_cat = self.df.groupby('category')['original_price_inr'].sum().sort_values()
            ax1.barh(revenue_by_cat.index, revenue_by_cat.values)
            ax1.set_title('Total Revenue by Category')
            ax1.set_xlabel('Revenue (₹)')
            
            # Orders by category
            orders_by_cat = self.df['category'].value_counts()
            ax2.pie(orders_by_cat.values, labels=orders_by_cat.index, autopct='%1.1f%%')
            ax2.set_title('Orders by Category')
            
            # Average price by category
            price_by_cat = self.df.groupby('category')['original_price_inr'].mean().sort_values()
            ax3.barh(price_by_cat.index, price_by_cat.values)
            ax3.set_title('Average Price by Category')
            ax3.set_xlabel('Price (₹)')
            
            # Ratings by category
            rating_by_cat = self.df.groupby('category')['customer_rating'].mean().sort_values()
            ax4.barh(rating_by_cat.index, rating_by_cat.values)
            ax4.set_title('Average Rating by Category')
            ax4.set_xlabel('Rating')
            
            plt.tight_layout()
            plt.savefig('outputs/category_analysis.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            print(f"Error in category analysis: {e}")
    
    def customer_analysis(self):
        """Customer behavior analysis"""
        try:
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
            
            # Age distribution
            ax1.hist(self.df['customer_age'], bins=20, edgecolor='black')
            ax1.set_title('Customer Age Distribution')
            ax1.set_xlabel('Age')
            ax1.set_ylabel('Count')
            
            # Prime membership
            prime_counts = self.df['is_prime_member'].value_counts()
            ax2.pie(prime_counts.values, labels=['Prime', 'Non-Prime'], autopct='%1.1f%%')
            ax2.set_title('Prime Membership')
            
            # Rating distribution
            ax3.hist(self.df['customer_rating'], bins=20, edgecolor='black')
            ax3.set_title('Rating Distribution')
            ax3.set_xlabel('Rating')
            ax3.set_ylabel('Count')
            
            # Delivery days
            ax4.hist(self.df['delivery_days'], bins=20, edgecolor='black')
            ax4.set_title('Delivery Days Distribution')
            ax4.set_xlabel('Days')
            ax4.set_ylabel('Count')
            
            plt.tight_layout()
            plt.savefig('outputs/customer_analysis.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            print(f"Error in customer analysis: {e}")
    
    def payment_analysis(self):
        """Payment method analysis"""
        try:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
            
            # Payment method distribution
            payment_counts = self.df['payment_method'].value_counts()
            ax1.pie(payment_counts.values, labels=payment_counts.index, autopct='%1.1f%%')
            ax1.set_title('Payment Method Distribution')
            
            # Payment method by revenue
            payment_revenue = self.df.groupby('payment_method')['original_price_inr'].sum().sort_values()
            ax2.barh(payment_revenue.index, payment_revenue.values)
            ax2.set_title('Revenue by Payment Method')
            ax2.set_xlabel('Revenue (₹)')
            
            plt.tight_layout()
            plt.savefig('outputs/payment_analysis.png', dpi=300, bbox_inches='tight')
            plt.close()
            
        except Exception as e:
            print(f"Error in payment analysis: {e}")