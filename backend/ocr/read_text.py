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
