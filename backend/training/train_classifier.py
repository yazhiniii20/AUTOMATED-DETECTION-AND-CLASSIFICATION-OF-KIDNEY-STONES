import tensorflow as tf
import keras
from keras import layers, models
from keras.applications import MobileNetV3Small
try:
    from keras.preprocessing.image import ImageDataGenerator
except ImportError:
    from keras.src.legacy.preprocessing.image import ImageDataGenerator
import os
import matplotlib.pyplot as plt
import json

# Configuration
BATCH_SIZE = 32
IMG_SIZE = (224, 224)
EPOCHS = 20 # Increased from 10
DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset", "CT-KIDNEY-DATASET-Normal-Cyst-Tumor-Stone", "CT-KIDNEY-DATASET-Normal-Cyst-Tumor-Stone")
MODEL_SAVE_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "classifier.keras")
INDICES_SAVE_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "class_indices.json")

def train_classifier():
    if not os.path.exists(DATASET_DIR):
        print(f"Dataset not found at {DATASET_DIR}. Please run download_data.py first.")
        return

    print("Loading dataset...")
    
    # Data Augmentation
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        validation_split=0.2
    )

    train_generator = train_datagen.flow_from_directory(
        DATASET_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical', # Multi-class
        subset='training'
    )

    validation_generator = train_datagen.flow_from_directory(
        DATASET_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )
    
    # Save class indices
    print("Class indices:", train_generator.class_indices)
    os.makedirs(os.path.dirname(INDICES_SAVE_PATH), exist_ok=True)
    with open(INDICES_SAVE_PATH, 'w') as f:
        json.dump(train_generator.class_indices, f)

    # Build Model
    base_model = MobileNetV3Small(input_shape=IMG_SIZE + (3,), include_top=False, weights='imagenet')
    base_model.trainable = True # Unfreeze base layers for fine-tuning

    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.2),
        layers.Dense(4, activation='softmax') # 4 classes: Cyst, Normal, Stone, Tumor
    ])

    # Use a lower learning rate for fine-tuning
    optimizer = keras.optimizers.Adam(learning_rate=1e-5)

    model.compile(optimizer=optimizer,
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])

    model.summary()

    # Calculate Class Weights
    from sklearn.utils import class_weight
    import numpy as np

    class_weights = class_weight.compute_class_weight(
        class_weight='balanced',
        classes=np.unique(train_generator.classes),
        y=train_generator.classes
    )
    class_weights_dict = dict(enumerate(class_weights))
    print(f"Class Weights: {class_weights_dict}")

    # Train
    print("Starting training...")
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=validation_generator,
        class_weight=class_weights_dict
    )

    # Save Model
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    model.save(MODEL_SAVE_PATH)
    print(f"Model saved to {MODEL_SAVE_PATH}")

    # Plot Accuracy
    plt.plot(history.history['accuracy'], label='accuracy')
    plt.plot(history.history['val_accuracy'], label = 'val_accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.ylim([0.5, 1])
    plt.legend(loc='lower right')
    plt.savefig(os.path.join(os.path.dirname(__file__), "training_history.png"))

if __name__ == "__main__":
    train_classifier()
