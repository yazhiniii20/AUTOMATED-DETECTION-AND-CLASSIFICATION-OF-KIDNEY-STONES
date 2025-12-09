import sys
import os
import datetime
from unittest.mock import MagicMock

# Add backend to path
sys.path.insert(0, 'backend')

# Mock ml_engine BEFORE importing report_generator
mock_ml = MagicMock()
mock_ml.ml_engine.get_recommendations.return_value = ["Drink water", "See doctor"]
sys.modules['ml_engine'] = mock_ml

from report_generator import generate_report

# Mock objects
class MockUser:
    full_name = "Test User"
    email = "test@example.com"

class MockScan:
    upload_date = datetime.datetime.now()
    stone_present = "Present"
    confidence_score = 0.95
    stone_type = "Stone" # Will change this
    stone_size = "Medium"
    stone_location = "Lower Pole"
    severity = "Moderate"
    risk_score = 0.6
    image_path = "uploads/test_image.png" # Needs to exist or be handled
    heatmap_path = "uploads/test_heatmap.png"

# Create dummy images
if not os.path.exists("uploads"):
    os.makedirs("uploads")
with open("uploads/test_image.png", "wb") as f:
    f.write(b"") # Empty file
with open("uploads/test_heatmap.png", "wb") as f:
    f.write(b"")

def test_reports():
    user = MockUser()
    
    diagnoses = ["Stone", "Cyst", "Tumor"]
    
    for diag in diagnoses:
        print(f"Testing report for {diag}...")
        scan = MockScan()
        scan.stone_type = diag
        output = f"uploads/report_{diag}.pdf"
        
        try:
            generate_report(scan, user, output)
            print(f"  Success! Saved to {output}")
        except Exception as e:
            print(f"  Failed: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    test_reports()
