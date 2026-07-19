import cv2
import os

def read_and_display_image(image_path):
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        return None
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not read the image. Ensure it's a valid format.")
        return None
    print(f"Successfully read image of shape: {image.shape}")
    output_dir = os.path.join(os.path.dirname(__file__), "../output_image")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "read_image_output.jpg")
    cv2.imwrite(out_path, image)
    print(f"Saved to {out_path}")
    return image

if __name__ == "__main__":
    image_path = os.path.join(os.path.dirname(__file__), "../sample_image/medicine.jpg")
    read_and_display_image(image_path)
