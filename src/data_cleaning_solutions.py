# src/data_cleaning_solutions.py
import pandas as pd
import numpy as np
import re
from datetime import datetime
from sklearn.impute import KNNImputer
import warnings
warnings.filterwarnings('ignore')

class DataCleaningSolutions:
    def __init__(self, df):
        self.df = df.copy()
        self.cleaning_reports = {}
    
    def solve_all_cleaning_challenges(self):
        """Execute all 10 data cleaning challenges"""
        print("🧹 Starting Comprehensive Data Cleaning...")
        
        # Question 1: Date Standardization
        self.df = self.clean_dates_question1()
        
        # Question 2: Price Cleaning  
        self.df = self.clean_prices_question2()
        
        # Question 3: Rating Standardization
        self.df = self.clean_ratings_question3()
        
        # Question 4: City Name Standardization
        self.df = self.clean_cities_question4()
        
        # Question 5: Boolean Column Standardization
        self.df = self.clean_booleans_question5()
        
        # Question 6: Category Standardization
        self.df = self.clean_categories_question6()
        
        # Question 7: Delivery Days Cleaning
        self.df = self.clean_delivery_days_question7()
        
        # Question 8: Duplicate Handling
        self.df = self.handle_duplicates_question8()
        
        # Question 9: Outlier Detection & Correction
        self.df = self.handle_outliers_question9()
        
        # Question 10: Payment Method Standardization
        self.df = self.clean_payment_methods_question10()
        
        print("✅ All data cleaning challenges completed!")
        return self.df
    
    def clean_dates_question1(self):
        """Question 1: Standardize multiple date formats"""
        print("📅 1. Cleaning dates with multiple formats...")
        
        def parse_date(date_val):
            if pd.isna(date_val):
                return pd.NaT
                
            # If already datetime, return as is
            if isinstance(date_val, datetime):
                return date_val
                
            date_str = str(date_val).strip()
            
            try:
                # Try different date formats
                formats = [
                    '%Y-%m-%d', '%d-%m-%Y', '%d/%m/%Y', 
                    '%Y-%m-%d %H:%M:%S', '%d-%m-%y'
                ]
                
                for fmt in formats:
                    try:
                        return datetime.strptime(date_str, fmt)
                    except ValueError:
                        continue
                        
            except Exception:
                pass
                
            return pd.NaT
        
        self.df['order_date'] = self.df['order_date'].apply(parse_date)
        invalid_dates = self.df['order_date'].isna().sum()
        
        self.cleaning_reports['date_cleaning'] = {
            'invalid_dates_removed': invalid_dates,
            'date_range': f"{self.df['order_date'].min().strftime('%Y-%m-%d')} to {self.df['order_date'].max().strftime('%Y-%m-%d')}"
        }
        
        return self.df
    
    def clean_prices_question2(self):
        """Question 2: Clean price column with mixed formats"""
        print("💰 2. Cleaning price formats...")
        
        def extract_price(price_val):
            if pd.isna(price_val):
                return np.nan
                
            price_str = str(price_val).strip()
            
            # Handle text entries
            if any(phrase in price_str.lower() for phrase in ['request', 'contact', 'na', 'n/a']):
                return np.nan
            
            # Extract numeric values
            price_str = re.sub(r'[₹, ]', '', price_str)
            matches = re.findall(r'\d+\.?\d*', price_str)
            
            if matches:
                price = float(matches[0])
                # Handle potential decimal errors
                if price > 1000000:
                    price = price / 100
                return price
            
            return np.nan
        
        self.df['original_price_inr'] = self.df['original_price_inr'].apply(extract_price)
        
        # Impute missing prices
        self.df['original_price_inr'] = self.df.groupby('category')['original_price_inr'].transform(
            lambda x: x.fillna(x.median())
        )
        
        price_stats = self.df['original_price_inr'].describe()
        self.cleaning_reports['price_cleaning'] = {
            'average_price': f"₹{price_stats['mean']:.2f}",
            'price_range': f"₹{price_stats['min']:.2f} - ₹{price_stats['max']:.2f}"
        }
        
        return self.df
    
    def clean_ratings_question3(self):
        """Question 3: Standardize rating formats"""
        print("⭐ 3. Standardizing customer ratings...")
        
        def standardize_rating(rating_val):
            if pd.isna(rating_val):
                return np.nan
                
            rating_str = str(rating_val).strip().lower()
            
            # Handle different formats
            if 'star' in rating_str:
                numbers = re.findall(r'\d+\.?\d*', rating_str)
                return float(numbers[0]) if numbers else np.nan
            elif '/' in rating_str:
                parts = rating_str.split('/')
                if len(parts) == 2:
                    try:
                        numerator, denominator = map(float, parts)
                        return (numerator / denominator) * 5.0
                    except:
                        return np.nan
            else:
                numbers = re.findall(r'\d+\.?\d*', rating_str)
                if numbers:
                    rating = float(numbers[0])
                    return min(max(rating, 1.0), 5.0)
            
            return np.nan
        
        self.df['customer_rating'] = self.df['customer_rating'].apply(standardize_rating)
        
        # Fill remaining missing values with mean
        self.df['customer_rating'] = self.df['customer_rating'].fillna(
            self.df['customer_rating'].mean()
        )
        
        self.df['customer_rating'] = self.df['customer_rating'].clip(1.0, 5.0)
        
        rating_stats = self.df['customer_rating'].describe()
        self.cleaning_reports['rating_cleaning'] = {
            'average_rating': f"{rating_stats['mean']:.2f}/5.0"
        }
        
        return self.df
    
    def clean_cities_question4(self):
        """Question 4: Standardize city names"""
        print("🏙️ 4. Standardizing city names...")
        
        city_mapping = {
            'bangalore': 'Bengaluru', 'bengaluru': 'Bengaluru',
            'mumbai': 'Mumbai', 'bombay': 'Mumbai',
            'delhi': 'Delhi', 'new delhi': 'Delhi',
            'kolkata': 'Kolkata', 'calcutta': 'Kolkata',
            'chennai': 'Chennai', 'madras': 'Chennai',
            'hyderabad': 'Hyderabad',
            'pune': 'Pune',
            'ahmedabad': 'Ahmedabad',
            'jaipur': 'Jaipur',
            'lucknow': 'Lucknow'
        }
        
        def standardize_city(city_name):
            if pd.isna(city_name):
                return 'Unknown'
                
            city_str = str(city_name).strip().lower()
            
            for wrong, correct in city_mapping.items():
                if wrong == city_str:
                    return correct
            
            return city_name.title()
        
        self.df['customer_city'] = self.df['customer_city'].apply(standardize_city)
        
        city_counts = self.df['customer_city'].value_counts()
        self.cleaning_reports['city_cleaning'] = {
            'top_cities': dict(city_counts.head(5)),
            'unique_cities': len(city_counts)
        }
        
        return self.df
    
    def clean_booleans_question5(self):
        """Question 5: Standardize boolean columns"""
        print("🔘 5. Standardizing boolean columns...")
        
        def standardize_boolean(value):
            if pd.isna(value):
                return False
                
            if isinstance(value, bool):
                return value
            elif isinstance(value, (int, float)):
                return bool(value)
            elif isinstance(value, str):
                value_str = value.strip().lower()
                if value_str in ['yes', 'y', 'true', '1']:
                    return True
                elif value_str in ['no', 'n', 'false', '0']:
                    return False
            
            return False
        
        self.df['is_prime_member'] = self.df['is_prime_member'].apply(standardize_boolean)
        
        true_count = self.df['is_prime_member'].sum()
        self.cleaning_reports['boolean_cleaning'] = {
            'prime_members': f"{true_count} ({(true_count/len(self.df))*100:.1f}%)"
        }
        
        return self.df
    
    def clean_categories_question6(self):
        """Question 6: Standardize category names"""
        print("📦 6. Standardizing product categories...")
        
        category_mapping = {
            'electronics': 'Electronics',
            'electronic': 'Electronics',
            'clothing': 'Clothing',
            'books': 'Books',
            'home & kitchen': 'Home & Kitchen',
            'home': 'Home & Kitchen',
            'kitchen': 'Home & Kitchen',
            'beauty': 'Beauty',
            'sports': 'Sports',
            'automotive': 'Automotive',
            'grocery': 'Grocery',
            'unknown_category': 'Other'
        }
        
        def standardize_category(category_name):
            if pd.isna(category_name):
                return 'Other'
                
            category_str = str(category_name).strip().lower()
            
            for wrong, correct in category_mapping.items():
                if wrong in category_str:
                    return correct
            
            return category_name.title()
        
        self.df['category'] = self.df['category'].apply(standardize_category)
        
        category_dist = self.df['category'].value_counts()
        self.cleaning_reports['category_cleaning'] = {
            'unique_categories': len(category_dist)
        }
        
        return self.df
    
    def clean_delivery_days_question7(self):
        """Question 7: Clean delivery days column"""
        print("🚚 7. Cleaning delivery days data...")
        
        def extract_delivery_days(delivery_val):
            if pd.isna(delivery_val):
                return np.nan
                
            delivery_str = str(delivery_val).strip().lower()
            
            # Handle text entries
            if 'same day' in delivery_str or 'today' in delivery_str:
                return 0
            elif '1-2' in delivery_str or '1 to 2' in delivery_str:
                return 1.5
            elif '2-3' in delivery_str:
                return 2.5
            elif '3-4' in delivery_str:
                return 3.5
            elif 'week' in delivery_str:
                return 7
            
            # Extract numeric values
            numbers = re.findall(r'\d+\.?\d*', delivery_str)
            if numbers:
                days = float(numbers[0])
                if 0 <= days <= 30:
                    return days
            
            return np.nan
        
        self.df['delivery_days'] = self.df['delivery_days'].apply(extract_delivery_days)
        
        # Fill missing values
        self.df['delivery_days'] = self.df['delivery_days'].fillna(
            self.df['delivery_days'].median()
        )
        
        self.df['delivery_days'] = self.df['delivery_days'].clip(0, 14)
        
        delivery_stats = self.df['delivery_days'].describe()
        self.cleaning_reports['delivery_cleaning'] = {
            'average_delivery': f"{delivery_stats['mean']:.1f} days"
        }
        
        return self.df
    
    def handle_duplicates_question8(self):
        """Question 8: Handle duplicate transactions"""
        print("🔍 8. Handling duplicate transactions...")
        
        initial_count = len(self.df)
        
        # Remove exact duplicates
        self.df = self.df.drop_duplicates()
        
        final_count = len(self.df)
        self.cleaning_reports['duplicate_handling'] = {
            'duplicates_removed': initial_count - final_count
        }
        
        return self.df
    
    def handle_outliers_question9(self):
        """Question 9: Handle price outliers"""
        print("📊 9. Handling price outliers...")
        
        # Use IQR method
        Q1 = self.df['original_price_inr'].quantile(0.25)
        Q3 = self.df['original_price_inr'].quantile(0.75)
        IQR = Q3 - Q1
        upper_bound = Q3 + 1.5 * IQR
        
        # Cap outliers
        outliers = self.df['original_price_inr'] > upper_bound
        self.df.loc[outliers, 'original_price_inr'] = upper_bound
        
        self.cleaning_reports['outlier_handling'] = {
            'outliers_capped': outliers.sum()
        }
        
        return self.df
    
    def clean_payment_methods_question10(self):
        """Question 10: Standardize payment methods"""
        print("💳 10. Standardizing payment methods...")
        
        payment_mapping = {
            'upi': 'UPI',
            'phonepe': 'UPI',
            'googlepay': 'UPI',
            'credit card': 'Credit Card',
            'debit card': 'Debit Card',
            'net banking': 'Net Banking',
            'cash on delivery': 'Cash on Delivery',
            'cod': 'Cash on Delivery'
        }
        
        def standardize_payment(method):
            if pd.isna(method):
                return 'Unknown'
                
            method_str = str(method).strip().lower()
            
            for wrong, correct in payment_mapping.items():
                if wrong in method_str:
                    return correct
            
            return method.title()
        
        self.df['payment_method'] = self.df['payment_method'].apply(standardize_payment)
        
        payment_dist = self.df['payment_method'].value_counts()
        self.cleaning_reports['payment_cleaning'] = {
            'most_popular': payment_dist.index[0]
        }
        
        return self.df
    
    def get_cleaning_summary(self):
        return self.cleaning_reports