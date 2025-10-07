# src/database_operations.py
import sqlite3
import pandas as pd
from sqlalchemy import create_engine

class DatabaseManager:
    def __init__(self, db_path='amazon_analytics.db'):
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}')
        
    def create_database_schema(self):
        """Create database schema"""
        try:
            with self.engine.connect() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS transactions (
                        transaction_id INTEGER,
                        customer_id INTEGER,
                        product_id INTEGER,
                        category TEXT,
                        original_price_inr REAL,
                        quantity INTEGER,
                        order_date TEXT,
                        customer_city TEXT,
                        payment_method TEXT,
                        customer_age INTEGER,
                        customer_rating REAL,
                        is_prime_member INTEGER,
                        delivery_days REAL
                    )
                """)
            print("✅ Database schema created")
        except Exception as e:
            print(f"❌ Error creating schema: {e}")
        
    def load_data_to_database(self, df):
        """Load data to database"""
        try:
            df.to_sql('transactions', self.engine, if_exists='replace', index=False)
            print("✅ Data loaded to database")
        except Exception as e:
            print(f"❌ Error loading data: {e}")
        
    def execute_business_queries(self):
        """Execute business queries"""
        try:
            with self.engine.connect() as conn:
                # Simple test query
                result = pd.read_sql("SELECT COUNT(*) as total_records FROM transactions", conn)
                print(f"✅ Database contains {result.iloc[0]['total_records']} records")
            return {}
        except Exception as e:
            print(f"❌ Error executing queries: {e}")
            return {}