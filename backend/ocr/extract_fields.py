import re

def extract_medicine_fields(text_list):
    """
    Extracts relevant medicine fields (Batch Number, Mfg Date, Exp Date) from the OCR text list.
    """
    text_content = " ".join(text_list).upper()
    
    fields = {
        "Brand": None,
        "Batch Number": None,
        "Mfg Date": None,
        "Exp Date": None,
        "NDC": None
    }
    
    # Try to find NDC (National Drug Code) anywhere in the text (e.g. 49483-693-48)
    ndc_match = re.search(r'\b(\d{4,5}-\d{3,4}-\d{1,2})\b', text_content)
    if ndc_match:
        fields["NDC"] = ndc_match.group(1)
        
    # Try to find batch number
    batch_match = re.search(r'(BATCH|B\.NO|LOT|B/N)\s*[:-]?\s*([A-Z0-9]+)', text_content)
    if batch_match:
        fields["Batch Number"] = batch_match.group(2)
        
    # Try to find mfg date
    mfg_match = re.search(r'(MFG|MFD|PKD)\.?\s*(DATE)?\s*[:-]?\s*([\d]{2,4}[/\-.\\][\d]{2,4}[/\-.\\]?[\d]{0,4})', text_content)
    if mfg_match:
        fields["Mfg Date"] = mfg_match.group(3)
        
    # Try to find exp date
    exp_match = re.search(r'(EXP|EXPIRY|USE BY)\.?\s*(DATE)?\s*[:-]?\s*([\d]{2,4}[/\-.\\][\d]{2,4}[/\-.\\]?[\d]{0,4})', text_content)
    if exp_match:
        fields["Exp Date"] = exp_match.group(3)
        
    return fields

if __name__ == "__main__":
    import os
    import sys
    
    # Add parent dir to path to import read_text
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from ocr.read_text import read_text_from_image, get_text_only
    
    # Test with actual image data instead of dummy text
    sample_image = r"c:\Users\hp\Desktop\MediShieldAI\backend\sample_image\medicine2.jpg"
    print(f"Running OCR on actual image: {sample_image}")
    
    results = read_text_from_image(sample_image)
    text_list = get_text_only(results)
    
    print("\n--- Raw Extracted Text ---")
    print(text_list)
    
    fields = extract_medicine_fields(text_list)
    print("\n--- Extracted Fields ---")
    for k, v in fields.items():
        print(f"{k}: {v}")
