import os
import sys
from backend.ml_engine import ml_engine

# Path to a test image
test_image_path = r"c:\Users\saras\KidneyDiseasePrediction\uploads\1764488978.685282_Stone- (89).jpg"
output_path = "test_segmentation.png"

# Mock segmentation data
segmentation_data = {
    "x": 40,
    "y": 40,
    "width": 20,
    "height": 20
}

print(f"Testing segmentation generation for {test_image_path}...")
try:
    success = ml_engine.generate_segmentation_image(test_image_path, segmentation_data, output_path)
    if success:
        print("Successfully generated segmentation image.")
        if os.path.exists(output_path):
            print(f"Output file exists at {os.path.abspath(output_path)}")
        else:
            print("Output file not found!")
    else:
        print("Failed to generate segmentation image.")
except Exception as e:
    print(f"Error: {e}")
