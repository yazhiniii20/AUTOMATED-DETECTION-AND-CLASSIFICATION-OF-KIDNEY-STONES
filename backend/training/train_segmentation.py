import tensorflow as tf
from tensorflow.keras import layers, models
import os
import numpy as np

# Configuration
BATCH_SIZE = 16
IMG_SIZE = (128, 128) # Smaller for U-Net to save memory
EPOCHS = 10
MODEL_SAVE_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "segmentation.h5")

def unet_model(output_channels, f=64):
    inputs = layers.Input(shape=IMG_SIZE + (3,))

    # Downsampling
    c1 = layers.Conv2D(f, 3, activation='relu', padding='same')(inputs)
    c1 = layers.Conv2D(f, 3, activation='relu', padding='same')(c1)
    p1 = layers.MaxPooling2D((2, 2))(c1)

    c2 = layers.Conv2D(f*2, 3, activation='relu', padding='same')(p1)
    c2 = layers.Conv2D(f*2, 3, activation='relu', padding='same')(c2)
    p2 = layers.MaxPooling2D((2, 2))(c2)

    # Bottleneck
    c3 = layers.Conv2D(f*4, 3, activation='relu', padding='same')(p2)
    c3 = layers.Conv2D(f*4, 3, activation='relu', padding='same')(c3)

    # Upsampling
    u1 = layers.UpSampling2D((2, 2))(c3)
    u1 = layers.Concatenate()([u1, c2])
    c4 = layers.Conv2D(f*2, 3, activation='relu', padding='same')(u1)
    c4 = layers.Conv2D(f*2, 3, activation='relu', padding='same')(c4)

    u2 = layers.UpSampling2D((2, 2))(c4)
    u2 = layers.Concatenate()([u2, c1])
    c5 = layers.Conv2D(f, 3, activation='relu', padding='same')(u2)
    c5 = layers.Conv2D(f, 3, activation='relu', padding='same')(c5)

    outputs = layers.Conv2D(output_channels, 1, activation='sigmoid')(c5)

    model = models.Model(inputs=inputs, outputs=outputs)
    return model

def train_segmentation():
    # Note: This requires a dataset with masks, which the Kaggle dataset might not have in a standard format.
    # This is a placeholder for the U-Net training logic.
    print("U-Net training requires image-mask pairs.")
    
    model = unet_model(output_channels=1)
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    
    model.summary()
    
    # Save Model (Untrained for now as we need masks)
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    native_path = MODEL_SAVE_PATH.replace('.h5', '.keras')
    model.save(native_path)
    print(f"Model structure saved to {native_path}")

if __name__ == "__main__":
    train_segmentation()
