import pandas as pd
import os

# Define file paths
file_paths = [
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Just_MA_Data\FY24 Agriculture, Rural Development, Food and Drug Administration, and Related Agencies - CPF Table Updated 6.14.23(Just_MA).xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Just_MA_Data\FY24 Commerce Justice Science and Related Agencies - CPF Table Updated 10.31.23 (1)(Just_MA).xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Just_MA_Data\FY24 Homeland Security - CPF Table Updated 6.21.23 (1)(Just_MA).xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Just_MA_Data\FY24 Interior, Environment, and Related Agencies - CPF Table Updated 7.24.23(Just_MA).xlsx",
    r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Just_MA_Data\FY24 Transportation, Housing and Urban Development, and Related Agencies - CPF Table Updated 7.21.23(Just_MA).xlsx"
]

# Create an empty dictionary to store city counts
city_counts = {}

# Iterate through each file
for file_path in file_paths:
    if os.path.exists(file_path):
        df = pd.read_excel(file_path)
        if 'Location' in df.columns:
            locations = df['Location'].dropna().astype(str).str.strip().str.upper()
            # Count occurrences of each city
            for location in locations:
                if location != 'MA':
                    if location in city_counts:
                        city_counts[location] += 1
                    else:
                        city_counts[location] = 1
    else:
        print(f"File not found: {file_path}")

# Create DataFrame from city_counts dictionary
city_counts_df = pd.DataFrame(list(city_counts.items()), columns=['City', 'Count'])

# Sort DataFrame by count in descending order
city_counts_df = city_counts_df.sort_values(by='Count', ascending=False)

output_file_path = r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\Basic_Analysis_Of_City_Count\city_counts.xlsx"

city_counts_df.to_excel(output_file_path, index = False)

print(f"City counts saved to {output_file_path}")
