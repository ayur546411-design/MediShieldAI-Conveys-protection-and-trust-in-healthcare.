import easyocr
import cv2

def read_text_from_image(image_path):
    """
    Reads text from the given image using EasyOCR.
    Returns a list of extracted text along with their bounding boxes and confidence scores.
    """
    # Initialize the EasyOCR reader (this might take a while on the first run)
    reader = easyocr.Reader(['en'])
    results = reader.readtext(image_path)
    return results

def get_text_only(results):
    """
    Extracts only the text strings from the OCR results.
    """
    return [text for (bbox, text, prob) in results]

if __name__ == "__main__":
    import os
    import sys
    
    # Adding parent directory to path so we can import other modules if needed
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    from ocr.extract_fields import extract_medicine_fields
    from ocr.visualize import visualize_ocr_results
    
    # image_path = r"c:\Users\hp\Desktop\MediShieldAI\backend\sample_image\medicine.jpg"
    image_path = r"C:\Users\hp\Desktop\MediShieldAI\backend\sample_image\medicine2.jpg"
    
    print(f"Reading text from: {image_path}")
    results = read_text_from_image(image_path)
    
    text_only = get_text_only(results)
    print("\n--- Extracted Text ---")
    for t in text_only:
        print(t)
        
    fields = extract_medicine_fields(text_only)
    print("\n--- Extracted Fields ---")
    for k, v in fields.items():
        print(f"{k}: {v}")
        
    output_path = r"c:\Users\hp\Desktop\MediShieldAI\backend\sample_image\medicine_result.jpg"
    print("\nVisualizing results...")
    visualize_ocr_results(image_path, results, output_path)
