import cv2
import matplotlib.pyplot as plt

def visualize_ocr_results(image_path, ocr_results, output_path=None):
    """
    Draws bounding boxes around detected text and optionally saves the visualized image.
    """
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error loading image at {image_path}")
        return
        
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    for (bbox, text, prob) in ocr_results:
        # Get coordinates
        (top_left, top_right, bottom_right, bottom_left) = bbox
        top_left = (int(top_left[0]), int(top_left[1]))
        bottom_right = (int(bottom_right[0]), int(bottom_right[1]))
        
        # Draw bounding box (Green)
        cv2.rectangle(image_rgb, top_left, bottom_right, (0, 255, 0), 2)
        
        # Put text (Blue)
        cv2.putText(image_rgb, text, (top_left[0], top_left[1] - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                    
    plt.figure(figsize=(10, 10))
    plt.imshow(image_rgb)
    plt.axis('off')
    
    if output_path:
        # Convert back to BGR for saving with cv2
        save_image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
        cv2.imwrite(output_path, save_image)
        print(f"Saved visualized image to {output_path}")
    else:
        plt.show()
