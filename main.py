import numpy as np
import pandas as pd
from tensorflow.keras.models import load_model

# 1. Load model yang sudah dilatih
model = load_model("phishing_model.h5")

# 2. Load dataset baru (misalnya data uji)
data = pd.read_csv("uji_phishing.csv")

# Pisahkan feature dan target (jika dataset ada labelnya)
X = data.drop(columns=['index', 'Target'], errors='ignore')

# 3. Ambil beberapa sampel untuk prediksi
sample = X.sample(1, random_state=42)   # ambil 5 contoh random

# 4. Lakukan prediksi
pred_proba = model.predict(sample)          # hasil probabilitas [0..1]
pred_class = (pred_proba > 0.5).astype(int) # konversi jadi kelas 0/1

# 5. Tampilkan hasil
for i, (p, c) in enumerate(zip(pred_proba, pred_class)):
    print(f"Sample {i+1}: Probabilitas={p[0]:.4f}, Prediksi={c[0]}")
