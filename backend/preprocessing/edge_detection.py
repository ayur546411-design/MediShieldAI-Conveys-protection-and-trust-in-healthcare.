import cv2
import os

def detect_edges(image, lower_threshold=100, upper_threshold=200):
    if image is None:
        return None
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(image, lower_threshold, upper_threshold)
    return edges

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    image = cv2.imread(image_path)
    if image is not None:
        edges_img = detect_edges(image)
        output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "edges_output.jpg")
        cv2.imwrite(out_path, edges_img)
        print(f"Saved to {out_path}")
