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
        "Exp Date": None
    }
    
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
