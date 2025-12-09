import os
import sys
from datetime import datetime
from backend import report_generator

# Mock classes
class MockUser:
    full_name = "Test User"
    email = "test@example.com"
    age = 30

class MockScan:
    upload_date = datetime.now()
    stone_present = "Present"
    stone_type = "Stone"
    stone_size = "Large"
    stone_location = "Lower Pole"
    severity = "Severe"
    risk_score = 0.8
    confidence_score = 0.95
    image_path = r"c:\Users\saras\KidneyDiseasePrediction\uploads\1764488978.685282_Stone- (89).jpg"
    heatmap_path = r"c:\Users\saras\KidneyDiseasePrediction\uploads\1764488978.685282_Stone- (89).jpg_heatmap.png"

# Ensure paths exist
if not os.path.exists(MockScan.image_path):
    print(f"Error: Image path does not exist: {MockScan.image_path}")
    sys.exit(1)

# Create dummy heatmap if not exists
if not os.path.exists(MockScan.heatmap_path):
    with open(MockScan.heatmap_path, 'wb') as f:
        f.write(b'') # Empty file is fine for existence check, though PIL might fail if it tries to open it.
        # Actually report_generator tries to open it with PIL? No, fpdf.image() opens it.
        # So we need a real image. Let's copy the original image to heatmap path if missing.
        import shutil
        shutil.copy(MockScan.image_path, MockScan.heatmap_path)

output_path = "debug_report.pdf"

print("Generating report...")
try:
    report_generator.generate_report(MockScan(), MockUser(), output_path)
    print(f"Report generated successfully at {output_path}")
except Exception as e:
    print(f"FAILED to generate report: {e}")
    import traceback
    traceback.print_exc()
