# main.py
import pandas as pd
import numpy as np
import os
import sys

# Add src to path
sys.path.append('src')

try:
    from data_generator import AmazonDataGenerator
    from data_cleaning_solutions import DataCleaningSolutions
    from eda_solutions import EDASolutions
    from database_operations import DatabaseManager
    from business_insights import BusinessInsightsGenerator
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please run setup.py first")
    sys.exit(1)

def create_directories():
    """Create necessary directories"""
    os.makedirs('data', exist_ok=True)
    os.makedirs('outputs', exist_ok=True)
    os.makedirs('docs', exist_ok=True)

def main():
    print("🚀 Starting Comprehensive Amazon India Analytics Platform")
    print("=" * 70)
    
    create_directories()
    
    try:
        # 1. Generate realistic dataset
        print("\n📊 STEP 1: Generating Realistic E-commerce Dataset...")
        generator = AmazonDataGenerator(num_transactions=50000)  # Reduced for testing
        raw_data = generator.generate_realistic_data()
        print(f"✅ Generated {len(raw_data):,} transactions")
        
        # Save raw data
        raw_data.to_csv('data/raw_amazon_data.csv', index=False)
        print("💾 Raw data saved to: data/raw_amazon_data.csv")
        
        # 2. Execute all data cleaning challenges
        print("\n🧹 STEP 2: Executing 10 Data Cleaning Challenges...")
        cleaner = DataCleaningSolutions(raw_data)
        cleaned_data = cleaner.solve_all_cleaning_challenges()
        cleaning_summary = cleaner.get_cleaning_summary()
        
        print("\n📋 Data Cleaning Summary:")
        for challenge, report in cleaning_summary.items():
            print(f"   {challenge.replace('_', ' ').title()}: {report}")
        
        # Save cleaned data
        cleaned_data.to_csv('data/cleaned_amazon_data.csv', index=False)
        print("💾 Cleaned data saved to: data/cleaned_amazon_data.csv")
        
        # 3. Create comprehensive EDA visualizations
        print("\n📈 STEP 3: Creating Comprehensive EDA Visualizations...")
        eda = EDASolutions(cleaned_data)
        eda.create_all_visualizations()
        print("✅ EDA visualizations saved successfully!")
        
        # 4. Database integration
        print("\n🗄️ STEP 4: Setting up SQL Database...")
        db_manager = DatabaseManager()
        db_manager.create_database_schema()
        db_manager.load_data_to_database(cleaned_data)
        business_queries = db_manager.execute_business_queries()
        print("✅ Database setup completed")
        
        # 5. Generate strategic insights
        print("\n💡 STEP 5: Generating Strategic Business Insights...")
        insights_generator = BusinessInsightsGenerator(cleaned_data, db_manager)
        executive_insights = insights_generator.generate_executive_summary()
        
        # Display insights
        print("\n" + "=" * 70)
        print("🎯 STRATEGIC BUSINESS INSIGHTS")
        print("=" * 70)
        
        if 'strategic_recommendations' in executive_insights:
            print("\n📊 Strategic Recommendations:")
            for rec in executive_insights['strategic_recommendations']:
                print(f"  • {rec}")
        
        # Save insights
        with open('docs/executive_insights.txt', 'w') as f:
            f.write("EXECUTIVE INSIGHTS SUMMARY\n")
            f.write("=" * 30 + "\n")
            for key, value in executive_insights.items():
                f.write(f"\n{key}:\n")
                if isinstance(value, list):
                    for item in value:
                        f.write(f"  - {item}\n")
                elif isinstance(value, dict):
                    for k, v in value.items():
                        f.write(f"  - {k}: {v}\n")
        
        print("\n🎉 PLATFORM SETUP COMPLETED SUCCESSFULLY!")
        print("\n📁 OUTPUTS:")
        print("   ✅ data/raw_amazon_data.csv")
        print("   ✅ data/cleaned_amazon_data.csv") 
        print("   ✅ outputs/ (visualizations)")
        print("   ✅ amazon_analytics.db (SQL database)")
        print("   ✅ docs/executive_insights.txt")
        
        print("\n🚀 NEXT STEPS:")
        print("   👉 Run: streamlit run src/dashboard_app.py")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()