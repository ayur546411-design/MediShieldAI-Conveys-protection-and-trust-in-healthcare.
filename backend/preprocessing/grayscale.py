import cv2
import os

def convert_to_grayscale(image):
    if image is None:
        return None
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    image = cv2.imread(image_path)
    if image is not None:
        gray_img = convert_to_grayscale(image)
        output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "grayscale_output.jpg")
        cv2.imwrite(out_path, gray_img)
        print(f"Saved to {out_path}")
