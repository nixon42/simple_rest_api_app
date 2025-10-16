# 🌸 Kelompok 2 — Sistem Cerdas (Tugas 6)

Aplikasi prediksi spesies bunga Iris: backend Django REST Framework (DRF) yang menyajikan CRUD untuk log prediksi, dan frontend Streamlit untuk interaksi pengguna. Model ML yang digunakan: KNN (k=3) dilatih pada Iris dataset dan disimpan sebagai file pickle.

---

## Anggota
- Alief Cahyo Utomo — 2113030101  
- Tri Vera Wahyuningsih — 2313030139  
- Annisa Tian Firdaus — 2313030030  
- Aura Sevryan — 2113030025  
- Dema Dana Chanso — 2313030044  
- Mahfud Hasyim Al Husin — 2313030112
---

---

## Fitur utama
- REST API CRUD untuk menyimpan dan mengelola log prediksi (/api/v1/logs/)
- Endpoint membuat prediksi otomatis saat membuat log (prediksi dihitung di server)
- Frontend Streamlit untuk input fitur dan manajemen log
- Model KNN tersimpan di folder `train_model/`

---

## Struktur proyek (singkat)
- train_model/ — skrip & keluaran model (iris_model_knn.pkl, iris_species_names.pkl)
- rest_backend/ — aplikasi Django + DRF (API)
- streamlit_frontend/ — UI Streamlit (API client)

---

## Persyaratan
- Python 3.8+
- pip
- Disarankan gunakan virtualenv / venv

---

## Cara cepat menjalankan (lokal)

1. Siapkan model (jika belum ada)
   - Lihat petunjuk di `train_model/README.md` untuk melatih dan menyimpan model.
   - Pastikan file `iris_model_knn.pkl` dan `iris_species_names.pkl` berada di `train_model/`.

2. Setup backend (Django)
   ```
   cd rest_backend
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver 127.0.0.1:8000
   ```
   Backend akan tersedia di `http://127.0.0.1:8000/`. API utama:
   - POST /api/v1/logs/    — buat log & dapatkan prediksi
   - GET  /api/v1/logs/    — daftar log (support ordering/search)
   - GET  /api/v1/logs/{id}/, PUT, PATCH, DELETE — CRUD per item

3. Jalankan frontend (Streamlit)
   ```
   cd streamlit_frontend
   pip install -r requirements.txt
   streamlit run API_Frondend.py
   ```
   Ubah input "Base API URL" di UI jika backend berjalan di alamat lain.

---

## Contoh penggunaan (curl)

- Buat prediksi (POST dan simpan log)
  ```
  curl -s -X POST http://127.0.0.1:8000/api/v1/logs/ \
    -H "Content-Type: application/json" \
    -d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'
  ```
  Contoh response:
  ```json
  {
    "id": 1,
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2,
    "predicted_species": "setosa",
    "timestamp": "2025-10-16T10:00:00Z"
  }
  ```

- Ambil daftar log
  ```
  curl http://127.0.0.1:8000/api/v1/logs/
  ```

- Hapus log
  ```
  curl -X DELETE http://127.0.0.1:8000/api/v1/logs/1/
  ```

---