from tensorflow import keras
from tensorflow.keras import layers
import pandas as pd

# Load data
data = pd.read_csv("latih.csv")
X = data.drop(columns=["index", "Target"])
y = data["Target"]

# Split data
from sklearn.model_selection import train_test_split
X_train, X_valid, y_train, y_valid = train_test_split(X, y, stratify=y, train_size=0.75, random_state=42)

# Tentukan jumlah fitur input
input_shape = (X_train.shape[1],)  # misal 30 fitur

# Functional API dengan input layer jelas
inputs = keras.Input(shape=input_shape, name="input_layer")
x = layers.BatchNormalization()(inputs)
x = layers.Dense(512, activation="relu")(x)
x = layers.BatchNormalization()(x)
x = layers.Dropout(0.3)(x)
x = layers.Dense(512, activation="relu")(x)
x = layers.BatchNormalization()(x)
x = layers.Dropout(0.3)(x)
outputs = layers.Dense(1, activation="sigmoid")(x)

model = keras.Model(inputs=inputs, outputs=outputs)

# Compile
model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["binary_accuracy"]
)

# Train
model.fit(X_train, y_train, validation_data=(X_valid, y_valid), epochs=50, batch_size=512)

# Simpan model lengkap dengan extension .keras
model.save("phishing_model.keras")
model.save("phishing_model_full.h5")  # 🔑 Gunakan .keras
