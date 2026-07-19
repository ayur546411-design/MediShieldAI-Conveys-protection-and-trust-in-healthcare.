import cv2
import numpy as np
import os

def augment_image(image):
    if image is None:
        return None
    # horizontal flip
    flipped = cv2.flip(image, 1) 
    
    # Increase brightness
    matrix = np.ones(image.shape, dtype="uint8") * 50
    brighter = cv2.add(image, matrix)
    
    return flipped, brighter

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    image = cv2.imread(image_path)
    if image is not None:
        flipped, brighter = augment_image(image)
        output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
        os.makedirs(output_dir, exist_ok=True)
        out_path1 = os.path.join(output_dir, "flipped_output.jpg")
        out_path2 = os.path.join(output_dir, "brighter_output.jpg")
        cv2.imwrite(out_path1, flipped)
        cv2.imwrite(out_path2, brighter)
        print(f"Saved to {out_path1} and {out_path2}")
