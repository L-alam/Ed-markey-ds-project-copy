import pandas as pd
import os

# Define file path
file_path = r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Just_MA_Data\FY22_FY23\CDS Funded Master File 11-2-2023.xlsx"

# Read the Excel file
if os.path.exists(file_path):
    # Load specific sheets in the Excel file
    sheets = pd.read_excel(file_path, sheet_name=["MA-FY22 CDS Funded - Delegation", "MA-FY23 Funded - Delegation Wid"])
    
    # Iterate over each sheet in the Excel file
    for sheet_name, df in sheets.items():
        print(f"Analyzing sheet: {sheet_name}")
        
        # Strip extra spaces from column names
        df.columns = df.columns.str.strip()
        
        # Skip sheets that don't have a 'City' column
        if 'City' not in df.columns:
            print(f"Sheet '{sheet_name}' does not have a 'City' column.")
            continue
        
        # Create an empty dictionary to store city counts
        city_counts = {}
        
        # Process 'City' column
        cities = df['City'].dropna().astype(str).str.strip().str.upper()
        
        # Count occurrences of each city
        for city in cities:
            if city != 'MA':
                if city in city_counts:
                    city_counts[city] += 1
                else:
                    city_counts[city] = 1
        
        # Create DataFrame from city_counts dictionary
        city_counts_df = pd.DataFrame(list(city_counts.items()), columns=['City', 'Count'])
        
        # Sort DataFrame by count in descending order
        city_counts_df = city_counts_df.sort_values(by='Count', ascending=False)
        
        # Define the output Excel file path for each sheet
        output_file_path = os.path.join(r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Basic_Analysis_Of_City_Count", f"{sheet_name}_city_counts.xlsx")
        
        # Save DataFrame to Excel file
        city_counts_df.to_excel(output_file_path, index=False)
        
        print(f"City counts for '{sheet_name}' saved to: {output_file_path}")
else:
    print(f"File not found: {file_path}")
