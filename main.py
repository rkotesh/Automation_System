import os
import re
import logging
from utils.logger import setup_logger
from utils.file_reader import read_file
from utils.classifier import classify_document
from utils.report_generator import generate_summary_file, generate_category_file, generate_pdf_report

def extract_metadata(text):
    """
    Extracts dates, amounts, and keywords (simple matching) from text.
    """
    # Regex for dates (YYYY-MM-DD, DD/MM/YYYY, etc. - simplified)
    date_pattern = r'\b(?:\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}|\d{2}-\d{2}-\d{4})\b'
    dates = re.findall(date_pattern, text)
    
    # Regex for amounts ($1,000.00, 500 USD, etc.)
    amount_pattern = r'[\$\€\£]?\s?\d{1,3}(?:,\d{3})*(?:\.\d{2})?\s?(?:USD|EUR|GBP|IND)?'
    # Filter for things that look like actual amounts (at least contain a digit)
    potential_amounts = re.findall(amount_pattern, text)
    amounts = [a.strip() for a in potential_amounts if any(c.isdigit() for c in a)]
    
    # Define keywords again to extract them (reusing logic from classifier effectively)
    # In a real app, this should be shared config.
    categories = {
        "HR": ["resume", "interview", "hiring", "salary", "onboarding", "candidate", "human resources"],
        "Finance": ["invoice", "payment", "tax", "budget", "billing", "financial", "cost"],
        "Operations": ["logistics", "supply", "shipping", "inventory", "schedule", "warehouse", "delivery"],
        "Legal": ["contract", "agreement", "nda", "terms", "compliance", "lawsuit", "legal"]
    }
    
    found_keywords = set()
    text_lower = text.lower()
    for cat, kws in categories.items():
        for kw in kws:
            if kw in text_lower:
                found_keywords.add(kw)
                
    return dates, amounts, list(found_keywords)

def main():
    logger = setup_logger()
    logger.info("Starting Automation System")
    
    input_dir = "input_documents"
    output_base = "output"
    
    # Ensure input directory exists
    if not os.path.exists(input_dir):
        logger.error(f"Input directory '{input_dir}' not found.")
        return

    files = [f for f in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, f))]
    
    if not files:
        logger.warning("No files found in input_documents.")
        return

    for filename in files:
        filepath = os.path.join(input_dir, filename)
        logger.info(f"Processing file: {filename}")
        
        try:
            # 1. Read File
            content = read_file(filepath)
            if not content:
                logger.warning(f"File {filename} is empty or could not be read.")
                continue
                
            # 2. Categorize
            category = classify_document(content)
            logger.info(f"Classified {filename} as {category}")
            
            # 3. Extract Metadata
            dates, amounts, keywords = extract_metadata(content)
            word_count = len(content.split())
            char_count = len(content)
            
            # 4. Generate Summary (First 5 lines)
            summary_lines = content.split('\n')[:5]
            summary_text = "\n".join(summary_lines)
            
            # 5. Generate Outputs
            # Summary Text File
            generate_summary_file(filename, summary_text, os.path.join(output_base, "summaries"))
            
            # Category Text File
            generate_category_file(filename, category, os.path.join(output_base, "categories"))
            
            # PDF Report
            report_data = {
                'filename': filename,
                'category': category,
                'summary': summary_text,
                'keywords': keywords,
                'dates': dates,
                'amounts': amounts,
                'word_count': word_count,
                'char_count': char_count
            }
            generate_pdf_report(report_data, os.path.join(output_base, "reports"))
            
            logger.info(f"Successfully processed {filename}")
            
        except Exception as e:
            logger.error(f"Failed to process {filename}: {str(e)}", exc_info=True)

    logger.info("Automation System finished processing.")

if __name__ == "__main__":
    main()
