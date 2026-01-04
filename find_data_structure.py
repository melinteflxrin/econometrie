import pandas as pd
import numpy as np

data_files = {
    'Enterprise Birth Rate (Y)': r'data\bd_hgnace_r__custom_19538136_page_spreadsheet.xlsx',
    'High-Tech Employment (X1)': r'data\htec_emp_reg2$defaultview_page_spreadsheet.xlsx',
    'Internet Access (X4)': r'data\isoc_r_iacc_h$defaultview_page_spreadsheet.xlsx',
    'R&D Expenditure (X2)': r'data\tgs00042_page_spreadsheet.xlsx',
    'Tertiary Education (X3)': r'data\tgs00109_page_spreadsheet.xlsx'
}

print("=" * 80)
print("FINDING ACTUAL DATA IN EXCEL FILES")
print("=" * 80)

for name, file_path in data_files.items():
    print(f"\n{'=' * 80}")
    print(f"{name}")
    print(f"{'=' * 80}")
    
    df = pd.read_excel(file_path, sheet_name='Sheet 1', header=None)
    
    print(f"\nLooking for data structure...")
    print(f"Total rows: {len(df)}")
    
    # Display rows 0-30 to see the structure
    print(f"\nRows 0-30:")
    for i in range(min(31, len(df))):
        row_data = df.iloc[i].tolist()
        print(f"Row {i}: {row_data[:5]}")  # First 5 columns
    
    # Look for rows containing "GEO" or region codes
    for i in range(len(df)):
        row = df.iloc[i]
        row_str = ' '.join([str(x) for x in row if pd.notna(x)]).upper()
        if 'GEO' in row_str or 'NUTS' in row_str:
            print(f"\n*** Potential header row at index {i}: {row.tolist()}")
