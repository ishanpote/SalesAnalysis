import pandas as pd

def clean_superstore_data(file_path, output_path):
    print("--- Starting Superstore Transformation ---")
    
    # 1. Load data with correct encoding (Latin-1) to preserve special characters
    df = pd.read_csv(file_path, encoding='latin1')
    
    # 2. Convert Date columns from text/strings to proper datetime format
    # Using format='mixed' handles any shifting text date layouts safely
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='mixed', errors='coerce')
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='mixed', errors='coerce')
    print("✓ Successfully converted 'Order Date' and 'Ship Date' to datetime objects.")
    
    # 3. Ensure numerical metrics are parsed correctly as numbers
    df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
    df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')
    
    # Quantity must be a whole integer (you can't sell half an item)
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').fillna(0).astype(int)
    print("✓ Standardized numeric data types: Sales, Profit, Discount, and Quantity.")
    
    # 4. Feature Engineering: Inject Profit Margin to save time during visualization
    # We add a safety check (where Sales > 0) to avoid division-by-zero errors
    df['Profit Margin'] = df.apply(lambda row: row['Profit'] / row['Sales'] if row['Sales'] > 0 else 0, axis=1)
    print("✓ Calculated new business KPI: 'Profit Margin'.")
    
    # 5. Check for any missing values introduced by errors
    null_counts = df[['Order Date', 'Sales', 'Profit']].isnull().sum().sum()
    if null_counts > 0:
        print(f"⚠️ Warning: Found {null_counts} corrupted rows. Removing them to protect visualization accuracy...")
        df = df.dropna(subset=['Order Date', 'Sales', 'Profit'])
        
    # 6. Save the perfectly structured dataset
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"--- Transformation Complete! ---")
    print(f"Final Data Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Saved cleaned file to: '{output_path}'")

# Execute script
clean_superstore_data('Sample - Superstore.csv', 'Superstore_Sales_Cleaned.csv')