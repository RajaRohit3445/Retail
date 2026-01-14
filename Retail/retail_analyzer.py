"""
Retail Analytics Engine
Performs various analyses on retail data
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from data_processor import RetailDataProcessor


class RetailAnalyzer:
    """Performs analytics on retail data"""
    
    def __init__(self, processor: RetailDataProcessor):
        self.processor = processor
        self.data = processor.processed_data
    
    def sales_trend_analysis(self) -> Dict:
        """Analyze sales trends over time"""
        if 'sale_report' not in self.data:
            return {}
        
        df = self.data['sale_report']
        date_col = [col for col in df.columns if 'date' in col.lower()]
        sales_col = [col for col in df.columns if 'sales' in col.lower() or 'total' in col.lower()]
        
        if not date_col or not sales_col:
            return {}
        
        df_sorted = df.sort_values(date_col[0])
        df_sorted['Month'] = pd.to_datetime(df_sorted[date_col[0]]).dt.to_period('M')
        
        monthly_sales = df_sorted.groupby('Month')[sales_col[0]].sum()
        
        return {
            'monthly_sales': monthly_sales.to_dict(),
            'total_sales': df[sales_col[0]].sum(),
            'average_monthly': monthly_sales.mean(),
            'growth_rate': ((monthly_sales.iloc[-1] - monthly_sales.iloc[0]) / monthly_sales.iloc[0] * 100) if len(monthly_sales) > 1 else 0
        }
    
    def product_performance(self) -> pd.DataFrame:
        """Analyze product performance"""
        if 'sale_report' not in self.data:
            return pd.DataFrame()
        
        df = self.data['sale_report']
        product_col = [col for col in df.columns if 'product' in col.lower()]
        sales_col = [col for col in df.columns if 'sales' in col.lower() or 'total' in col.lower()]
        qty_col = [col for col in df.columns if 'quantity' in col.lower() or 'qty' in col.lower()]
        
        if not product_col:
            return pd.DataFrame()
        
        product_analysis = df.groupby(product_col[0]).agg({
            sales_col[0] if sales_col else df.columns[0]: ['sum', 'mean', 'count'],
            qty_col[0] if qty_col else df.columns[0]: 'sum'
        }).reset_index()
        
        product_analysis.columns = ['Product', 'Total_Sales', 'Avg_Sales', 'Order_Count', 'Total_Quantity']
        product_analysis = product_analysis.sort_values('Total_Sales', ascending=False)
        
        return product_analysis
    
    def regional_analysis(self) -> pd.DataFrame:
        """Analyze sales by region"""
        if 'sale_report' not in self.data:
            return pd.DataFrame()
        
        df = self.data['sale_report']
        region_col = [col for col in df.columns if 'region' in col.lower()]
        sales_col = [col for col in df.columns if 'sales' in col.lower() or 'total' in col.lower()]
        
        if not region_col or not sales_col:
            return pd.DataFrame()
        
        regional = df.groupby(region_col[0])[sales_col[0]].agg(['sum', 'mean', 'count']).reset_index()
        regional.columns = ['Region', 'Total_Sales', 'Avg_Sales', 'Order_Count']
        regional = regional.sort_values('Total_Sales', ascending=False)
        
        return regional
    
    def expense_analysis(self) -> Dict:
        """Analyze expenses by category"""
        if 'expenses' not in self.data:
            return {}
        
        df = self.data['expenses']
        category_col = [col for col in df.columns if 'category' in col.lower()]
        amount_col = [col for col in df.columns if 'amount' in col.lower()]
        
        if not category_col or not amount_col:
            return {}
        
        expense_by_category = df.groupby(category_col[0])[amount_col[0]].sum().sort_values(ascending=False)
        total_expenses = df[amount_col[0]].sum()
        
        return {
            'by_category': expense_by_category.to_dict(),
            'total_expenses': total_expenses,
            'average_expense': df[amount_col[0]].mean(),
            'top_category': expense_by_category.index[0] if len(expense_by_category) > 0 else None
        }
    
    def profitability_analysis(self) -> Dict:
        """Calculate profitability metrics"""
        sales_data = self.sales_trend_analysis()
        expense_data = self.expense_analysis()
        
        if not sales_data or not expense_data:
            return {}
        
        total_sales = sales_data.get('total_sales', 0)
        total_expenses = expense_data.get('total_expenses', 0)
        net_profit = total_sales - total_expenses
        profit_margin = (net_profit / total_sales * 100) if total_sales > 0 else 0
        
        return {
            'total_sales': total_sales,
            'total_expenses': total_expenses,
            'net_profit': net_profit,
            'profit_margin': profit_margin,
            'roi': (net_profit / total_expenses * 100) if total_expenses > 0 else 0
        }
    
    def international_sales_analysis(self) -> pd.DataFrame:
        """Analyze international sales by country"""
        if 'international_sales' not in self.data:
            return pd.DataFrame()
        
        df = self.data['international_sales']
        country_col = [col for col in df.columns if 'country' in col.lower()]
        sales_col = [col for col in df.columns if 'sales' in col.lower() or 'amount' in col.lower()]
        
        if not country_col or not sales_col:
            return pd.DataFrame()
        
        international = df.groupby(country_col[0])[sales_col[0]].agg(['sum', 'mean', 'count']).reset_index()
        international.columns = ['Country', 'Total_Sales', 'Avg_Sales', 'Order_Count']
        international = international.sort_values('Total_Sales', ascending=False)
        
        return international
    
    def amazon_performance(self) -> Dict:
        """Analyze Amazon sales performance"""
        if 'amazon_sales' not in self.data:
            return {}
        
        df = self.data['amazon_sales']
        revenue_col = [col for col in df.columns if 'revenue' in col.lower()]
        units_col = [col for col in df.columns if 'units' in col.lower() or 'sold' in col.lower()]
        fulfillment_col = [col for col in df.columns if 'fulfillment' in col.lower()]
        
        if not revenue_col:
            return {}
        
        total_revenue = df[revenue_col[0]].sum()
        avg_order_value = df[revenue_col[0]].mean()
        
        result = {
            'total_revenue': total_revenue,
            'avg_order_value': avg_order_value,
            'total_orders': len(df)
        }
        
        if units_col:
            result['total_units_sold'] = df[units_col[0]].sum()
            result['avg_units_per_order'] = df[units_col[0]].mean()
        
        if fulfillment_col:
            fulfillment_breakdown = df.groupby(fulfillment_col[0])[revenue_col[0]].sum()
            result['fulfillment_breakdown'] = fulfillment_breakdown.to_dict()
        
        return result
    
    def warehouse_efficiency(self) -> pd.DataFrame:
        """Analyze warehouse efficiency"""
        if 'warehouse_comparison' not in self.data:
            return pd.DataFrame()
        
        df = self.data['warehouse_comparison']
        return df.sort_values('Efficiency_Score', ascending=False)
    
    def generate_insights(self) -> List[str]:
        """Generate key insights from all analyses"""
        insights = []
        
        # Sales insights
        sales_trend = self.sales_trend_analysis()
        if sales_trend:
            if sales_trend.get('growth_rate', 0) > 0:
                insights.append(f"Sales are growing at {sales_trend['growth_rate']:.2f}%")
            else:
                insights.append(f"Sales declined by {abs(sales_trend['growth_rate']):.2f}%")
        
        # Profitability insights
        profitability = self.profitability_analysis()
        if profitability:
            margin = profitability.get('profit_margin', 0)
            insights.append(f"Profit margin: {margin:.2f}%")
            if margin < 10:
                insights.append("WARNING: Low profit margin detected - consider cost optimization")
        
        # Product insights
        products = self.product_performance()
        if not products.empty:
            top_product = products.iloc[0]['Product']
            insights.append(f"Top performing product: {top_product}")
        
        # Expense insights
        expenses = self.expense_analysis()
        if expenses:
            top_category = expenses.get('top_category')
            if top_category:
                insights.append(f"Highest expense category: {top_category}")
        
        # International insights
        international = self.international_sales_analysis()
        if not international.empty:
            top_country = international.iloc[0]['Country']
            insights.append(f"Top international market: {top_country}")
        
        return insights


if __name__ == "__main__":
    processor = RetailDataProcessor()
    processor.process_all()
    
    analyzer = RetailAnalyzer(processor)
    
    print("Sales Trend Analysis:")
    print(analyzer.sales_trend_analysis())
    print("\nProduct Performance:")
    print(analyzer.product_performance())
    print("\nProfitability Analysis:")
    print(analyzer.profitability_analysis())
    print("\nKey Insights:")
    for insight in analyzer.generate_insights():
        print(f"- {insight}")
