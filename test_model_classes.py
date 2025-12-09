import sys
import os
import json
sys.path.insert(0, 'backend')

import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load the model
model_path = "backend/models/kidney_model.keras"
model = load_model(model_path)

print("Model loaded successfully!")

# Load class indices
indices_path = "backend/models/class_indices.json"
if os.path.exists(indices_path):
    with open(indices_path, 'r') as f:
        class_indices = json.load(f)
    print(f"Loaded class indices: {class_indices}")
    # Invert to get labels: {0: 'Cyst', ...}
    class_labels = {v: k for k, v in class_indices.items()}
else:
    print("Class indices file not found!")
    class_labels = {0: 'Cyst', 1: 'Normal', 2: 'Stone', 3: 'Tumor'}

# Check uploads directory
uploads_dir = "uploads"
if os.path.exists(uploads_dir):
    files = [f for f in os.listdir(uploads_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    if files:
        print(f"\nFound {len(files)} images in uploads directory. Testing all...")
        
        for file in files:
            test_image = os.path.join(uploads_dir, file)
            print(f"\nTesting: {file}")
            
            try:
                # Preprocess image
                img = Image.open(test_image).convert('RGB')
                img = img.resize((224, 224))
                img_array = image.img_to_array(img)
                img_array = np.expand_dims(img_array, axis=0)
                img_array /= 255.0
                
                # Predict
                predictions = model.predict(img_array, verbose=0)[0]
                predicted_index = np.argmax(predictions)
                predicted_label = class_labels.get(predicted_index, "Unknown")
                
                print(f"  Predicted Index: {predicted_index}")
                print(f"  Predicted Label: {predicted_label}")
                print(f"  Confidence: {predictions[predicted_index]:.4f}")
                print(f"  Raw Probabilities: {predictions}")
            except Exception as e:
                print(f"  Error processing image: {e}")
    else:
        print("No images found in uploads directory")
else:
    print("Uploads directory not found")
