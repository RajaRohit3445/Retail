"""
Display detailed analysis results in a formatted way
"""

from data_processor import RetailDataProcessor
from retail_analyzer import RetailAnalyzer
import pandas as pd

def format_currency(value):
    """Format number as currency"""
    return f"${value:,.2f}"

def format_percent(value):
    """Format number as percentage"""
    return f"{value:.2f}%"

def main():
    print("=" * 70)
    print(" " * 20 + "RETAIL ANALYTICS - DETAILED RESULTS")
    print("=" * 70)
    
    # Process data
    processor = RetailDataProcessor()
    processor.process_all()
    analyzer = RetailAnalyzer(processor)
    
    # 1. Financial Overview
    print("\n" + "=" * 70)
    print("1. FINANCIAL OVERVIEW")
    print("=" * 70)
    profitability = analyzer.profitability_analysis()
    if profitability:
        print(f"\n  Total Sales:        {format_currency(profitability.get('total_sales', 0))}")
        print(f"  Total Expenses:    {format_currency(profitability.get('total_expenses', 0))}")
        print(f"  Net Profit:        {format_currency(profitability.get('net_profit', 0))}")
        print(f"  Profit Margin:     {format_percent(profitability.get('profit_margin', 0))}")
        print(f"  ROI:                {format_percent(profitability.get('roi', 0))}")
    
    # 2. Sales Trends
    print("\n" + "=" * 70)
    print("2. SALES TRENDS")
    print("=" * 70)
    sales_trend = analyzer.sales_trend_analysis()
    if sales_trend:
        print(f"\n  Total Sales:        {format_currency(sales_trend.get('total_sales', 0))}")
        print(f"  Average Monthly:    {format_currency(sales_trend.get('average_monthly', 0))}")
        print(f"  Growth Rate:        {format_percent(sales_trend.get('growth_rate', 0))}")
        if 'monthly_sales' in sales_trend:
            print(f"\n  Monthly Sales Breakdown:")
            monthly = sales_trend['monthly_sales']
            for month, sales in list(monthly.items())[:6]:  # Show first 6 months
                print(f"    {month}: {format_currency(sales)}")
            if len(monthly) > 6:
                print(f"    ... and {len(monthly) - 6} more months")
    
    # 3. Product Performance
    print("\n" + "=" * 70)
    print("3. PRODUCT PERFORMANCE")
    print("=" * 70)
    products = analyzer.product_performance()
    if not products.empty:
        print("\n  Top Products by Sales:")
        for idx, row in products.head(10).iterrows():
            print(f"\n    {row['Product']}:")
            print(f"      Total Sales:    {format_currency(row['Total_Sales'])}")
            print(f"      Avg Sales:      {format_currency(row['Avg_Sales'])}")
            print(f"      Orders:         {int(row['Order_Count'])}")
            print(f"      Quantity:       {int(row['Total_Quantity'])}")
    
    # 4. Regional Analysis
    print("\n" + "=" * 70)
    print("4. REGIONAL PERFORMANCE")
    print("=" * 70)
    regional = analyzer.regional_analysis()
    if not regional.empty:
        print("\n  Sales by Region:")
        for idx, row in regional.iterrows():
            print(f"\n    {row['Region']}:")
            print(f"      Total Sales:    {format_currency(row['Total_Sales'])}")
            print(f"      Avg Sales:      {format_currency(row['Avg_Sales'])}")
            print(f"      Orders:         {int(row['Order_Count'])}")
    
    # 5. Expense Analysis
    print("\n" + "=" * 70)
    print("5. EXPENSE ANALYSIS")
    print("=" * 70)
    expenses = analyzer.expense_analysis()
    if expenses:
        print(f"\n  Total Expenses:     {format_currency(expenses.get('total_expenses', 0))}")
        print(f"  Average Expense:    {format_currency(expenses.get('average_expense', 0))}")
        print(f"  Top Category:       {expenses.get('top_category', 'N/A')}")
        if 'by_category' in expenses:
            print(f"\n  Expenses by Category:")
            for category, amount in expenses['by_category'].items():
                print(f"    {category}: {format_currency(amount)}")
    
    # 6. International Sales
    print("\n" + "=" * 70)
    print("6. INTERNATIONAL SALES")
    print("=" * 70)
    international = analyzer.international_sales_analysis()
    if not international.empty:
        print("\n  Sales by Country:")
        for idx, row in international.iterrows():
            print(f"\n    {row['Country']}:")
            print(f"      Total Sales:    {format_currency(row['Total_Sales'])}")
            print(f"      Avg Sales:      {format_currency(row['Avg_Sales'])}")
            print(f"      Orders:         {int(row['Order_Count'])}")
    
    # 7. Amazon Performance
    print("\n" + "=" * 70)
    print("7. AMAZON MARKETPLACE PERFORMANCE")
    print("=" * 70)
    amazon = analyzer.amazon_performance()
    if amazon:
        print(f"\n  Total Revenue:      {format_currency(amazon.get('total_revenue', 0))}")
        print(f"  Avg Order Value:    {format_currency(amazon.get('avg_order_value', 0))}")
        print(f"  Total Orders:       {amazon.get('total_orders', 0):,}")
        if 'total_units_sold' in amazon:
            print(f"  Total Units Sold:   {amazon.get('total_units_sold', 0):,}")
        if 'fulfillment_breakdown' in amazon:
            print(f"\n  Revenue by Fulfillment Method:")
            for method, revenue in amazon['fulfillment_breakdown'].items():
                print(f"    {method}: {format_currency(revenue)}")
    
    # 8. Warehouse Analysis
    print("\n" + "=" * 70)
    print("8. WAREHOUSE EFFICIENCY")
    print("=" * 70)
    warehouses = analyzer.warehouse_efficiency()
    if not warehouses.empty:
        print("\n  Warehouse Comparison:")
        for idx, row in warehouses.iterrows():
            print(f"\n    {row['Warehouse']}:")
            print(f"      Storage Cost:   {format_currency(row.get('Storage_Cost', 0))}")
            print(f"      Efficiency:     {row.get('Efficiency_Score', 0):.1f}/100")
            print(f"      Capacity:       {row.get('Capacity', 0):,}")
    
    # 9. Key Insights
    print("\n" + "=" * 70)
    print("9. KEY INSIGHTS & RECOMMENDATIONS")
    print("=" * 70)
    insights = analyzer.generate_insights()
    for i, insight in enumerate(insights, 1):
        print(f"\n  {i}. {insight}")
    
    print("\n" + "=" * 70)
    print(" " * 25 + "END OF REPORT")
    print("=" * 70)
    print("\nTip: For interactive visualizations, run: streamlit run dashboard.py")
    print("=" * 70)

if __name__ == "__main__":
    main()
