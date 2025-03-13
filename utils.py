import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64

def clean_data(df):
    """Clean and prepare the data for analysis."""
    # Ensure required columns exist
    required_columns = ['Year', 'Crop', 'Yield', 'Rainfall']
    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
    
    # Remove any rows with missing values
    df = df.dropna()
    
    # Convert Year to numeric
    df['Year'] = pd.to_numeric(df['Year'])
    
    # Convert Yield and Rainfall to numeric, removing any non-numeric values
    df['Yield'] = pd.to_numeric(df['Yield'], errors='coerce')
    df['Rainfall'] = pd.to_numeric(df['Rainfall'], errors='coerce')
    
    return df

def generate_plots(df):
    """Generate various plots for agricultural data analysis."""
    plots = {}
    
    # Set style for all plots
    plt.style.use('dark_background')
    
    # 1. Yield Trends Over Time
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df, x='Year', y='Yield')
    plt.title('Crop Yield Trends Over Time')
    plt.xlabel('Year')
    plt.ylabel('Yield (tons/hectare)')
    plots['yield_trend'] = fig_to_base64()
    
    # 2. Rainfall vs Yield Correlation
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Rainfall', y='Yield')
    plt.title('Rainfall vs Yield Correlation')
    plt.xlabel('Rainfall (mm)')
    plt.ylabel('Yield (tons/hectare)')
    plots['rainfall_correlation'] = fig_to_base64()
    
    # 3. Average Yield by Crop
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='Crop', y='Yield')
    plt.title('Average Yield by Crop Type')
    plt.xticks(rotation=45)
    plots['crop_comparison'] = fig_to_base64()
    
    return plots

def fig_to_base64():
    """Convert matplotlib figure to base64 string."""
    buf = BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode('utf-8')
