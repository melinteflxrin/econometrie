import pandas as pd
from docx import Document
import os

# Read the project requirements document
doc_path = r"data\ProjectRequirementsEk2025.docx"
doc = Document(doc_path)

print("=" * 80)
print("PROJECT REQUIREMENTS DOCUMENT")
print("=" * 80)
for para in doc.paragraphs:
    if para.text.strip():
        print(para.text)
print("\n" * 2)

# List all Excel files
data_files = {
    'Enterprise Birth Rate (Y)': r'data\bd_hgnace_r__custom_19538136_page_spreadsheet.xlsx',
    'High-Tech Employment (X1)': r'data\htec_emp_reg2$defaultview_page_spreadsheet.xlsx',
    'Internet Access (X4)': r'data\isoc_r_iacc_h$defaultview_page_spreadsheet.xlsx',
    'R&D Expenditure (X2)': r'data\tgs00042_page_spreadsheet.xlsx',
    'Tertiary Education (X3)': r'data\tgs00109_page_spreadsheet.xlsx'
}

print("=" * 80)
print("EXAMINING DATA FILES")
print("=" * 80)

for name, file_path in data_files.items():
    print(f"\n{'=' * 80}")
    print(f"{name}")
    print(f"File: {file_path}")
    print(f"{'=' * 80}")
    
    # Read the Excel file
    df = pd.read_excel(file_path)
    
    print(f"\nShape: {df.shape} (rows, columns)")
    print(f"\nColumn names:")
    print(df.columns.tolist())
    print(f"\nFirst few rows:")
    print(df.head(10))
    print(f"\nData types:")
    print(df.dtypes)
    print(f"\nMissing values:")
    print(df.isnull().sum())
    print(f"\nUnique values in first column:")
    print(df.iloc[:, 0].unique()[:20] if len(df) > 0 else "No data")
