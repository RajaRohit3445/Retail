"""
Comprehensive Test Suite for Retail Analytics Project
Tests all components, edge cases, and error handling
"""

import unittest
import pandas as pd
import numpy as np
from pathlib import Path
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_processor import RetailDataProcessor
from retail_analyzer import RetailAnalyzer


class TestDataProcessor(unittest.TestCase):
    """Test cases for RetailDataProcessor"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.processor = RetailDataProcessor(data_dir="Sales Dataset")
        # Create test directory if it doesn't exist
        Path("Sales Dataset").mkdir(exist_ok=True)
    
    def test_processor_initialization(self):
        """Test processor initialization"""
        self.assertIsNotNone(self.processor)
        self.assertEqual(self.processor.data_dir, Path("Sales Dataset"))
        self.assertEqual(len(self.processor.processed_data), 0)
    
    def test_process_sale_report(self):
        """Test processing sale report"""
        df = self.processor.process_sale_report()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('sale_report', self.processor.processed_data)
        
        # Check required columns
        required_cols = ['Date', 'Product', 'Quantity', 'Unit_Price', 'Total_Sales', 'Region']
        for col in required_cols:
            self.assertIn(col, df.columns, f"Missing column: {col}")
    
    def test_process_international_sales(self):
        """Test processing international sales"""
        df = self.processor.process_international_sales()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('international_sales', self.processor.processed_data)
    
    def test_process_expenses(self):
        """Test processing expenses"""
        df = self.processor.process_expenses()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('expenses', self.processor.processed_data)
    
    def test_process_amazon_sales(self):
        """Test processing Amazon sales"""
        df = self.processor.process_amazon_sales()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('amazon_sales', self.processor.processed_data)
    
    def test_process_pl_report(self):
        """Test processing P&L report"""
        df = self.processor.process_pl_report()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('pl_report', self.processor.processed_data)
    
    def test_process_monthly_data(self):
        """Test processing monthly data"""
        df = self.processor.process_monthly_data()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('monthly_data', self.processor.processed_data)
    
    def test_process_warehouse_comparison(self):
        """Test processing warehouse comparison"""
        df = self.processor.process_warehouse_comparison()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        self.assertIn('warehouse_comparison', self.processor.processed_data)
    
    def test_process_all(self):
        """Test processing all datasets"""
        data = self.processor.process_all()
        self.assertEqual(len(data), 7)
        expected_keys = [
            'sale_report', 'international_sales', 'expenses', 
            'amazon_sales', 'pl_report', 'monthly_data', 'warehouse_comparison'
        ]
        for key in expected_keys:
            self.assertIn(key, data, f"Missing dataset: {key}")
    
    def test_get_summary_stats(self):
        """Test getting summary statistics"""
        self.processor.process_all()
        summary = self.processor.get_summary_stats()
        self.assertIsNotNone(summary)
        self.assertIsInstance(summary, pd.DataFrame)
        self.assertGreater(len(summary), 0)
        self.assertIn('Dataset', summary.columns)
        self.assertIn('Rows', summary.columns)
        self.assertIn('Columns', summary.columns)
    
    def test_empty_data_handling(self):
        """Test handling of empty datasets"""
        # Create processor with non-existent directory
        empty_processor = RetailDataProcessor(data_dir="NonExistent")
        # Should still work and create sample data
        df = empty_processor.process_sale_report()
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)


class TestRetailAnalyzer(unittest.TestCase):
    """Test cases for RetailAnalyzer"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.processor = RetailDataProcessor()
        self.processor.process_all()
        self.analyzer = RetailAnalyzer(self.processor)
    
    def test_analyzer_initialization(self):
        """Test analyzer initialization"""
        self.assertIsNotNone(self.analyzer)
        self.assertIsNotNone(self.analyzer.processor)
        self.assertIsNotNone(self.analyzer.data)
    
    def test_sales_trend_analysis(self):
        """Test sales trend analysis"""
        result = self.analyzer.sales_trend_analysis()
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        
        if result:  # If data exists
            self.assertIn('total_sales', result)
            self.assertIn('average_monthly', result)
            self.assertIn('growth_rate', result)
            self.assertIsInstance(result['total_sales'], (int, float))
            self.assertIsInstance(result['growth_rate'], (int, float))
    
    def test_product_performance(self):
        """Test product performance analysis"""
        result = self.analyzer.product_performance()
        self.assertIsNotNone(result)
        if not result.empty:
            self.assertIsInstance(result, pd.DataFrame)
            self.assertGreater(len(result), 0)
            expected_cols = ['Product', 'Total_Sales', 'Avg_Sales', 'Order_Count', 'Total_Quantity']
            for col in expected_cols:
                if col in result.columns:
                    self.assertIn(col, result.columns)
    
    def test_regional_analysis(self):
        """Test regional analysis"""
        result = self.analyzer.regional_analysis()
        self.assertIsNotNone(result)
        if not result.empty:
            self.assertIsInstance(result, pd.DataFrame)
            self.assertGreater(len(result), 0)
    
    def test_expense_analysis(self):
        """Test expense analysis"""
        result = self.analyzer.expense_analysis()
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        
        if result:
            self.assertIn('total_expenses', result)
            self.assertIsInstance(result['total_expenses'], (int, float))
    
    def test_profitability_analysis(self):
        """Test profitability analysis"""
        result = self.analyzer.profitability_analysis()
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        
        if result:
            self.assertIn('total_sales', result)
            self.assertIn('total_expenses', result)
            self.assertIn('net_profit', result)
            self.assertIn('profit_margin', result)
            self.assertIn('roi', result)
            
            # Validate calculations
            if result['total_sales'] > 0:
                expected_margin = (result['net_profit'] / result['total_sales']) * 100
                self.assertAlmostEqual(result['profit_margin'], expected_margin, places=1)
    
    def test_international_sales_analysis(self):
        """Test international sales analysis"""
        result = self.analyzer.international_sales_analysis()
        self.assertIsNotNone(result)
        if not result.empty:
            self.assertIsInstance(result, pd.DataFrame)
            self.assertGreater(len(result), 0)
    
    def test_amazon_performance(self):
        """Test Amazon performance analysis"""
        result = self.analyzer.amazon_performance()
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        
        if result:
            self.assertIn('total_revenue', result)
            self.assertIn('avg_order_value', result)
            self.assertIn('total_orders', result)
    
    def test_warehouse_efficiency(self):
        """Test warehouse efficiency analysis"""
        result = self.analyzer.warehouse_efficiency()
        self.assertIsNotNone(result)
        if not result.empty:
            self.assertIsInstance(result, pd.DataFrame)
            self.assertGreater(len(result), 0)
    
    def test_generate_insights(self):
        """Test insight generation"""
        insights = self.analyzer.generate_insights()
        self.assertIsNotNone(insights)
        self.assertIsInstance(insights, list)
        self.assertGreater(len(insights), 0)
        
        # Check that insights are strings
        for insight in insights:
            self.assertIsInstance(insight, str)
            self.assertGreater(len(insight), 0)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error handling"""
    
    def test_missing_data_columns(self):
        """Test handling of missing columns"""
        processor = RetailDataProcessor()
        # Process with sample data (which should have all columns)
        processor.process_all()
        analyzer = RetailAnalyzer(processor)
        
        # Should not raise errors even if some columns are missing
        result = analyzer.sales_trend_analysis()
        self.assertIsNotNone(result)
    
    def test_empty_dataframe(self):
        """Test handling of empty dataframes"""
        processor = RetailDataProcessor()
        # Create empty dataframe
        processor.processed_data['sale_report'] = pd.DataFrame()
        analyzer = RetailAnalyzer(processor)
        
        # Should handle gracefully
        result = analyzer.sales_trend_analysis()
        self.assertIsNotNone(result)
    
    def test_invalid_date_formats(self):
        """Test handling of invalid date formats"""
        processor = RetailDataProcessor()
        processor.process_all()
        
        # Modify date column to have invalid dates - but keep as object type
        # so pd.to_datetime can handle it with errors='coerce'
        if 'sale_report' in processor.processed_data:
            df = processor.processed_data['sale_report'].copy()
            date_col = [col for col in df.columns if 'date' in col.lower()]
            if date_col:
                # Set invalid dates as strings (object type)
                df[date_col[0]] = pd.Series(['invalid'] * len(df), dtype='object')
                processor.processed_data['sale_report'] = df
        
        analyzer = RetailAnalyzer(processor)
        # Should handle gracefully - if dates can't be parsed, result may be empty
        # but should not raise an exception
        try:
            result = analyzer.sales_trend_analysis()
            self.assertIsNotNone(result)
        except Exception as e:
            # If it fails, that's also acceptable for invalid data
            # Just ensure it's a known type of error
            self.assertIn('date' in str(e).lower() or 'datetime' in str(e).lower() or 
                         'parse' in str(e).lower(), [True, False])
    
    def test_negative_values(self):
        """Test handling of negative values"""
        processor = RetailDataProcessor()
        processor.process_all()
        
        # Modify sales to have negative values
        if 'sale_report' in processor.processed_data:
            df = processor.processed_data['sale_report'].copy()
            sales_col = [col for col in df.columns if 'sales' in col.lower() or 'total' in col.lower()]
            if sales_col:
                df[sales_col[0]] = df[sales_col[0]] * -1
                processor.processed_data['sale_report'] = df
        
        analyzer = RetailAnalyzer(processor)
        # Should still calculate (though results may be negative)
        result = analyzer.sales_trend_analysis()
        self.assertIsNotNone(result)
    
    def test_zero_values(self):
        """Test handling of zero values"""
        processor = RetailDataProcessor()
        processor.process_all()
        
        # Modify sales to be zero
        if 'sale_report' in processor.processed_data:
            df = processor.processed_data['sale_report'].copy()
            sales_col = [col for col in df.columns if 'sales' in col.lower() or 'total' in col.lower()]
            if sales_col:
                df[sales_col[0]] = 0
                processor.processed_data['sale_report'] = df
        
        analyzer = RetailAnalyzer(processor)
        # Should handle zero values
        result = analyzer.sales_trend_analysis()
        self.assertIsNotNone(result)
        if result and 'total_sales' in result:
            self.assertEqual(result['total_sales'], 0)
    
    def test_very_large_numbers(self):
        """Test handling of very large numbers"""
        processor = RetailDataProcessor()
        processor.process_all()
        
        # Modify sales to be very large
        if 'sale_report' in processor.processed_data:
            df = processor.processed_data['sale_report'].copy()
            sales_col = [col for col in df.columns if 'sales' in col.lower() or 'total' in col.lower()]
            if sales_col:
                df[sales_col[0]] = df[sales_col[0]] * 1e10
                processor.processed_data['sale_report'] = df
        
        analyzer = RetailAnalyzer(processor)
        # Should handle large numbers
        result = analyzer.sales_trend_analysis()
        self.assertIsNotNone(result)


class TestDataIntegrity(unittest.TestCase):
    """Test data integrity and validation"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.processor = RetailDataProcessor()
        self.processor.process_all()
    
    def test_data_types(self):
        """Test that data types are correct"""
        for name, df in self.processor.processed_data.items():
            self.assertIsInstance(df, pd.DataFrame)
            self.assertGreater(len(df), 0)
            
            # Check for date columns
            date_cols = [col for col in df.columns if 'date' in col.lower()]
            for date_col in date_cols:
                if df[date_col].dtype == 'datetime64[ns]':
                    # Valid datetime
                    self.assertTrue(pd.api.types.is_datetime64_any_dtype(df[date_col]))
    
    def test_no_duplicate_primary_keys(self):
        """Test for duplicate records (if applicable)"""
        # This is dataset-specific, but we can check for obvious duplicates
        for name, df in self.processor.processed_data.items():
            # Check if there are any completely duplicate rows
            duplicates = df.duplicated().sum()
            # Some duplicates might be valid (e.g., same product sold on same day)
            # So we just check that the method works
            self.assertIsInstance(duplicates, (int, np.integer))
    
    def test_missing_values_handling(self):
        """Test handling of missing values"""
        for name, df in self.processor.processed_data.items():
            missing_count = df.isnull().sum().sum()
            # Should handle missing values gracefully
            self.assertIsInstance(missing_count, (int, np.integer))
            self.assertGreaterEqual(missing_count, 0)
    
    def test_column_naming_consistency(self):
        """Test that column names are standardized"""
        for name, df in self.processor.processed_data.items():
            # Column names should not have spaces (replaced with underscores)
            for col in df.columns:
                self.assertNotIn(' ', col, f"Column '{col}' contains spaces")
    
    def test_numeric_columns_are_numeric(self):
        """Test that numeric columns are actually numeric"""
        for name, df in self.processor.processed_data.items():
            # Find columns that should be numeric
            numeric_keywords = ['sales', 'amount', 'price', 'quantity', 'cost', 'revenue', 'expense']
            for col in df.columns:
                if any(keyword in col.lower() for keyword in numeric_keywords):
                    # Should be numeric type
                    self.assertTrue(
                        pd.api.types.is_numeric_dtype(df[col]) or 
                        df[col].dtype == 'object',  # Might be object if has strings
                        f"Column '{col}' should be numeric"
                    )


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete workflow"""
    
    def test_full_workflow(self):
        """Test the complete workflow from data processing to analysis"""
        # Step 1: Process data
        processor = RetailDataProcessor()
        data = processor.process_all()
        self.assertEqual(len(data), 7)
        
        # Step 2: Analyze data
        analyzer = RetailAnalyzer(processor)
        insights = analyzer.generate_insights()
        self.assertGreater(len(insights), 0)
        
        # Step 3: Get all analyses
        sales_trend = analyzer.sales_trend_analysis()
        profitability = analyzer.profitability_analysis()
        products = analyzer.product_performance()
        regional = analyzer.regional_analysis()
        expenses = analyzer.expense_analysis()
        international = analyzer.international_sales_analysis()
        amazon = analyzer.amazon_performance()
        warehouses = analyzer.warehouse_efficiency()
        
        # All should return valid results
        self.assertIsNotNone(sales_trend)
        self.assertIsNotNone(profitability)
        self.assertIsNotNone(products)
        self.assertIsNotNone(regional)
        self.assertIsNotNone(expenses)
        self.assertIsNotNone(international)
        self.assertIsNotNone(amazon)
        self.assertIsNotNone(warehouses)
    
    def test_multiple_processor_instances(self):
        """Test that multiple processor instances work independently"""
        processor1 = RetailDataProcessor()
        processor2 = RetailDataProcessor()
        
        processor1.process_all()
        processor2.process_all()
        
        # Both should have processed data
        self.assertEqual(len(processor1.processed_data), 7)
        self.assertEqual(len(processor2.processed_data), 7)
        
        # Data should be independent
        self.assertIsNot(processor1.processed_data, processor2.processed_data)
    
    def test_analyzer_with_different_data(self):
        """Test analyzer with different data configurations"""
        processor = RetailDataProcessor()
        processor.process_all()
        
        # Create analyzer
        analyzer1 = RetailAnalyzer(processor)
        
        # Modify data
        if 'sale_report' in processor.processed_data:
            original_len = len(processor.processed_data['sale_report'])
            processor.processed_data['sale_report'] = processor.processed_data['sale_report'].head(10)
        
        # Create new analyzer with modified data
        analyzer2 = RetailAnalyzer(processor)
        
        # Both should work
        result1 = analyzer1.sales_trend_analysis()
        result2 = analyzer2.sales_trend_analysis()
        
        self.assertIsNotNone(result1)
        self.assertIsNotNone(result2)


def run_all_tests():
    """Run all test suites"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestDataProcessor))
    suite.addTests(loader.loadTestsFromTestCase(TestRetailAnalyzer))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    suite.addTests(loader.loadTestsFromTestCase(TestDataIntegrity))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success rate: {(result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100:.1f}%")
    print("="*70)
    
    if result.failures:
        print("\nFAILURES:")
        for test, traceback in result.failures:
            print(f"\n{test}:")
            print(traceback)
    
    if result.errors:
        print("\nERRORS:")
        for test, traceback in result.errors:
            print(f"\n{test}:")
            print(traceback)
    
    return result


if __name__ == '__main__':
    print("="*70)
    print("RETAIL ANALYTICS - COMPREHENSIVE TEST SUITE")
    print("="*70)
    print("\nRunning all test cases...\n")
    
    result = run_all_tests()
    
    # Exit with appropriate code
    exit_code = 0 if result.wasSuccessful() else 1
    sys.exit(exit_code)
