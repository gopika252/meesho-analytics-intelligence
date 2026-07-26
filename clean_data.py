import pandas as pd
import numpy as np

def clean_meesho_data(file_path):
    # 1. Load data
    df = pd.read_csv(file_path)
    print("Original Rows:", len(df))

    # 2. Impute Missing Categories based on Product Name
    product_category_map = {
        'Kurti': 'Fashion',
        'Bluetooth Speaker': 'Electronics',
        'Earbuds': 'Electronics',
        'Face Wash': 'Beauty',
        'Mixer': 'Home & Kitchen',
        'Rice 5kg': 'Grocery'
    }
    df['category'] = df['category'].fillna(df['product'].map(product_category_map))

    # 3. Handle Missing Prices (Fill with median price for that specific product)
    df['price'] = df.groupby('product')['price'].transform(lambda x: x.fillna(x.median()))

    # 4. Standardize Payment Modes
    df['payment_mode'] = df['payment_mode'].replace({'Card': 'Credit Card'})

    # 5. Feature Engineering
    df['discounted_price'] = df['price'] * (1 - df['discount'] / 100)
    df['total_order_value'] = df['quantity'] * df['discounted_price']

    # Price Band Buckets
    bins = [0, 300, 700, 1500, np.inf]
    labels = ['< ₹300 (Budget)', '₹300–700 (Mid-Range)', '₹700–1500 (Premium)', '> ₹1500 (High Value)']
    df['price_band'] = pd.cut(df['price'], bins=bins, labels=labels)

    # 6. Save Cleaned Dataset
    df.to_csv('cleaned_meesho_sales.csv', index=False)
    print("✅ Cleaning complete! File saved as 'cleaned_meesho_sales.csv'.")

if __name__ == "__main__":
    clean_meesho_data('meesho_sales.csv')