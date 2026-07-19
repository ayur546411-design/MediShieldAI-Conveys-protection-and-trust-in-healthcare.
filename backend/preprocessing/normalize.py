import cv2
import numpy as np
import os

def normalize_image(image):
    if image is None:
        return None
    normalized = cv2.normalize(image, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX)
    return normalized

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    image = cv2.imread(image_path)
    if image is not None:
        norm_img = normalize_image(image)
        output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "normalized_output.jpg")
        cv2.imwrite(out_path, norm_img)
        print(f"Saved to {out_path}")
