import pandas as pd
import numpy as np

# Function to find where the actual data starts in Eurostat files
def find_data_start(file_path):
    df = pd.read_excel(file_path, header=None)
    for i in range(len(df)):
        row = df.iloc[i]
        # Look for a row that contains "geo" or region codes
        if any(str(cell).lower().strip() in ['geo', 'geo\\time'] for cell in row):
            return i
    return 0

# Read each file properly
data_files = {
    'Enterprise Birth Rate (Y)': r'data\bd_hgnace_r__custom_19538136_page_spreadsheet.xlsx',
    'High-Tech Employment (X1)': r'data\htec_emp_reg2$defaultview_page_spreadsheet.xlsx',
    'Internet Access (X4)': r'data\isoc_r_iacc_h$defaultview_page_spreadsheet.xlsx',
    'R&D Expenditure (X2)': r'data\tgs00042_page_spreadsheet.xlsx',
    'Tertiary Education (X3)': r'data\tgs00109_page_spreadsheet.xlsx'
}

datasets = {}

print("=" * 80)
print("EXAMINING EUROSTAT DATA FILES")
print("=" * 80)

for name, file_path in data_files.items():
    print(f"\n{'=' * 80}")
    print(f"{name}")
    print(f"{'=' * 80}")
    
    # Find where data starts
    header_row = find_data_start(file_path)
    
    # Read with proper header
    df = pd.read_excel(file_path, header=header_row)
    
    print(f"\nShape: {df.shape}")
    print(f"\nColumn names:")
    print(df.columns.tolist())
    print(f"\nFirst 10 rows:")
    print(df.head(10))
    print(f"\nLast 5 rows:")
    print(df.tail(5))
    
    # Check for 2023 data
    if '2023' in df.columns:
        print(f"\n2023 data available: YES")
        print(f"Non-null values in 2023: {df['2023'].notna().sum()}")
    else:
        print(f"\n2023 data available: NO")
        print(f"Available year columns: {[col for col in df.columns if str(col).isdigit()]}")
    
    datasets[name] = df

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
for name, df in datasets.items():
    print(f"\n{name}:")
    print(f"  - Rows: {len(df)}")
    print(f"  - Columns: {len(df.columns)}")
    if '2023' in df.columns:
        print(f"  - 2023 non-null values: {df['2023'].notna().sum()}")
