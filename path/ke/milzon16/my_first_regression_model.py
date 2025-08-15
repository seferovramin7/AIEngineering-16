# my_first_regression_model.py
# PR-16: Simple regression with Keras Sequential API
# -------------------------------------------------------------------
# ALUR BESAR:
# 1) Buat data dummy untuk regression (target kontinu)
# 2) Split train/test agar evaluasi tidak bias
# 3) Bangun model Sequential (>=2 Dense) dgn output linear
# 4) Compile: optimizer=adam, loss=MSE (standar regression)
# 5) Train 20 epochs, pantau validasi
# 6) Evaluate di test set + Bonus: prediksi 1 sampel baru
# -------------------------------------------------------------------

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# --- Reproducibility -------------------------------------------------
# Kenapa? Supaya hasil eksperimen konsisten saat diulang.
np.random.seed(42)
tf.random.set_seed(42)

# --- 1) Generate sample data ----------------------------------------
# Requirement: 100 sampel, 5 fitur (X_train), y_train kontinu.
# Di tugas ini target tidak harus berasal dari fungsi tertentu,
# cukup kontinu (mis. skala 0..50). Bisa juga pakai relasi linear+noise.
X = np.random.rand(100, 5).astype(np.float32)
y = (50 * np.random.rand(100, 1)).astype(np.float32)  # target kontinu

# --- 2) Train/Test split --------------------------------------------
# Kenapa split? Untuk menghindari overfitting & dapat estimasi performa
# yang fair pada data yang belum pernah dilihat model.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --- 3) Build model --------------------------------------------------
# Gunakan Keras Sequential (alur berurutan, simple dan cepat).
# - Hidden layer pakai ReLU: umum untuk non-linearitas, stabil & cepat.
# - Output layer: 1 neuron, activation='linear' (standar regression).
model = keras.Sequential([
    layers.Input(shape=(5,)),          # input 5 fitur
    layers.Dense(32, activation="relu"),
    layers.Dense(16, activation="relu"),
    layers.Dense(1, activation="linear")  # head regression (nilai kontinu)
])

# Opsional: lihat arsitektur
model.summary()

# --- 4) Compile ------------------------------------------------------
# - Optimizer 'adam': default kuat, adaptif, konvergen cepat.
# - Loss 'mean_squared_error' (MSE): metrik umum untuk regression.
model.compile(optimizer="adam", loss="mean_squared_error")

# --- 5) Train --------------------------------------------------------
# epochs=20 sesuai requirement; batch_size moderat agar training stabil.
# validation_data: memantau apakah model mulai overfit.
history = model.fit(
    X_train, y_train,
    validation_data=(X_test, y_test),
    epochs=20,
    batch_size=16,
    verbose=1
)

# --- 6) Evaluate -----------------------------------------------------
# Kita pakai sklearn.mean_squared_error untuk menghitung MSE pada test set,
# karena loss Keras saat evaluate bisa beda skala (tergantung reduction).
y_pred = model.predict(X_test)
test_mse = mean_squared_error(y_test, y_pred)
print(f"\nTest MSE: {test_mse:.4f}")

# --- Bonus: Single-sample prediction --------------------------------
# Menunjukkan cara inferensi model pada data baru (production use-case).
new_sample = np.random.rand(1, 5).astype(np.float32)
pred = model.predict(new_sample)
print("New sample:", new_sample)
print("Predicted value:", float(pred[0, 0]))

# -------------------------------------------------------------------
# CATATAN DESAIN:
# - Output 'linear' penting untuk regression (tanpa pembatas range).
# - MSE cocok saat penalti error besar harus dihitung kuadratnya.
# - ReLU cepat dan menghindari vanishing gradient di hidden layers.
# - Split train/test mencegah kita “menipu diri sendiri” (data leakage).
# - Seed di-set agar hasil bisa direplikasi (berguna saat review/PR).
# -------------------------------------------------------------------
