import sys
print(f"Python: {sys.version}")

try:
    import tensorflow as tf
    print(f"TensorFlow: {tf.__version__}")
except ImportError as e:
    print(f"TensorFlow import failed: {e}")

try:
    import keras
    print(f"Keras: {keras.__version__}")
except ImportError as e:
    print(f"Keras import failed: {e}")

print("\nChecking ImageDataGenerator location:")
try:
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    print("Found in tensorflow.keras.preprocessing.image")
except ImportError:
    print("Not in tensorflow.keras.preprocessing.image")

try:
    from keras.preprocessing.image import ImageDataGenerator
    print("Found in keras.preprocessing.image")
except ImportError:
    print("Not in keras.preprocessing.image")

try:
    from keras.src.legacy.preprocessing.image import ImageDataGenerator
    print("Found in keras.src.legacy.preprocessing.image")
except ImportError:
    print("Not in keras.src.legacy.preprocessing.image")
