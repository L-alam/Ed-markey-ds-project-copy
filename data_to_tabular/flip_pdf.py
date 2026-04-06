import PyPDF2

# Input PDF path
pdf_path = r"C:\Users\Owner\OneDrive\Desktop\Markey_Project\FY24 Transportation, Housing and Urban Development, and Related Agencies - CPF Table Updated 7.21.23.pdf"

# Function to rotate each page clockwise once and save to the same path
def rotate_pdf_clockwise_once_and_save(input_path):
    output_path = input_path  # Save to the same path
    with open(input_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        writer = PyPDF2.PdfWriter()

        for page_number in range(len(reader.pages)):
            page = reader.pages[page_number]
            page.rotate(90)  # Rotate clockwise by 90 degrees
            writer.add_page(page)

        with open(output_path, "wb") as output_file:
            writer.write(output_file)

# Rotate each page of the input PDF clockwise once and save to the same path
rotate_pdf_clockwise_once_and_save(pdf_path)
print("Done")