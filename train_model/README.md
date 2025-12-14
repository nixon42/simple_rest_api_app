# 🌸 Kelompok 2 — Sistem Cerdas (UAS)

Melatih model pada dataset Internet service shurn dan mengekspor model hasil pelatihan ke file pickle (.pkl).

## DT Hyperparamter
```KNeighborsClassifier(algorithm='ball_tree', metric='cityblock', n_neighbors=7, weights='distance'```

## Hasil Pelatihan dengan CV 10 Fold
10-fold CV accuracy: 0.8570 ± 0.0025

## Anggota
| Nama | NIM |
|---|---:|
| 🧑‍💻 Alief Cahyo Utomo | 2113030101 |
| 👩‍💻 Tri Vera Wahyuningsih | 2313030139 |
| 👩‍🎓 Annisa Tian Firdaus | 2313030030 |
| 🧑‍🎓 Aura Sevryan | 2113030025 |
| 🧑‍🔬 Dema Dana Chanso | 2313030044 |
| 🧑‍🏫 Mahfud Hasyim Al Husin | 2313030112 |

## Cara menjalankan (singkat)
1. Siapkan Python 3.x dan instal dependensi:
    pip install -r requirements.txt
2. Jalankan skrip pelatihan (contoh):
    python train.py
3. Model tersimpan di file .pkl dan siap digunakan untuk prediksi.

