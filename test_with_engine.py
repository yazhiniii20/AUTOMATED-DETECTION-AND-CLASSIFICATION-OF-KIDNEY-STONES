import sys
import os
import glob

# Add backend to path so we can import ml_engine
sys.path.insert(0, 'backend')

from ml_engine import RealMLEngine

def test_predictions():
    print("Initializing ML Engine...")
    engine = RealMLEngine()
    
    print("\nChecking Class Labels:")
    print(engine.class_labels)
    
    uploads_dir = "uploads"
    if not os.path.exists(uploads_dir):
        print("Uploads directory not found")
        return

    # Get all images
    image_files = []
    for ext in ['*.png', '*.jpg', '*.jpeg', '*.PNG', '*.JPG']:
        image_files.extend(glob.glob(os.path.join(uploads_dir, ext)))
    
    if not image_files:
        print("No images found in uploads directory")
        return
        
    print(f"\nFound {len(image_files)} images. Testing predictions...")
    
    for img_path in image_files:
        print(f"\nTesting: {os.path.basename(img_path)}")
        try:
            # We want raw predictions, so we'll access the classifier directly if possible
            # or just use predict_diagnosis and print what we get
            
            # 1. Use public method
            diagnosis, confidence = engine.predict_diagnosis(img_path)
            print(f"  Public Prediction -> Diagnosis: {diagnosis}, Confidence: {confidence:.4f}")
            
            # 2. Try to get raw prediction if possible
            if engine.classifier:
                processed_img = engine.preprocess_image(img_path, (224, 224))
                raw_preds = engine.classifier.predict(processed_img, verbose=0)[0]
                print(f"  Raw Probabilities: {raw_preds}")
                print(f"  Argmax Index: {raw_preds.argmax()}")
            
        except Exception as e:
            print(f"  Error: {e}")

if __name__ == "__main__":
    test_predictions()
