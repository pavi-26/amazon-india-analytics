# src/data_generator.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

class AmazonDataGenerator:
    def __init__(self, num_transactions=50000):
        self.num_transactions = num_transactions
        self.categories = [
            'Electronics', 'Clothing', 'Books', 'Home & Kitchen', 
            'Beauty', 'Sports', 'Automotive', 'Grocery'
        ]
        self.cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 
                      'Hyderabad', 'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow']
        self.payment_methods = ['Credit Card', 'Debit Card', 'UPI', 'Net Banking', 'COD']
        
    def generate_realistic_data(self):
        """Generate realistic e-commerce data with intentional data quality issues"""
        np.random.seed(42)
        random.seed(42)
        
        # Generate base data with proper date handling
        dates = self._generate_dates()
        
        data = {
            'transaction_id': range(1, self.num_transactions + 1),
            'customer_id': np.random.randint(1000, 50000, self.num_transactions),
            'product_id': np.random.randint(1, 2000, self.num_transactions),
            'category': np.random.choice(self.categories, self.num_transactions),
            'original_price_inr': np.random.exponential(1500, self.num_transactions),
            'quantity': np.random.poisson(2, self.num_transactions),
            'order_date': dates,
            'customer_city': np.random.choice(self.cities, self.num_transactions),
            'payment_method': np.random.choice(self.payment_methods, self.num_transactions),
            'customer_age': np.random.randint(18, 70, self.num_transactions),
            'customer_rating': np.random.uniform(1, 5, self.num_transactions),
            'is_prime_member': np.random.choice([True, False], self.num_transactions, p=[0.6, 0.4]),
            'delivery_days': np.random.poisson(5, self.num_transactions)
        }
        
        df = pd.DataFrame(data)
        
        # Introduce data quality issues
        df = self._introduce_data_issues(df)
        
        return df
    
    def _generate_dates(self):
        """Generate dates from 2015 to 2025"""
        start_date = datetime(2015, 1, 1)
        end_date = datetime(2025, 12, 31)
        date_range = (end_date - start_date).days
        
        dates = []
        for _ in range(self.num_transactions):
            random_days = random.randint(0, date_range)
            random_date = start_date + timedelta(days=random_days)
            dates.append(random_date)
        
        return dates
    
    def _introduce_data_issues(self, df):
        """Introduce realistic data quality issues"""
        # 1. Missing values
        missing_mask = np.random.random(len(df)) < 0.08
        df.loc[missing_mask, 'customer_city'] = None
        df.loc[missing_mask, 'customer_rating'] = np.nan
        
        # 2. Inconsistent city formatting
        format_mask = np.random.random(len(df)) < 0.05
        df.loc[format_mask, 'customer_city'] = df.loc[format_mask, 'customer_city'].str.upper()
        
        # 3. Price outliers
        outlier_mask = np.random.random(len(df)) < 0.03
        df.loc[outlier_mask, 'original_price_inr'] = df.loc[outlier_mask, 'original_price_inr'] * 10
        
        # 4. Duplicate records
        duplicates = df.sample(n=int(0.02 * len(df)))
        df = pd.concat([df, duplicates], ignore_index=True)
        
        # 5. Inconsistent date formats
        date_mask = np.random.random(len(df)) < 0.04
        for idx in df[date_mask].index:
            df.loc[idx, 'order_date'] = df.loc[idx, 'order_date'].strftime('%d-%m-%Y')
        
        # 6. Invalid categories
        invalid_cat_mask = np.random.random(len(df)) < 0.03
        df.loc[invalid_cat_mask, 'category'] = 'Unknown_Category'
        
        # 7. Inconsistent payment methods
        payment_mask = np.random.random(len(df)) < 0.04
        df.loc[payment_mask, 'payment_method'] = df.loc[payment_mask, 'payment_method'].str.upper()
        
        # 8. Boolean inconsistencies
        bool_mask = np.random.random(len(df)) < 0.05
        df.loc[bool_mask, 'is_prime_member'] = np.where(
            df.loc[bool_mask, 'is_prime_member'], 'Yes', 'No'
        )
        
        # 9. Rating format inconsistencies
        rating_mask = np.random.random(len(df)) < 0.06
        for idx in df[rating_mask].index:
            rating = df.loc[idx, 'customer_rating']
            if rating > 3:
                df.loc[idx, 'customer_rating'] = f"{rating:.1f} stars"
            else:
                df.loc[idx, 'customer_rating'] = f"{rating}/5"
        
        # 10. Delivery days inconsistencies
        delivery_mask = np.random.random(len(df)) < 0.04
        for idx in df[delivery_mask].index:
            days = df.loc[idx, 'delivery_days']
            if days <= 1:
                df.loc[idx, 'delivery_days'] = 'Same Day'
            elif days <= 3:
                df.loc[idx, 'delivery_days'] = '2-3 days'
        
        return df