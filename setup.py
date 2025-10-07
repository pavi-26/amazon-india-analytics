# setup.py
import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    requirements = [
        'pandas>=2.0.0',
        'numpy>=1.24.0', 
        'matplotlib>=3.7.0',
        'seaborn>=0.12.0',
        'plotly>=5.14.0',
        'scikit-learn>=1.2.0',
        'sqlalchemy>=2.0.0',
        'streamlit>=1.24.0',
        'openpyxl>=3.1.0',
        'scipy>=1.10.0'
    ]
    
    for package in requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

def create_directories():
    """Create necessary directories"""
    directories = ['data', 'outputs', 'docs', 'src']
    for dir_name in directories:
        os.makedirs(dir_name, exist_ok=True)
        print(f"✅ Created directory: {dir_name}")

if __name__ == "__main__":
    print("🚀 Setting up Amazon Analytics Platform...")
    install_requirements()
    create_directories()
    print("✅ Setup completed successfully!")