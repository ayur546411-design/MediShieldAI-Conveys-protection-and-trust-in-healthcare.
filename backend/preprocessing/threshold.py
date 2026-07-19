import cv2
import os

def apply_thresholding(image, threshold_value=127, max_value=255):
    if image is None:
        return None
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(image, threshold_value, max_value, cv2.THRESH_BINARY)
    return thresh

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    image = cv2.imread(image_path)
    if image is not None:
        thresh_img = apply_thresholding(image)
        output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "threshold_output.jpg")
        cv2.imwrite(out_path, thresh_img)
        print(f"Saved to {out_path}")
