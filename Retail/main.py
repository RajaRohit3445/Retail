"""
Retail Analytics - Main Application
Entry point for the retail analytics system
"""

import argparse
import sys
from pathlib import Path
from data_processor import RetailDataProcessor
from retail_analyzer import RetailAnalyzer


def run_analysis(data_dir: str = "Sales Dataset", output_format: str = "console"):
    """Run retail data analysis"""
    print("=" * 60)
    print("Retail Analytics System")
    print("=" * 60)
    
    # Initialize processor
    processor = RetailDataProcessor(data_dir=data_dir)
    
    # Process all data
    print("\n[1/3] Processing data files...")
    data = processor.process_all()
    
    # Display summary
    print("\n[2/3] Data Summary:")
    summary = processor.get_summary_stats()
    print(summary.to_string(index=False))
    
    # Run analysis
    print("\n[3/3] Running analytics...")
    analyzer = RetailAnalyzer(processor)
    
    # Display key metrics
    print("\n" + "=" * 60)
    print("KEY METRICS")
    print("=" * 60)
    
    profitability = analyzer.profitability_analysis()
    if profitability:
        print(f"\nFinancial Overview:")
        print(f"   Total Sales:      ${profitability.get('total_sales', 0):,.2f}")
        print(f"   Total Expenses:   ${profitability.get('total_expenses', 0):,.2f}")
        print(f"   Net Profit:       ${profitability.get('net_profit', 0):,.2f}")
        print(f"   Profit Margin:    {profitability.get('profit_margin', 0):.2f}%")
        print(f"   ROI:              {profitability.get('roi', 0):.2f}%")
    
    sales_trend = analyzer.sales_trend_analysis()
    if sales_trend:
        print(f"\nSales Trends:")
        print(f"   Total Sales:       ${sales_trend.get('total_sales', 0):,.2f}")
        print(f"   Avg Monthly:       ${sales_trend.get('average_monthly', 0):,.2f}")
        print(f"   Growth Rate:       {sales_trend.get('growth_rate', 0):.2f}%")
    
    # Display insights
    print("\n" + "=" * 60)
    print("KEY INSIGHTS")
    print("=" * 60)
    insights = analyzer.generate_insights()
    for i, insight in enumerate(insights, 1):
        # Remove emojis for Windows compatibility
        clean_insight = insight.encode('ascii', 'ignore').decode('ascii')
        print(f"{i}. {clean_insight}")
    
    # Product performance
    products = analyzer.product_performance()
    if not products.empty:
        print("\n" + "=" * 60)
        print("TOP 5 PRODUCTS BY SALES")
        print("=" * 60)
        print(products.head(5).to_string(index=False))
    
    # Regional analysis
    regional = analyzer.regional_analysis()
    if not regional.empty:
        print("\n" + "=" * 60)
        print("REGIONAL PERFORMANCE")
        print("=" * 60)
        print(regional.to_string(index=False))
    
    print("\n" + "=" * 60)
    print("Analysis Complete!")
    print("=" * 60)
    print("\nTip: Run 'streamlit run dashboard.py' for interactive visualizations")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Retail Analytics System")
    parser.add_argument(
        "--data-dir",
        type=str,
        default="Sales Dataset",
        help="Directory containing CSV data files"
    )
    parser.add_argument(
        "--format",
        type=str,
        choices=["console", "json", "csv"],
        default="console",
        help="Output format"
    )
    
    args = parser.parse_args()
    
    try:
        run_analysis(data_dir=args.data_dir, output_format=args.format)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
