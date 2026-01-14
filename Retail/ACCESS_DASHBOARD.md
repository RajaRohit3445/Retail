# Accessing the Interactive Dashboard

The Streamlit dashboard is starting up! Here's how to access it:

## 🌐 Access the Dashboard

1. **Wait a few seconds** for Streamlit to start (usually 5-10 seconds)

2. **Open your web browser** and navigate to:
   ```
   http://localhost:8501
   ```

3. If the browser doesn't open automatically, you can:
   - Click the URL that appears in the terminal
   - Or manually type `http://localhost:8501` in your browser

## 📊 Dashboard Features

The interactive dashboard includes:

### **Overview Page**
- Executive summary with key metrics
- Sales trend charts
- Expense breakdown pie charts
- Key insights

### **Sales Analysis**
- Monthly sales trends
- Sales data tables
- Growth metrics

### **Product Performance**
- Top products by sales (bar charts)
- Sales distribution (pie charts)
- Detailed product tables

### **Regional Analysis**
- Sales by region (bar charts)
- Regional distribution (pie charts)
- Performance comparisons

### **Expense Analysis**
- Expense breakdown by category
- Total and average expenses
- Category-wise visualizations

### **International Sales**
- Sales by country
- Country-wise performance
- International market insights

### **Amazon Performance**
- Revenue metrics
- Order statistics
- Fulfillment method breakdown

### **Warehouse Analysis**
- Efficiency scores
- Cost vs efficiency analysis
- Capacity comparisons

## 🛠️ Troubleshooting

If the dashboard doesn't load:

1. **Check if Streamlit is running:**
   ```bash
   python -m streamlit run dashboard.py
   ```

2. **Check if port 8501 is in use:**
   - Streamlit will automatically try port 8502, 8503, etc. if 8501 is busy
   - Check the terminal output for the actual URL

3. **Restart the dashboard:**
   - Press `Ctrl+C` in the terminal to stop
   - Run the command again

## 💡 Tips

- The dashboard updates automatically when you refresh the page
- Use the sidebar to navigate between different analysis pages
- All charts are interactive - hover over data points for details
- You can zoom, pan, and download charts

Enjoy exploring your retail analytics! 📈
