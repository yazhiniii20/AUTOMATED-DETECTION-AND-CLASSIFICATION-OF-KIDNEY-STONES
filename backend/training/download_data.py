import kagglehub
import shutil
import os

def download_dataset():
    print("Downloading Kidney Stone dataset from Kaggle...")
    
    # Download latest version
    path = kagglehub.dataset_download("nazmul0087/ct-kidney-dataset-normal-cyst-tumor-and-stone")
    
    print("Path to dataset files:", path)
    
    # Define target directory
    target_dir = os.path.join(os.path.dirname(__file__), "dataset")
    
    # Copy to local training directory
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)
    
    shutil.copytree(path, target_dir)
    print(f"Dataset moved to: {target_dir}")

if __name__ == "__main__":
    download_dataset()
