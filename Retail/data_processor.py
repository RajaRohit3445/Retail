"""
Retail Data Processor
Processes various retail CSV files and prepares them for analysis
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path
from typing import Dict, List, Optional
import warnings
warnings.filterwarnings('ignore')


class RetailDataProcessor:
    """Processes retail sales and expense data from CSV files"""
    
    def __init__(self, data_dir: str = "Sales Dataset"):
        self.data_dir = Path(data_dir)
        self.processed_data: Dict[str, pd.DataFrame] = {}
        
    def load_csv(self, filename: str) -> Optional[pd.DataFrame]:
        """Load a CSV file and return DataFrame"""
        filepath = self.data_dir / filename
        if not filepath.exists():
            print(f"Warning: {filepath} not found. Creating sample data structure.")
            return None
        
        try:
            # Try different encodings
            for encoding in ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']:
                try:
                    df = pd.read_csv(filepath, encoding=encoding)
                    return df
                except UnicodeDecodeError:
                    continue
            return pd.read_csv(filepath)
        except Exception as e:
            print(f"Error loading {filename}: {e}")
            return None
    
    def process_sale_report(self) -> pd.DataFrame:
        """Process Sale Report CSV"""
        df = self.load_csv("Sale Report.csv")
        if df is None:
            # Create sample structure
            df = pd.DataFrame({
                'Date': pd.date_range('2021-01-01', periods=365, freq='D'),
                'Product': np.random.choice(['Product A', 'Product B', 'Product C'], 365),
                'Quantity': np.random.randint(1, 100, 365),
                'Unit_Price': np.random.uniform(10, 500, 365),
                'Total_Sales': np.random.uniform(100, 5000, 365),
                'Region': np.random.choice(['North', 'South', 'East', 'West'], 365)
            })
            df['Total_Sales'] = df['Quantity'] * df['Unit_Price']
        
        # Standardize column names
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        
        # Ensure date column is datetime
        date_cols = [col for col in df.columns if 'date' in col.lower()]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors='coerce')
        
        self.processed_data['sale_report'] = df
        return df
    
    def process_international_sales(self) -> pd.DataFrame:
        """Process International Sale Report CSV"""
        df = self.load_csv("International sale Report.csv")
        if df is None:
            df = pd.DataFrame({
                'Date': pd.date_range('2021-01-01', periods=180, freq='D'),
                'Country': np.random.choice(['USA', 'UK', 'Canada', 'Australia', 'Germany'], 180),
                'Product': np.random.choice(['Product A', 'Product B', 'Product C'], 180),
                'Quantity': np.random.randint(1, 50, 180),
                'Sales_Amount': np.random.uniform(500, 10000, 180),
                'Currency': np.random.choice(['USD', 'GBP', 'CAD', 'AUD', 'EUR'], 180)
            })
        
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        date_cols = [col for col in df.columns if 'date' in col.lower()]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors='coerce')
        
        self.processed_data['international_sales'] = df
        return df
    
    def process_expenses(self) -> pd.DataFrame:
        """Process Expense IIGF CSV"""
        df = self.load_csv("Expense IIGF.csv")
        if df is None:
            df = pd.DataFrame({
                'Date': pd.date_range('2021-01-01', periods=365, freq='D'),
                'Category': np.random.choice(['Marketing', 'Operations', 'R&D', 'Administration'], 365),
                'Amount': np.random.uniform(100, 5000, 365),
                'Department': np.random.choice(['Sales', 'IT', 'HR', 'Finance'], 365),
                'Description': [f'Expense {i}' for i in range(365)]
            })
        
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        date_cols = [col for col in df.columns if 'date' in col.lower()]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors='coerce')
        
        self.processed_data['expenses'] = df
        return df
    
    def process_amazon_sales(self) -> pd.DataFrame:
        """Process Amazon Sale Report CSV"""
        df = self.load_csv("Amazon Sale Report.csv")
        if df is None:
            df = pd.DataFrame({
                'Date': pd.date_range('2021-01-01', periods=365, freq='D'),
                'ASIN': [f'B0{np.random.randint(100000000, 999999999)}' for _ in range(365)],
                'Product_Name': np.random.choice(['Widget A', 'Widget B', 'Widget C'], 365),
                'Units_Sold': np.random.randint(1, 200, 365),
                'Revenue': np.random.uniform(50, 5000, 365),
                'Fulfillment': np.random.choice(['FBA', 'FBM'], 365)
            })
        
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        date_cols = [col for col in df.columns if 'date' in col.lower()]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors='coerce')
        
        self.processed_data['amazon_sales'] = df
        return df
    
    def process_pl_report(self) -> pd.DataFrame:
        """Process P&L March 2021 CSV"""
        df = self.load_csv("P  L March 2021.csv")
        if df is None:
            df = pd.DataFrame({
                'Category': ['Revenue', 'Cost of Goods Sold', 'Gross Profit', 
                            'Operating Expenses', 'Operating Income', 'Net Income'],
                'Amount': [100000, 60000, 40000, 25000, 15000, 12000],
                'Month': 'March 2021'
            })
        
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        self.processed_data['pl_report'] = df
        return df
    
    def process_monthly_data(self) -> pd.DataFrame:
        """Process May-2022 CSV"""
        df = self.load_csv("May-2022.csv")
        if df is None:
            df = pd.DataFrame({
                'Date': pd.date_range('2022-05-01', '2022-05-31', freq='D'),
                'Daily_Sales': np.random.uniform(1000, 10000, 31),
                'Orders': np.random.randint(10, 200, 31),
                'Customers': np.random.randint(5, 150, 31)
            })
        
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        date_cols = [col for col in df.columns if 'date' in col.lower()]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors='coerce')
        
        self.processed_data['monthly_data'] = df
        return df
    
    def process_warehouse_comparison(self) -> pd.DataFrame:
        """Process Cloud Warehouse Comparison Chart CSV"""
        df = self.load_csv("Cloud Warehouse Compersion Chart.csv")
        if df is None:
            df = pd.DataFrame({
                'Warehouse': ['Warehouse A', 'Warehouse B', 'Warehouse C', 'Cloud Warehouse'],
                'Storage_Cost': [5000, 4500, 4800, 3000],
                'Efficiency_Score': [75, 80, 78, 95],
                'Capacity': [10000, 12000, 11000, 50000],
                'Location': ['North', 'South', 'East', 'Cloud']
            })
        
        df.columns = df.columns.str.strip().str.replace(' ', '_')
        self.processed_data['warehouse_comparison'] = df
        return df
    
    def process_all(self) -> Dict[str, pd.DataFrame]:
        """Process all CSV files"""
        print("Processing all retail data files...")
        self.process_sale_report()
        self.process_international_sales()
        self.process_expenses()
        self.process_amazon_sales()
        self.process_pl_report()
        self.process_monthly_data()
        self.process_warehouse_comparison()
        print(f"Processed {len(self.processed_data)} datasets")
        return self.processed_data
    
    def get_summary_stats(self) -> pd.DataFrame:
        """Get summary statistics for all processed datasets"""
        summaries = []
        for name, df in self.processed_data.items():
            summary = {
                'Dataset': name,
                'Rows': len(df),
                'Columns': len(df.columns),
                'Missing_Values': df.isnull().sum().sum(),
                'Date_Range': 'N/A'
            }
            
            # Find date column
            date_cols = [col for col in df.columns if 'date' in col.lower()]
            if date_cols and df[date_cols[0]].dtype == 'datetime64[ns]':
                summary['Date_Range'] = f"{df[date_cols[0]].min()} to {df[date_cols[0]].max()}"
            
            summaries.append(summary)
        
        return pd.DataFrame(summaries)


if __name__ == "__main__":
    processor = RetailDataProcessor()
    data = processor.process_all()
    print("\nSummary Statistics:")
    print(processor.get_summary_stats())
