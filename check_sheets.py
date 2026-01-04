import pandas as pd

data_files = {
    'Enterprise Birth Rate (Y)': r'data\bd_hgnace_r__custom_19538136_page_spreadsheet.xlsx',
    'High-Tech Employment (X1)': r'data\htec_emp_reg2$defaultview_page_spreadsheet.xlsx',
    'Internet Access (X4)': r'data\isoc_r_iacc_h$defaultview_page_spreadsheet.xlsx',
    'R&D Expenditure (X2)': r'data\tgs00042_page_spreadsheet.xlsx',
    'Tertiary Education (X3)': r'data\tgs00109_page_spreadsheet.xlsx'
}

print("=" * 80)
print("CHECKING EXCEL FILE SHEETS")
print("=" * 80)

for name, file_path in data_files.items():
    print(f"\n{name}:")
    xl_file = pd.ExcelFile(file_path)
    print(f"  Sheet names: {xl_file.sheet_names}")
    
    # Try reading Sheet 1 if it exists
    if 'Sheet 1' in xl_file.sheet_names:
        df = pd.read_excel(file_path, sheet_name='Sheet 1')
        print(f"  Shape of 'Sheet 1': {df.shape}")
        print(f"  Columns: {df.columns.tolist()[:10]}")  # First 10 columns
        print(f"\n  First few rows:")
        print(df.head())
        
        # Check for 2023 column
        if '2023' in df.columns:
            print(f"\n  ✓ 2023 data found! Non-null count: {df['2023'].notna().sum()}")
