import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_summary_file(filename, content, output_dir):
    """
    Saves the summary content to a text file.
    """
    base_name = os.path.splitext(filename)[0]
    output_path = os.path.join(output_dir, f"{base_name}_summary.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    return output_path

def generate_category_file(filename, category, output_dir):
    """
    Saves the category to a text file.
    """
    base_name = os.path.splitext(filename)[0]
    output_path = os.path.join(output_dir, f"{base_name}_category.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(category)
    return output_path

def generate_pdf_report(data, output_dir):
    """
    Generates a PDF report using reportlab.
    data: dict containing document details (name, category, summary, keywords, dates, amounts, counts)
    """
    base_name = os.path.splitext(data['filename'])[0]
    output_path = os.path.join(output_dir, f"{base_name}_report.pdf")
    
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Document Processing Report")
    
    # Metadata
    c.setFont("Helvetica", 12)
    y = height - 80
    
    lines = [
        f"Document Name: {data['filename']}",
        f"Category: {data['category']}",
        f"Total Word Count: {data['word_count']}",
        f"Total Character Count: {data['char_count']}",
        f"Detected Dates: {', '.join(data['dates']) if data['dates'] else 'None'}",
        f"Detected Amounts: {', '.join(data['amounts']) if data['amounts'] else 'None'}",
        f"Extracted Keywords: {', '.join(data['keywords'])}"
    ]
    
    for line in lines:
        c.drawString(50, y, line)
        y -= 20
        
    y -= 10
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Summary:")
    y -= 20
    
    c.setFont("Helvetica", 10)
    summary_lines = data['summary'].split('\n')
    for line in summary_lines:
        # Simple text wrapping could be added here, but for now just printing lines
        # Reportlab doesn't wrap automatically with drawString
        # We'll just truncate or print as is for this basic implementation.
        # A better approach for wrapping is using TextObject or Paragraph within a Frame/Platypus.
        # For simplicity in this prompt, will stick to basic drawString but handle newlines.
        c.drawString(50, y, line)
        y -= 15
        
    c.save()
    return output_path
