import random
import time
from PIL import Image, ImageDraw

class MockMLEngine:
    def __init__(self):
        print("Initializing Enhanced MobileNetV3 and U-Net models...")
        time.sleep(1) 
        print("Models loaded.")

    def predict_stone_presence(self, image_path):
        is_present = random.choice([True, True, False]) 
        confidence = random.uniform(0.85, 0.99)
        return is_present, confidence

    def segment_stone(self, image_path):
        return {
            "x": random.randint(30, 60),
            "y": random.randint(30, 60),
            "width": random.randint(10, 30),
            "height": random.randint(10, 30)
        }

    def classify_stone_details(self, image_path):
        types = ["Calcium Oxalate", "Uric Acid", "Struvite", "Cystine"]
        sizes = ["Small (< 5mm)", "Medium (5-10mm)", "Large (> 10mm)"]
        locations = ["Upper Pole", "Middle Pole", "Lower Pole", "Renal Pelvis"]
        
        stone_type = random.choice(types)
        size_cat = random.choice(sizes)
        
        # Deterministic logic for severity/risk based on random choice
        severity = "Mild"
        risk_score = 0.2
        
        if size_cat == "Large (> 10mm)":
            severity = "Severe"
            risk_score = 0.9
        elif size_cat == "Medium (5-10mm)":
            severity = "Moderate"
            risk_score = 0.6
            
        if stone_type == "Struvite": # Infection based, higher risk
            risk_score += 0.1
            
        return {
            "type": stone_type,
            "size": size_cat,
            "location": random.choice(locations),
            "severity": severity,
            "risk_score": min(risk_score, 1.0)
        }

    def generate_heatmap(self, image_path, output_path):
        """
        Generates a mock heatmap overlay.
        """
        try:
            with Image.open(image_path) as img:
                img = img.convert("RGBA")
                overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                draw = ImageDraw.Draw(overlay)
                
                # Draw a semi-transparent red blob to simulate heatmap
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

ml_engine = MockMLEngine()
