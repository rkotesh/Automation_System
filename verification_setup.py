import os
from reportlab.pdfgen import canvas
import docx
import openpyxl

def create_inputs():
    input_dir = "input_documents"
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)

    # 1. HR Resume (TXT)
    with open(os.path.join(input_dir, "candidate_resume.txt"), "w") as f:
        f.write("Candidate Resume\nName: Ram\nObjective: seeking a Hiring opportunity.\nExperience: 5 years.\nExpected Salary: $120,000\nInterview availability: 2025-02-15")

    # 2. Finance Invoice (Excel)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Invoice #", "Date", "Amount", "Description"])
    ws.append(["INV-001", "2025-01-10", "500 USD", "Consulting Payment"])
    ws.append(["INV-002", "2025-01-12", "150.50 EUR", "Tax Deduction"])
    wb.save(os.path.join(input_dir, "monthly_invoice.xlsx"))

    # 3. Legal Contract (Docx)
    doc = docx.Document()
    doc.add_heading('Non-Disclosure Agreement', 0)
    doc.add_paragraph('This Contract is made on 2025-03-01 between Company A and Company B.')
    doc.add_paragraph('Terms and compliance are strictly enforced.')
    doc.save(os.path.join(input_dir, "vendor_contract.docx"))

    # 4. Operations Schedule (PDF)
    pdf_path = os.path.join(input_dir, "shipping_manifest.pdf")
    c = canvas.Canvas(pdf_path)
    c.drawString(100, 750, "Logistics & Supply Chain Manifest")
    c.drawString(100, 730, "Date: 2025-04-20")
    c.drawString(100, 710, "Inventory List: Widget A, Widget B")
    c.drawString(100, 690, "Shipping Schedule: Weekly")
    c.save()

    print("Dummy inputs created successfully.")

if __name__ == "__main__":
    create_inputs()
