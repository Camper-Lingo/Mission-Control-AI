import os
from pypdf import PdfReader

def extract_pdf():
    pdf_path = r"C:\Users\João\OneDrive\Área de Trabalho\GS_vilao\Global_Solution_2026_Mission_Control_AI.pdf"
    txt_path = r"C:\Users\João\OneDrive\Área de Trabalho\GS_vilao\GS_instruction.txt"
    
    print(f"Reading from {pdf_path}...")
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"Total pages: {total_pages}")
    
    full_text = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        full_text.append(f"--- PAGE {i+1} ---")
        full_text.append(text if text else "[No text found on page]")
    
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(full_text))
    
    print(f"Successfully extracted text to {txt_path}")

if __name__ == "__main__":
    extract_pdf()
