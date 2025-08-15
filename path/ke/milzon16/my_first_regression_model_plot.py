# my_first_regression_model_plot.py
# PR-16 versi plot training curve

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt

# --- Seed untuk reproducibility ---
np.random.seed(42)
tf.random.set_seed(42)

# --- Generate data ---
X = np.random.rand(100, 5).astype(np.float32)
y = (50 * np.random.rand(100, 1)).astype(np.float32)

# Split train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --- Build model ---
model = keras.Sequential([
    layers.Input(shape=(5,)),
    layers.Dense(32, activation="relu"),
    layers.Dense(16, activation="relu"),
    layers.Dense(1, activation="linear")
])

# Compile
model.compile(optimizer="adam", loss="mean_squared_error")

# Train
history = model.fit(
    X_train, y_train,
    validation_data=(X_test, y_test),
    epochs=20,
    batch_size=16,
    verbose=1
)

# Evaluate
y_pred = model.predict(X_test)
test_mse = mean_squared_error(y_test, y_pred)
print(f"\nTest MSE: {test_mse:.4f}")

# Predict single sample
new_sample = np.random.rand(1, 5).astype(np.float32)
pred = model.predict(new_sample)
print("New sample:", new_sample)
print("Predicted value:", float(pred[0, 0]))

# Plot curve
train_loss = history.history.get("loss", [])
val_loss = history.history.get("val_loss", [])

plt.figure(figsize=(6, 4))
plt.plot(train_loss, label="Train Loss (MSE)")
if val_loss:
    plt.plot(val_loss, label="Val Loss (MSE)")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training Curve – Regression")
plt.legend()
plt.tight_layout()
plt.savefig("training_curve.png", dpi=160)
print("Saved plot: training_curve.png")
