import cv2
import os

def apply_blur(image, kernel_size=(5, 5)):
    if image is None:
        return None
    blurred = cv2.GaussianBlur(image, kernel_size, 0)
    return blurred

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    image = cv2.imread(image_path)
    if image is not None:
        blurred_img = apply_blur(image)
        output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "blurred_output.jpg")
        cv2.imwrite(out_path, blurred_img)
        print(f"Saved to {out_path}")
