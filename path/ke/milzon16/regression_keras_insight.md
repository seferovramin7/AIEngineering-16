# Regression Keras Insight

Hari ini main-main sama **Keras Sequential API** tapi fokusnya bukan klasifikasi, melainkan **regression** — alias prediksi nilai kontinu, bukan kategori.
Bayanginnya kayak mau nebak harga rumah, suhu besok, atau nilai sensor.

## Cerita Singkat

Mulai dari bikin **data dummy** dulu: 100 sampel, masing-masing punya 5 fitur acak. Targetnya? Angka random skala 0–50, biar jelas ini kasus regression.

Kenapa gak langsung ambil dataset publik?
Karena tujuan latihan ini cuma biar ngerti alur **model → compile → train → test → prediksi**. Dataset dummy udah cukup.

## Modelnya Gimana?

Pakai **Sequential**, simpel aja:

- Input layer: 5 neuron (sesuai jumlah fitur).
- Hidden layers: ReLU biar cepat konvergen dan gak kena masalah *vanishing gradient*.
- Output layer: 1 neuron dengan **linear activation** — wajib di regression biar output gak dibatasi 0–1.

Optimizer?

> **Adam** — gampang, adaptif, dan jarang bikin masalah di model sederhana.

Loss function?

> **Mean Squared Error (MSE)** — standar di regression karena pengen penalti yang lebih besar buat error yang jauh dari target.

## Latihan dan Testing

Training 20 epochs, sambil liatin **validation loss** dari test set.
Kenapa di-split? Biar tau performa model di data baru, gak cuma di data latihan (anti *self-cheating*).

Setelah training, cek **Test MSE** dan coba prediksi satu data baru.
Itu simulasi kayak di dunia nyata: model nerima input mentah dan kasih output prediksi.

## Insight dari Mainan Ini

1. **Regression itu beda vibe-nya** — gak ada label kategori, jadi gak mikirin softmax atau akurasi, fokusnya di seberapa kecil error.
2. **Linear di output layer itu kunci**. Kalau salah taruh activation (misal pakai sigmoid), hasilnya aneh dan range output terbatas.
3. **Seed random bikin hidup damai** — gak bikin kaget pas hasil tiap run berubah-ubah.
4. Mainan data dummy itu oke buat konsep, tapi kalau mau serius, butuh data real biar tau tantangan sebenarnya (noise, outlier, dsb).

---

Latihan ini bukan cuma ngejar “tugas selesai”, tapi buat ngebangun **feeling** sama regression. Jadi nanti mau prediksi harga barang, cuaca, atau bahkan output AI lain, udah tau dari mana harus mulai.


---
# 
---
This isn’t just about “completing a homework task” — it’s about building **intuition** for regression. So next time I need to predict prices, weather, or even another AI’s output, I’ll know exactly where to start.


---


---
This isn’t just about “completing a homework task” — it’s about building **intuition** for regression. So next time I need to predict prices, weather, or even another AI’s output, I’ll know exactly where to start.

# English Version

Today I played around with the **Keras Sequential API**, but instead of classification, the focus was **regression** — predicting continuous values, not categories.
Think of it like estimating house prices, tomorrow’s temperature, or sensor readings.

## Quick Story

Started by creating **dummy data**: 100 samples, each with 5 random features. The targets? Random numbers scaled between 0–50, just to make it obvious this is a regression case.

Why not use a public dataset?
Because this exercise is purely about understanding the flow **model → compile → train → test → predict**. A dummy dataset is more than enough.

## The Model Setup

Using **Sequential**, nice and simple:

- Input layer: 5 neurons (matching the number of features).
- Hidden layers: ReLU activation for fast convergence and avoiding *vanishing gradients*.
- Output layer: 1 neuron with **linear activation** — a must for regression so the output isn’t limited to 0–1.

Optimizer?

> **Adam** — adaptive, easy to use, and rarely causes trouble in simple models.

Loss function?

> **Mean Squared Error (MSE)** — standard in regression because it penalizes big errors more heavily.

## Training and Testing

Trained for 20 epochs, keeping an eye on **validation loss** from the test set.
Why split the data? To see the model’s performance on unseen data — no *self-cheating* allowed.

After training, checked the **Test MSE** and tried predicting a single new data sample.
That simulates a real-world use case: the model takes raw input and returns a prediction.

## Insights from This Exercise

1. **Regression has a different vibe** — no category labels, so no softmax or accuracy; focus is on minimizing error.
2. **Linear output activation is key**. Using the wrong activation (like sigmoid) can limit the range and mess up results.
3. **Setting a random seed keeps things peaceful** — no surprises from varying results on each run.
4. Dummy data is fine for learning concepts, but real-world data is essential to face challenges like noise, outliers, etc.

---

This isn’t just about “completing a homework task” — it’s about building **intuition** for regression. So next time I need to predict prices, weather, or even another AI’s output, I’ll know exactly where to start.
