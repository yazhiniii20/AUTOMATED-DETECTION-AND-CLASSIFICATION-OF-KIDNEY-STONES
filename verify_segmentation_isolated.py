from PIL import Image, ImageDraw
import os

def generate_segmentation_image(image_path, segmentation_data, output_path):
    """
    Generates an image with the segmentation bounding box drawn on it.
    """
    try:
        with Image.open(image_path) as img:
            img = img.convert("RGB")
            draw = ImageDraw.Draw(img)
            
            # segmentation_data contains x, y, width, height in percentages
            w, h = img.size
            x = int(segmentation_data['x'] * w / 100)
            y = int(segmentation_data['y'] * h / 100)
            width = int(segmentation_data['width'] * w / 100)
            height = int(segmentation_data['height'] * h / 100)
            
            # Draw rectangle
            draw.rectangle(
                [x, y, x + width, y + height],
                outline="red",
                width=3
            )
            
            img.save(output_path)
            return True
    except Exception as e:
        print(f"Error generating segmentation image: {e}")
        return False

# Path to a test image
test_image_path = r"c:\Users\saras\KidneyDiseasePrediction\uploads\1764488978.685282_Stone- (89).jpg"
output_path = "test_segmentation_isolated.png"

# Mock segmentation data
segmentation_data = {
    "x": 40,
    "y": 40,
    "width": 20,
    "height": 20
}

print(f"Testing segmentation generation for {test_image_path}...")
success = generate_segmentation_image(test_image_path, segmentation_data, output_path)

if success:
    print("Successfully generated segmentation image.")
    if os.path.exists(output_path):
        print(f"Output file exists at {os.path.abspath(output_path)}")
    else:
        print("Output file not found!")
else:
    print("Failed to generate segmentation image.")
