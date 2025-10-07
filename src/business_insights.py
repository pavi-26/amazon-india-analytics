# src/business_insights.py
import pandas as pd

class BusinessInsightsGenerator:
    def __init__(self, df, db_manager):
        self.df = df
        self.db_manager = db_manager
        
    def generate_executive_summary(self):
        """Generate executive insights"""
        try:
            insights = {
                'revenue_growth': self._analyze_revenue_growth(),
                'category_strategy': self._analyze_category_performance(),
                'customer_insights': self._analyze_customer_behavior(),
                'strategic_recommendations': self._generate_strategic_recommendations()
            }
            return insights
        except Exception as e:
            print(f"❌ Error generating insights: {e}")
            return {}
    
    def _analyze_revenue_growth(self):
        """Analyze revenue growth"""
        try:
            total_revenue = self.df['original_price_inr'].sum()
            avg_order_value = self.df['original_price_inr'].mean()
            
            return {
                'total_revenue': f"₹{total_revenue:,.0f}",
                'average_order_value': f"₹{avg_order_value:,.0f}",
                'total_orders': f"{len(self.df):,}"
            }
        except:
            return {}
    
    def _analyze_category_performance(self):
        """Analyze category performance"""
        try:
            top_categories = self.df.groupby('category')['original_price_inr'].sum().nlargest(3)
            return {
                'top_categories': dict(top_categories)
            }
        except:
            return {}
    
    def _analyze_customer_behavior(self):
        """Analyze customer behavior"""
        try:
            prime_members = self.df['is_prime_member'].sum()
            avg_rating = self.df['customer_rating'].mean()
            
            return {
                'prime_members': f"{prime_members:,} ({(prime_members/len(self.df))*100:.1f}%)",
                'average_rating': f"{avg_rating:.2f}/5.0"
            }
        except:
            return {}
    
    def _generate_strategic_recommendations(self):
        """Generate strategic recommendations"""
        return [
            "Focus on high-performing product categories",
            "Increase Prime membership penetration", 
            "Optimize delivery performance",
            "Enhance customer satisfaction initiatives",
            "Expand geographic coverage in top cities"
        ]