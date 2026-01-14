# Retail Analytics Dashboard

A comprehensive retail analytics system for analyzing sales, expenses, product performance, and warehouse efficiency.

## Features

- 📊 **Multi-source Data Processing**: Handles various CSV files including:
  - Sale Reports
  - International Sales Reports
  - Expense Reports
  - Amazon Sales Reports
  - P&L Reports
  - Monthly Sales Data
  - Warehouse Comparison Data

- 📈 **Advanced Analytics**:
  - Sales trend analysis
  - Product performance metrics
  - Regional sales analysis
  - Expense categorization and analysis
  - Profitability calculations
  - International sales insights
  - Amazon marketplace performance
  - Warehouse efficiency comparison

- 🎨 **Interactive Dashboard**: Streamlit-based web dashboard with:
  - Executive summary with key metrics
  - Interactive charts and visualizations
  - Multi-page navigation
  - Real-time data analysis

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

Run the analysis from command line:
```bash
python main.py
```

With custom data directory:
```bash
python main.py --data-dir "Sales Dataset"
```

### Interactive Dashboard

Launch the Streamlit dashboard:
```bash
streamlit run dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`

### Python API

Use the modules programmatically:
```python
from data_processor import RetailDataProcessor
from retail_analyzer import RetailAnalyzer

# Process data
processor = RetailDataProcessor(data_dir="Sales Dataset")
processor.process_all()

# Analyze
analyzer = RetailAnalyzer(processor)
insights = analyzer.generate_insights()
```

## Project Structure

```
Retail/
├── Sales Dataset/          # CSV data files (create this directory)
│   ├── Sale Report.csv
│   ├── International sale Report.csv
│   ├── Expense IIGF.csv
│   ├── Amazon Sale Report.csv
│   ├── P  L March 2021.csv
│   ├── May-2022.csv
│   └── Cloud Warehouse Compersion Chart.csv
├── data_processor.py      # Data loading and processing
├── retail_analyzer.py     # Analytics engine
├── dashboard.py           # Streamlit dashboard
├── main.py               # CLI entry point
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Data Format

The system expects CSV files in the `Sales Dataset` directory. If files are missing, the system will generate sample data for demonstration purposes.

### Expected CSV Columns:

**Sale Report.csv:**
- Date, Product, Quantity, Unit_Price, Total_Sales, Region

**International sale Report.csv:**
- Date, Country, Product, Quantity, Sales_Amount, Currency

**Expense IIGF.csv:**
- Date, Category, Amount, Department, Description

**Amazon Sale Report.csv:**
- Date, ASIN, Product_Name, Units_Sold, Revenue, Fulfillment

**P  L March 2021.csv:**
- Category, Amount, Month

**May-2022.csv:**
- Date, Daily_Sales, Orders, Customers

**Cloud Warehouse Compersion Chart.csv:**
- Warehouse, Storage_Cost, Efficiency_Score, Capacity, Location

## Dashboard Pages

1. **Overview**: Executive summary with key metrics and insights
2. **Sales Analysis**: Detailed sales trends and data
3. **Product Performance**: Product-level analytics
4. **Regional Analysis**: Sales by region
5. **Expense Analysis**: Expense breakdown and categorization
6. **International Sales**: Country-wise sales analysis
7. **Amazon Performance**: Amazon marketplace metrics
8. **Warehouse Analysis**: Warehouse efficiency comparison

## Key Metrics Calculated

- Total Sales
- Net Profit
- Profit Margin
- ROI (Return on Investment)
- Sales Growth Rate
- Average Order Value
- Product Performance Rankings
- Regional Sales Distribution
- Expense Categories Breakdown
- Warehouse Efficiency Scores

## Requirements

- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- dash
- streamlit

## Notes

- The system automatically handles missing CSV files by generating sample data
- Date columns are automatically detected and converted
- Column names are standardized (spaces replaced with underscores)
- The dashboard uses caching for better performance

## Troubleshooting

**Issue**: CSV files not found
- **Solution**: Create a `Sales Dataset` directory and place your CSV files there, or the system will use sample data

**Issue**: Encoding errors when reading CSV
- **Solution**: The system tries multiple encodings automatically (utf-8, latin-1, iso-8859-1, cp1252)

**Issue**: Dashboard not loading
- **Solution**: Ensure Streamlit is installed: `pip install streamlit`

## License

This project is provided as-is for retail analytics purposes.

## Author

Retail Analytics Team
