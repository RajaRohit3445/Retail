"""
Retail Analytics Dashboard
Interactive dashboard for retail data visualization and analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from data_processor import RetailDataProcessor
from retail_analyzer import RetailAnalyzer

# Page configuration
st.set_page_config(
    page_title="Retail Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and process all retail data"""
    processor = RetailDataProcessor()
    processor.process_all()
    analyzer = RetailAnalyzer(processor)
    return processor, analyzer

def main():
    st.markdown('<h1 class="main-header">📊 Retail Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    processor, analyzer = load_data()
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Select Page",
        ["Overview", "Sales Analysis", "Product Performance", "Regional Analysis", 
         "Expense Analysis", "International Sales", "Amazon Performance", "Warehouse Analysis"]
    )
    
    if page == "Overview":
        show_overview(analyzer)
    elif page == "Sales Analysis":
        show_sales_analysis(analyzer, processor)
    elif page == "Product Performance":
        show_product_performance(analyzer)
    elif page == "Regional Analysis":
        show_regional_analysis(analyzer)
    elif page == "Expense Analysis":
        show_expense_analysis(analyzer)
    elif page == "International Sales":
        show_international_sales(analyzer)
    elif page == "Amazon Performance":
        show_amazon_performance(analyzer)
    elif page == "Warehouse Analysis":
        show_warehouse_analysis(analyzer)

def show_overview(analyzer: RetailAnalyzer):
    """Display overview dashboard"""
    st.header("📈 Executive Summary")
    
    # Key metrics
    profitability = analyzer.profitability_analysis()
    sales_trend = analyzer.sales_trend_analysis()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Sales", f"${profitability.get('total_sales', 0):,.2f}")
    with col2:
        st.metric("Net Profit", f"${profitability.get('net_profit', 0):,.2f}")
    with col3:
        st.metric("Profit Margin", f"{profitability.get('profit_margin', 0):.2f}%")
    with col4:
        growth = sales_trend.get('growth_rate', 0)
        st.metric("Sales Growth", f"{growth:.2f}%")
    
    # Key insights
    st.header("🔍 Key Insights")
    insights = analyzer.generate_insights()
    for insight in insights:
        st.info(insight)
    
    # Quick charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Sales Trend")
        if sales_trend and 'monthly_sales' in sales_trend:
            monthly_data = sales_trend['monthly_sales']
            # Convert Period objects to strings for JSON serialization
            monthly_data_str = {str(k): v for k, v in monthly_data.items()}
            df_monthly = pd.DataFrame(list(monthly_data_str.items()), columns=['Month', 'Sales'])
            fig = px.line(df_monthly, x='Month', y='Sales', title="Monthly Sales Trend")
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Expense Breakdown")
        expenses = analyzer.expense_analysis()
        if expenses and 'by_category' in expenses:
            expense_data = expenses['by_category']
            df_expenses = pd.DataFrame(list(expense_data.items()), columns=['Category', 'Amount'])
            fig = px.pie(df_expenses, values='Amount', names='Category', title="Expenses by Category")
            st.plotly_chart(fig, use_container_width=True)

def show_sales_analysis(analyzer: RetailAnalyzer, processor: RetailDataProcessor):
    """Display sales analysis"""
    st.header("💰 Sales Analysis")
    
    sales_trend = analyzer.sales_trend_analysis()
    
    if sales_trend:
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Sales", f"${sales_trend.get('total_sales', 0):,.2f}")
            st.metric("Average Monthly Sales", f"${sales_trend.get('average_monthly', 0):,.2f}")
        
        with col2:
            st.metric("Sales Growth Rate", f"{sales_trend.get('growth_rate', 0):.2f}%")
        
        # Monthly sales chart
        if 'monthly_sales' in sales_trend:
            monthly_data = sales_trend['monthly_sales']
            # Convert Period objects to strings for JSON serialization
            monthly_data_str = {str(k): v for k, v in monthly_data.items()}
            df_monthly = pd.DataFrame(list(monthly_data_str.items()), columns=['Month', 'Sales'])
            fig = px.bar(df_monthly, x='Month', y='Sales', title="Monthly Sales")
            st.plotly_chart(fig, use_container_width=True)
    
    # Sales data table
    if 'sale_report' in processor.processed_data:
        st.subheader("Sales Data")
        df = processor.processed_data['sale_report']
        st.dataframe(df.head(100), use_container_width=True)

def show_product_performance(analyzer: RetailAnalyzer):
    """Display product performance analysis"""
    st.header("📦 Product Performance")
    
    products = analyzer.product_performance()
    
    if not products.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(products.head(10), x='Product', y='Total_Sales', 
                        title="Top 10 Products by Sales")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.pie(products, values='Total_Sales', names='Product', 
                        title="Sales Distribution by Product")
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Product Performance Table")
        st.dataframe(products, use_container_width=True)

def show_regional_analysis(analyzer: RetailAnalyzer):
    """Display regional analysis"""
    st.header("🌍 Regional Analysis")
    
    regional = analyzer.regional_analysis()
    
    if not regional.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(regional, x='Region', y='Total_Sales', 
                        title="Sales by Region")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.pie(regional, values='Total_Sales', names='Region', 
                        title="Regional Sales Distribution")
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Regional Performance Table")
        st.dataframe(regional, use_container_width=True)

def show_expense_analysis(analyzer: RetailAnalyzer):
    """Display expense analysis"""
    st.header("💸 Expense Analysis")
    
    expenses = analyzer.expense_analysis()
    
    if expenses:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Expenses", f"${expenses.get('total_expenses', 0):,.2f}")
        with col2:
            st.metric("Average Expense", f"${expenses.get('average_expense', 0):,.2f}")
        with col3:
            st.metric("Top Category", expenses.get('top_category', 'N/A'))
        
        if 'by_category' in expenses:
            expense_data = expenses['by_category']
            df_expenses = pd.DataFrame(list(expense_data.items()), columns=['Category', 'Amount'])
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig = px.bar(df_expenses, x='Category', y='Amount', 
                            title="Expenses by Category")
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                fig = px.pie(df_expenses, values='Amount', names='Category', 
                            title="Expense Distribution")
                st.plotly_chart(fig, use_container_width=True)

def show_international_sales(analyzer: RetailAnalyzer):
    """Display international sales analysis"""
    st.header("🌐 International Sales")
    
    international = analyzer.international_sales_analysis()
    
    if not international.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(international, x='Country', y='Total_Sales', 
                        title="Sales by Country")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.pie(international, values='Total_Sales', names='Country', 
                        title="International Sales Distribution")
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("International Sales Table")
        st.dataframe(international, use_container_width=True)

def show_amazon_performance(analyzer: RetailAnalyzer):
    """Display Amazon performance analysis"""
    st.header("🛒 Amazon Performance")
    
    amazon = analyzer.amazon_performance()
    
    if amazon:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Revenue", f"${amazon.get('total_revenue', 0):,.2f}")
        with col2:
            st.metric("Avg Order Value", f"${amazon.get('avg_order_value', 0):,.2f}")
        with col3:
            st.metric("Total Orders", amazon.get('total_orders', 0))
        with col4:
            st.metric("Total Units Sold", amazon.get('total_units_sold', 0))
        
        if 'fulfillment_breakdown' in amazon:
            fulfillment_data = amazon['fulfillment_breakdown']
            df_fulfillment = pd.DataFrame(list(fulfillment_data.items()), 
                                         columns=['Fulfillment', 'Revenue'])
            fig = px.bar(df_fulfillment, x='Fulfillment', y='Revenue', 
                        title="Revenue by Fulfillment Method")
            st.plotly_chart(fig, use_container_width=True)

def show_warehouse_analysis(analyzer: RetailAnalyzer):
    """Display warehouse analysis"""
    st.header("🏭 Warehouse Analysis")
    
    warehouses = analyzer.warehouse_efficiency()
    
    if not warehouses.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(warehouses, x='Warehouse', y='Efficiency_Score', 
                        title="Warehouse Efficiency Scores")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.scatter(warehouses, x='Storage_Cost', y='Efficiency_Score', 
                           size='Capacity', hover_data=['Warehouse'],
                           title="Cost vs Efficiency Analysis")
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Warehouse Comparison Table")
        st.dataframe(warehouses, use_container_width=True)

if __name__ == "__main__":
    main()
