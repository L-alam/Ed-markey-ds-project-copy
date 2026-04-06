import pandas as pd
import tabula

# Input PDF path
pdf_paths = [r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Agriculture, Rural Development, Food and Drug Administration, and Related Agencies - CPF Table Updated 6.14.23.pdf",
             r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Commerce Justice Science and Related Agencies - CPF Table Updated 10.31.23 (1).pdf",
             r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Homeland Security - CPF Table Updated 6.21.23 (1).pdf",
             r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Interior, Environment, and Related Agencies - CPF Table Updated 7.24.23.pdf",
             r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Transportation, Housing and Urban Development, and Related Agencies - CPF Table Updated 7.21.23.pdf"]
output_paths = [pdf_path[:len(pdf_path)-4] + ".xlsx" for pdf_path in pdf_paths]

# Function to extract data from all pages
def extract_all_pages_data(pdf_path):
    all_rows = []
    num_pages = get_num_pages(pdf_path)
    for page_number in range(1, num_pages + 1):
        page_data = tabula.read_pdf(pdf_path, lattice=True, pages=page_number)
        if page_data:
            for table in page_data:
                all_rows.extend(table.values.tolist())
    return all_rows

# Determine the number of pages in the PDF
def get_num_pages(pdf_path):
    with open(pdf_path, 'rb') as file:
        return len(tabula.read_pdf(file, pages='all'))

# Extract data from all pages from all pdfs
for i in range(len(pdf_paths)):
    all_rows = extract_all_pages_data(pdf_paths[i])

    # Create DataFrame from combined rows
    combined_df = pd.DataFrame(all_rows)

    # Save combined data to Excel
    combined_df.to_excel(output_paths[i], index=False)
    print("Data extracted from all pages and saved successfully for " + pdf_paths[i])

#Once you are done converting the data to tables. Manually insert headers for the data as needed.
