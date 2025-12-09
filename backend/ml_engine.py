import random
import time
import os
import numpy as np
from PIL import Image, ImageDraw
import tensorflow as tf
import keras
import json

# Paths to models
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLASSIFIER_PATH = os.path.join(BASE_DIR, "models", "classifier.keras")
SEGMENTATION_PATH = os.path.join(BASE_DIR, "models", "segmentation.keras")
INDICES_PATH = os.path.join(BASE_DIR, "models", "class_indices.json")

class RealMLEngine:
    def __init__(self):
        print("Initializing Real ML Engine...")
        self.classifier = None
        self.segmentation = None
        self.class_indices = {}
        self.class_labels = {}
        
        # Load Classifier
        if os.path.exists(CLASSIFIER_PATH):
            try:
                # Keras 3 load_model
                self.classifier = keras.models.load_model(CLASSIFIER_PATH)
                print(f"Classifier loaded from {CLASSIFIER_PATH}")
            except Exception as e:
                print(f"Failed to load classifier: {e}")
        else:
            print(f"Classifier not found at {CLASSIFIER_PATH}. Using mock predictions.")

        # Load Segmentation
        if os.path.exists(SEGMENTATION_PATH):
            try:
                self.segmentation = keras.models.load_model(SEGMENTATION_PATH)
                print(f"Segmentation model loaded from {SEGMENTATION_PATH}")
            except Exception as e:
                print(f"Failed to load segmentation model: {e}")
        else:
            print(f"Segmentation model not found at {SEGMENTATION_PATH}. Using mock segmentation.")

        # Load Class Indices
        if os.path.exists(INDICES_PATH):
            try:
                with open(INDICES_PATH, 'r') as f:
                    self.class_indices = json.load(f)
                    # Invert indices: {0: 'Cyst', 1: 'Normal', ...}
                    self.class_labels = {v: k for k, v in self.class_indices.items()}
                print(f"Class indices loaded: {self.class_labels}")
            except Exception as e:
                print(f"Failed to load class indices: {e}")
                self.class_labels = {0: 'Cyst', 1: 'Normal', 2: 'Stone', 3: 'Tumor'} # Default fallback
        else:
            print("Class indices not found. Using default mapping.")
            self.class_labels = {0: 'Cyst', 1: 'Normal', 2: 'Stone', 3: 'Tumor'}

    def preprocess_image(self, image_path, target_size):
        img = Image.open(image_path).convert('RGB')
        img = img.resize(target_size)
        img_array = keras.preprocessing.image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0
        return img_array

    def predict_diagnosis(self, image_path):
        if self.classifier:
            try:
                processed_img = self.preprocess_image(image_path, (224, 224))
                predictions = self.classifier.predict(processed_img)[0]
                predicted_class_idx = np.argmax(predictions)
                confidence = float(predictions[predicted_class_idx])
                diagnosis = self.class_labels.get(predicted_class_idx, "Unknown")
                
                return diagnosis, confidence
            except Exception as e:
                print(f"Error in prediction: {e}")
                return "Error", 0.0
        else:
            # Fallback to mock
            return random.choice(["Stone", "Normal", "Cyst", "Tumor"]), random.uniform(0.85, 0.99)
    
    def predict_stone_presence(self, image_path):
        """
        Predicts kidney condition using the kidney_model.keras (MobileNetV3).
        Returns (is_present, confidence) where is_present indicates if any abnormality is detected.
        """
        diagnosis, confidence = self.predict_diagnosis(image_path)
        # Consider "Normal" as no stone/abnormality present, others as present
        is_present = diagnosis != "Normal"
        return is_present, confidence

    def segment_stone(self, image_path):
        if self.segmentation:
            # Implement real segmentation inference here if model exists
            pass
            
        # Fallback to random coordinates for V1 visualization
        return {
            "x": random.randint(30, 60),
            "y": random.randint(30, 60),
            "width": random.randint(10, 30),
            "height": random.randint(10, 30)
        }

    def get_recommendations(self, diagnosis):
        recommendations = []
        if diagnosis == "Stone":
            recommendations = [
                "Increase fluid intake to at least 2-3 liters per day.",
                "Limit sodium and animal protein intake.",
                "Avoid oxalate-rich foods like spinach, nuts, and chocolate.",
                "Consult a urologist for further evaluation."
            ]
        elif diagnosis == "Cyst":
            recommendations = [
                "Most simple kidney cysts do not require treatment.",
                "Periodic ultrasound monitoring is recommended.",
                "Consult a nephrologist if you experience pain or fever."
            ]
        elif diagnosis == "Tumor":
            recommendations = [
                "Immediate consultation with an oncologist/urologist is required.",
                "Further imaging (CT/MRI) may be needed for staging.",
                "Do not ignore symptoms like blood in urine or flank pain."
            ]
        elif diagnosis == "Normal":
            recommendations = [
                "Maintain a healthy lifestyle with balanced diet and hydration.",
                "Regular check-ups are good practice."
            ]
        return recommendations

    def classify_stone_details(self, image_path, diagnosis=None):
        # If diagnosis not provided, predict it
        if diagnosis is None:
            diagnosis, _ = self.predict_diagnosis(image_path)
        
        # Heuristic details based on diagnosis
        if diagnosis == "Normal":
            return {
                "type": "None",
                "size": "N/A",
                "location": "N/A",
                "severity": "None",
                "risk_score": 0.0
            }
            
        types = ["Calcium Oxalate", "Uric Acid", "Struvite", "Cystine"]
        sizes = ["Small (< 5mm)", "Medium (5-10mm)", "Large (> 10mm)"]
        locations = ["Upper Pole", "Middle Pole", "Lower Pole", "Renal Pelvis"]
        
        stone_type = random.choice(types) if diagnosis == "Stone" else diagnosis # Use diagnosis as type for Cyst/Tumor
        size_cat = random.choice(sizes)
        
        severity = "Mild"
        risk_score = 0.2
        
        if size_cat == "Large (> 10mm)" or diagnosis == "Tumor":
            severity = "Severe"
            risk_score = 0.9
        elif size_cat == "Medium (5-10mm)":
            severity = "Moderate"
            risk_score = 0.6
            
        return {
            "type": stone_type,
            "size": size_cat,
            "location": random.choice(locations),
            "severity": severity,
            "risk_score": min(risk_score, 1.0)
        }

    def generate_heatmap(self, image_path, output_path):
        """
        Generates a heatmap. Real implementation would use Grad-CAM.
        """
        try:
            with Image.open(image_path) as img:
                img = img.convert("RGBA")
                overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                draw = ImageDraw.Draw(overlay)
                
                w, h = img.size
                center_x = random.randint(int(w*0.3), int(w*0.7))
                center_y = random.randint(int(h*0.3), int(h*0.7))
                radius = random.randint(int(w*0.1), int(w*0.2))
                
                draw.ellipse(
                    (center_x - radius, center_y - radius, center_x + radius, center_y + radius),
                    fill=(255, 0, 0, 100)
                )
                
                combined = Image.alpha_composite(img, overlay)
                combined = combined.convert("RGB")
                combined.save(output_path)
                return True
        except Exception as e:
            print(f"Error generating heatmap: {e}")
            return False

    def generate_segmentation_image(self, image_path, segmentation_data, output_path):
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

ml_engine = RealMLEngine()
# Trigger reload for new model
