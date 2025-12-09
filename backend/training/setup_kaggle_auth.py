import os
import json
import sys

def setup_kaggle_auth():
    print("--- Kaggle API Setup ---")
    print("To download the dataset, you need a Kaggle API Token.")
    print("1. Go to https://www.kaggle.com/settings")
    print("2. Scroll to 'API' section and click 'Create New Token'")
    print("3. Open the downloaded 'kaggle.json' file")
    print("------------------------")
    
    username = input("Enter your Kaggle Username (from kaggle.json): ").strip()
    if not username:
        print("Username cannot be empty.")
        return

    key = input("Enter your Kaggle Key (from kaggle.json): ").strip()
    if not key:
        print("Key cannot be empty.")
        return
    
    # Determine kaggle config path
    user_home = os.path.expanduser("~")
    kaggle_dir = os.path.join(user_home, ".kaggle")
    
    if not os.path.exists(kaggle_dir):
        os.makedirs(kaggle_dir)
        
    kaggle_json_path = os.path.join(kaggle_dir, "kaggle.json")
    
    data = {"username": username, "key": key}
    
    with open(kaggle_json_path, "w") as f:
        json.dump(data, f)
        
    print(f"\nSuccess! Credentials saved to {kaggle_json_path}")
    print("You can now run the download script.")

if __name__ == "__main__":
    setup_kaggle_auth()
