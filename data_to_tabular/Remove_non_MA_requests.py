import pandas as pd
import os

def filter_excel_files(file_paths):
    for file_path in file_paths:
        # Read Excel file
        df = pd.read_excel(file_path)
        
        # Check if "Location" column exists
        if "Location" in df.columns:
            # Filter rows where "Location" column contains "MA"
            df_filtered = df[df["Location"].str.contains("MA", na=False)]
            
            # Save filtered data back to Excel file
            output_path = file_path[:len(file_path)-5] + "(Just_MA).xlsx"
            df_filtered.to_excel(output_path, index=False)
            
            print(f"Filtered data saved to {output_path}")
        else:
            print(f"No 'Location' column found in {file_path}. Skipping...")

# List of Excel file paths
excel_files = [
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Agriculture, Rural Development, Food and Drug Administration, and Related Agencies - CPF Table Updated 6.14.23.xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Commerce Justice Science and Related Agencies - CPF Table Updated 10.31.23 (1).xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Homeland Security - CPF Table Updated 6.21.23 (1).xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Interior, Environment, and Related Agencies - CPF Table Updated 7.24.23.xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Transportation, Housing and Urban Development, and Related Agencies - CPF Table Updated 7.21.23.xlsx"
]

# Filter Excel files
filter_excel_files(excel_files)
