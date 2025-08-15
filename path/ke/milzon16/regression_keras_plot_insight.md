# Training Curve Insight – Keras Regression

Tujuan dari file plot: **lihat tren belajar model** (loss train vs validation), biar gak cuma “model jalan”, tapi paham **apakah dia belajar dengan sehat** atau malah over/underfitting.

## Kenapa bikin plot?

- Angka MSE doang suka menipu. Kurva kasih konteks: stabil atau liar? turun atau stagnan?
- Buat ambil keputusan cepat: nambah epoch? ganti arsitektur? perlu normalisasi?

## Yang kita lihat di grafik

- **Train Loss (MSE)** → seberapa baik model fit ke data latih.
- **Val Loss (MSE)** → kemampuan generalisasi ke data baru (ini yang penting).

Idealnya:

- Keduanya **turun** selama beberapa epoch pertama.
- **Gap kecil** antara train dan val → generalisasi oke.

## (quick scan) baca graph

- **Turun bareng, lalu mendatar** → model belajar dan mulai mentok; bisa stop di sini.
- **Train turun, val naik** → **overfitting**. Coba regularisasi, dropout, atau early stopping.
- **Keduanya tinggi dan turun pelan** → **underfitting**. Tambah kapasitas model, tambah epoch, atau normalisasi fitur.
- **Val loss “zig-zag”** → data kecil/noisy; kecilkan batch size atau tambah seed/early stopping.

Insight dari output tanpa plot (versi CLI tadi)

Awal training: Epoch 1 → loss ~ 863 (train), val_loss ~ 1097 → gap masih besar.

Akhir training: Epoch 20 → loss ~ 685, val_loss ~ 866 → gap mengecil, kedua loss turun konsisten.

Test set: MSE ≈ 866 → mendekati val loss → ini tanda model tidak overfit berlebihan.

Prediksi single sample: 2.10 → angka ini tidak punya makna spesifik karena data dummy; hanya bukti model bisa infer input baru.

📌 Kesimpulan: Output CLI ini cocok untuk validasi cepat bahwa:

Model compile dan training berjalan tanpa error.

Loss turun konsisten → proses learning benar.

Prediksi keluar angka wajar (tidak NaN / inf).

## Pola umum

1. **Loss besar tapi konsisten turun**
   Artinya setup benar, data dummy acak memang bikin MSE besar. Gap kecil = masih sehat.
2. **Val loss jauh di atas train**Overfit. Coba:
   - `layers.Dropout(0.1–0.3)` di hidden layer
   - Tambah L2: `Dense(32, kernel_regularizer=keras.regularizers.l2(1e-4))`
   - **EarlyStopping**: stop otomatis saat val loss mentok
3. **Loss stagnan tinggi**
   - Aktifkan normalisasi fitur
   - Tambah sedikit neuron/layer
   - Naikkan epoch (mis. 50) + EarlyStopping

## Quick tweaks yang efektif

-
- **Normalisasi fitur (recommended)**
  `(X - mean) / std` → sering bikin konvergensi lebih cepat & stabil.
- **EarlyStopping**
  ```python
  cb = keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True)
  model.fit(..., callbacks=[cb])
  ```

English version 👍

Training Curve Insight – Keras Regression

Purpose of the plot:
To visualize the model’s learning trend (train vs validation loss). It’s not just about “the model runs,” but about understanding whether it’s learning healthily or drifting into over/underfitting.

Why plot the curve?

MSE numbers alone can be misleading. A curve gives context: stable or erratic? Going down or plateauing?

Helps make quick decisions:

Should we add more epochs?

Change the architecture?

Apply normalization?

What we look for in the graph

Train Loss (MSE) → How well the model fits the training data.

Validation Loss (MSE) → The model’s ability to generalize to new/unseen data (this is the real deal).

Ideal signs:

Both drop steadily during the first few epochs.

Small gap between train and val → good generalization.

Quick scan guide:

Both drop then flatten → Model has learned and is hitting a limit; can stop here.

Train drops, val rises → Overfitting. Try regularization, dropout, or early stopping.

Both high and drop slowly → Underfitting. Add capacity, more epochs, or normalize features.

Val loss zig-zags → Small/noisy dataset; try smaller batch size or add seed/early stopping.

Insight from CLI output (no plot)

Start of training: Epoch 1 → loss ~ 863 (train), val_loss ~ 1097 → large initial gap.

End of training: Epoch 20 → loss ~ 685, val_loss ~ 866 → gap narrows, both losses drop steadily.

Test set: MSE ≈ 866 → close to val loss → no major overfitting detected.

Single sample prediction: 2.10 → meaningless in absolute terms (random data) but confirms the model can infer new inputs.

📌 Conclusion: CLI output is great for quick validation that:

Model compiles and trains without errors.

Loss decreases consistently → learning is happening.

Predictions are reasonable numbers (not NaN/inf).

Common patterns & fixes
Loss is large but steadily decreasing

✅ Setup is correct; random dummy data naturally causes high MSE.
✅ Small gap between train and val = healthy learning.

Val loss much higher than train loss (overfitting)

Add Dropout: layers.Dropout(0.1–0.3) in hidden layers.

Add L2 regularization:

Dense(32, kernel_regularizer=keras.regularizers.l2(1e-4))

Use EarlyStopping to halt when val loss stops improving.

Loss stagnates at a high value (underfitting)

Enable feature normalization.

Slightly increase neurons/layers.

Raise epochs (e.g., 50) + EarlyStopping.


Quick effective tweaks

Feature normalization (recommended)

X = (X - X.mean(axis=0)) / X.std(axis=0)

EarlyStopping

cb = keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True)
model.fit(..., callbacks=[cb])
