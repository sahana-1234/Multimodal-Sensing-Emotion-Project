import tensorflow as tf
from tensorflow.keras.models import load_model, Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

# Rebuild the same model architecture but DON'T build the model yet
def fer_simple_cnn():
    model = Sequential()
    model.add(Conv2D(32, (3, 3), activation='relu', input_shape=(48, 48, 1)))
    model.add(MaxPooling2D((2, 2)))
    model.add(Conv2D(64, (3, 3), activation='relu'))
    model.add(MaxPooling2D((2, 2)))
    model.add(Conv2D(64, (3, 3), activation='relu'))
    model.add(Flatten())
    model.add(Dense(64, activation='relu'))
    model.add(Dense(7, activation='softmax'))
    return model

# Create model
model = fer_simple_cnn()

# ✅ Load weights with mismatched layer tolerance
model.load_weights("models/model.h5", by_name=True, skip_mismatch=True)
print("✅ Weights loaded (skip mismatch mode)")

# ✅ Save new full model
model.save("models/fer_model_full.h5")
print("🎯 Saved as fer_model_full.h5")
