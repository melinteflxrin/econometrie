import pandas as pd
import numpy as np

# Dictionary mapping NUTS regions to their capital status
# 1 = contains national capital, 0 = does not contain capital
CAPITAL_REGIONS = {
    # Austria
    'AT13': 1,  # Wien (Vienna)
    # Belgium
    'BE10': 1,  # Région de Bruxelles-Capitale/Brussels Hoofdstedelijk Gewest (Brussels)
    # Bulgaria
    'BG41': 1,  # Yugozapaden (Sofia)
    # Croatia
    'HR05': 1,  # Grad Zagreb (Zagreb)
    # Cyprus
    'CY00': 1,  # Cyprus (Nicosia)
    # Czech Republic
    'CZ01': 1,  # Praha (Prague)
    # Denmark
    'DK01': 1,  # Hovedstaden (Copenhagen)
    # Estonia
    'EE00': 1,  # Estonia (Tallinn)
    # Finland
    'FI1B': 1,  # Helsinki-Uusimaa (Helsinki)
    # France
    'FR10': 1,  # Île de France (Paris)
    # Germany
    'DE30': 1,  # Berlin
    # Greece
    'EL30': 1,  # Attiki (Athens)
    # Hungary
    'HU11': 1,  # Budapest
    # Ireland
    'IE06': 1,  # Eastern and Midland (Dublin)
    # Italy
    'ITI4': 1,  # Lazio (Rome)
    # Latvia
    'LV00': 1,  # Latvia (Riga)
    # Lithuania
    'LT01': 1,  # Sostinės regionas (Vilnius)
    # Luxembourg
    'LU00': 1,  # Luxembourg
    # Malta
    'MT00': 1,  # Malta (Valletta)
    # Netherlands
    'NL32': 1,  # Noord-Holland (Amsterdam)
    # Poland
    'PL91': 1,  # Warszawski stołeczny (Warsaw)
    # Portugal
    'PT17': 1,  # Área Metropolitana de Lisboa (Lisbon)
    # Romania
    'RO32': 1,  # București - Ilfov (Bucharest)
    # Slovakia
    'SK01': 1,  # Bratislavský kraj (Bratislava)
    # Slovenia
    'SI04': 1,  # Osrednjeslovenska (Ljubljana)
    # Spain
    'ES30': 1,  # Comunidad de Madrid (Madrid)
    # Sweden
    'SE11': 1,  # Stockholm
}

def load_eurostat_data(file_path, variable_name):
    """Load Eurostat data from Excel file."""
    print(f"\nLoading {variable_name}...")
    
    # Read the file
    df = pd.read_excel(file_path, sheet_name='Sheet 1', header=None)
    
    # Find the row with "GEO (Codes)"
    geo_row = None
    for i, row in df.iterrows():
        if pd.notna(row[0]) and 'GEO' in str(row[0]).upper():
            geo_row = i
            break
    
    if geo_row is None:
        raise ValueError(f"Could not find GEO row in {file_path}")
    
    # Find the TIME row (should be one row before GEO)
    time_row = geo_row - 1
    year = df.iloc[time_row, 1]
    
    print(f"  Year: {year}")
    print(f"  Data starts at row: {geo_row + 1}")
    
    # Extract data starting from after the GEO row
    data_start = geo_row + 1
    data = df.iloc[data_start:, :2].copy()
    data.columns = ['NUTS_Code', variable_name]
    
    # Clean the data
    # Remove rows with missing NUTS codes
    data = data[data['NUTS_Code'].notna()]
    
    # Replace ':' (Eurostat's symbol for missing data) with NaN
    data[variable_name] = data[variable_name].replace(':', np.nan)
    
    # Convert to numeric, handling any 'u' (unreliable) flags
    data[variable_name] = pd.to_numeric(data[variable_name], errors='coerce')
    
    # Keep only NUTS 2 regions (codes with length 4, e.g., BE10, FR10)
    data = data[data['NUTS_Code'].str.len() == 4]
    
    print(f"  Rows loaded: {len(data)}")
    print(f"  Non-null values: {data[variable_name].notna().sum()}")
    print(f"  Missing values: {data[variable_name].isna().sum()}")
    
    return data

print("=" * 80)
print("ECONOMETRICS PROJECT - DATA CLEANING AND MERGING")
print("=" * 80)

# Load all datasets
print("\n" + "=" * 80)
print("STEP 1: Loading all datasets")
print("=" * 80)

birth_rate = load_eurostat_data(
    r'data\bd_hgnace_r__custom_19538136_page_spreadsheet.xlsx',
    'Enterprise_Birth_Rate'
)

hightech_emp = load_eurostat_data(
    r'data\htec_emp_reg2$defaultview_page_spreadsheet.xlsx',
    'HighTech_Employment'
)

rd_expenditure = load_eurostat_data(
    r'data\tgs00042_page_spreadsheet.xlsx',
    'RD_Expenditure'
)

tertiary_edu = load_eurostat_data(
    r'data\tgs00109_page_spreadsheet.xlsx',
    'Tertiary_Education'
)

internet_access = load_eurostat_data(
    r'data\isoc_r_iacc_h$defaultview_page_spreadsheet.xlsx',
    'Internet_Access'
)

print("\n" + "=" * 80)
print("STEP 2: Merging all datasets")
print("=" * 80)

# Start with birth rate (dependent variable)
merged = birth_rate.copy()
print(f"Starting with Enterprise Birth Rate: {len(merged)} regions")

# Merge all independent variables
merged = merged.merge(hightech_emp, on='NUTS_Code', how='outer')
print(f"After merging High-Tech Employment: {len(merged)} regions")

merged = merged.merge(rd_expenditure, on='NUTS_Code', how='outer')
print(f"After merging R&D Expenditure: {len(merged)} regions")

merged = merged.merge(tertiary_edu, on='NUTS_Code', how='outer')
print(f"After merging Tertiary Education: {len(merged)} regions")

merged = merged.merge(internet_access, on='NUTS_Code', how='outer')
print(f"After merging Internet Access: {len(merged)} regions")

print("\n" + "=" * 80)
print("STEP 3: Creating Dummy Variable for Capital Regions")
print("=" * 80)

# Create dummy variable
merged['Capital_Region'] = merged['NUTS_Code'].map(CAPITAL_REGIONS).fillna(0).astype(int)

capital_count = merged['Capital_Region'].sum()
print(f"Capital regions identified: {capital_count}")
print(f"Non-capital regions: {len(merged) - capital_count}")

# Show which regions are capitals
capitals = merged[merged['Capital_Region'] == 1]['NUTS_Code'].tolist()
print(f"\nCapital regions in dataset: {capitals}")

print("\n" + "=" * 80)
print("STEP 4: Data Quality Check (BEFORE cleaning)")
print("=" * 80)

print(f"\nTotal regions: {len(merged)}")
print(f"\nMissing values per variable:")
for col in merged.columns:
    if col != 'NUTS_Code':
        missing = merged[col].isna().sum()
        pct = (missing / len(merged)) * 100
        print(f"  {col}: {missing} ({pct:.1f}%)")

print("\n" + "=" * 80)
print("STEP 5: Cleaning Data - Removing rows with missing values")
print("=" * 80)

# Remove rows with any missing values in the variables
before_count = len(merged)
merged_clean = merged.dropna()
after_count = len(merged_clean)
removed = before_count - after_count

print(f"Rows before cleaning: {before_count}")
print(f"Rows after cleaning: {after_count}")
print(f"Rows removed: {removed}")

# Verify no missing values
print(f"\nVerifying clean dataset:")
print(f"Missing values per variable:")
for col in merged_clean.columns:
    missing = merged_clean[col].isna().sum()
    print(f"  {col}: {missing}")

print("\n" + "=" * 80)
print("STEP 6: Descriptive Statistics")
print("=" * 80)

# Calculate descriptive statistics
desc_stats = merged_clean.describe()
print("\nDescriptive Statistics:")
print(desc_stats)

# Additional statistics
print("\nMean values:")
for col in merged_clean.columns:
    if col not in ['NUTS_Code', 'Capital_Region']:
        print(f"  {col}: {merged_clean[col].mean():.2f}")

print("\nMedian values:")
for col in merged_clean.columns:
    if col not in ['NUTS_Code', 'Capital_Region']:
        print(f"  {col}: {merged_clean[col].median():.2f}")

print("\n" + "=" * 80)
print("STEP 7: Saving the cleaned dataset")
print("=" * 80)

# Reorder columns for clarity
final_columns = [
    'NUTS_Code',
    'Enterprise_Birth_Rate',
    'HighTech_Employment',
    'RD_Expenditure',
    'Tertiary_Education',
    'Internet_Access',
    'Capital_Region'
]

merged_clean = merged_clean[final_columns]

# Save to Excel
output_file = r'data\cleaned_dataset_2023.xlsx'
merged_clean.to_excel(output_file, index=False)
print(f"\n✓ Cleaned dataset saved to: {output_file}")
print(f"  Total observations: {len(merged_clean)}")
print(f"  Total variables: {len(merged_clean.columns)}")

# Also save to CSV for easier use in R
output_csv = r'data\cleaned_dataset_2023.csv'
merged_clean.to_csv(output_csv, index=False)
print(f"✓ CSV version saved to: {output_csv}")

print("\n" + "=" * 80)
print("STEP 8: Final Dataset Preview")
print("=" * 80)

print("\nFirst 10 rows:")
print(merged_clean.head(10))

print("\nLast 10 rows:")
print(merged_clean.tail(10))

print("\n" + "=" * 80)
print("DATA CLEANING COMPLETE!")
print("=" * 80)
print(f"\n✓ Your dataset is ready for analysis in R Studio")
print(f"✓ Total regions (observations): {len(merged_clean)}")
print(f"✓ All variables have complete data (no missing values)")
print(f"✓ Capital dummy variable created")
print(f"\nFiles created:")
print(f"  1. {output_file}")
print(f"  2. {output_csv}")
