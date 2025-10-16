# 🌸 Kelompok 2 — Sistem Cerdas (Tugas 6)

REST API berbasis Django REST Framework untuk klasifikasi bunga Iris. Tersedia satu endpoint utama untuk pencatatan data pengukuran dan prediksi spesies menggunakan model KNN yang sudah dilatih.

## Anggota
| Nama | NIM |
|---|---:|
| 🧑‍💻 Alief Cahyo Utomo | 2113030101 |
| 👩‍💻 Tri Vera Wahyuningsih | 2313030139 |
| 👩‍🎓 Annisa Tian Firdaus | 2313030030 |
| 🧑‍🎓 Aura Sevryan | 2113030025 |
| 🧑‍🔬 Dema Dana Chanso | 2313030044 |
| 🧑‍🏫 Mahfud Hasyim Al Husin | 2313030112 |

## Fitur
- Endpoint: `POST /api/v1/logs`
- Parameter (POST): `sepal_length`, `sepal_width`, `petal_length`, `petal_width`
- Menyimpan data ke database dan mengembalikan prediksi spesies dari model KNN
- Full CRUD untuk resource logs
- Dukungan pagination, ordering, dan search (DRF)
- Bisa diakses langsung lewat browser API browsable atau melalui frontend/HTTP

## Cara menjalankan (singkat)
1. Siapkan lingkungan Python
    - Buat virtual environment dan aktifkan:
      - Unix/macOS:
         ```bash
         python3 -m venv .venv
         source .venv/bin/activate
         ```
      - Windows (PowerShell):
         ```powershell
         python -m venv .venv
         .\.venv\Scripts\Activate.ps1
         ```

2. Instal dependensi:
    ```bash
    pip install -r requirements.txt
    ```

3. Migrasi database dan buat superuser (opsional):
    ```bash
    python manage.py migrate
    python manage.py createsuperuser
    ```

4. Jalankan server development:
    ```bash
    python manage.py runserver 0.0.0.0:8000
    ```
    Akses API di: http://localhost:8000/api/v1/logs dan browsable API pada root Django.

Catatan singkat:
- Pastikan model KNN (file model yang diperlukan) ada pada path yang diharapkan oleh aplikasi. 
```
# --- Memuat Model ML (dilakukan hanya sekali saat server dimulai) ---
# Pastikan file model berada di direktori yang benar (misalnya, di root app Anda)
MODEL_PATH = os.path.join(settings.BASE_DIR, "..", 'train_model', 'iris_model_knn.pkl')
SPECIES_PATH = os.path.join(settings.BASE_DIR, "..", 'train_model', 'iris_species_names.pkl')

```

## Contoh GET list
Ambil daftar log (dengan dukungan pagination, ordering, dan search).

Contoh:
```bash
curl -X GET "http://<host>/api/v1/logs?page=1&page_size=10&ordering=-timestamp&search=setosa" \
    -H "Accept: application/json"
```

Contoh respons (DRF pagination):
```json
{
    "count": 42,
    "next": "http://<host>/api/v1/logs?page=2&page_size=10",
    "previous": null,
    "results": [
        {
            "id": 8,
            "sepal_length": 5.1,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2,
            "predicted_species": "setosa",
            "timestamp": "2025-10-16T11:49:59.897550Z"
        },
        {
            "id": 7,
            "sepal_length": 6.3,
            "sepal_width": 3.3,
            "petal_length": 6.0,
            "petal_width": 2.5,
            "predicted_species": "virginica",
            "timestamp": "2025-10-15T09:30:12.123456Z"
        }
    ]
}
```

## Contoh GET id = 1
Ambil satu log berdasarkan ID.

Contoh:
```bash
curl -X GET "http://<host>/api/v1/logs/1" \
    -H "Accept: application/json"
```

Contoh respons:
```json
{
    "id": 1,
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2,
    "predicted_species": "setosa",
    "timestamp": "2025-10-10T08:00:00.000000Z"
}
```

## Contoh PUT
Perbarui seluruh resource log (mengganti semua field). Gunakan PUT untuk mengganti lengkap; server mengembalikan objek yang diperbarui.

Contoh:
```bash
curl -X PUT "http://<host>/api/v1/logs/1" \
    -H "Content-Type: application/json" \
    -d '{"sepal_length":5.2,"sepal_width":3.6,"petal_length":1.5,"petal_width":0.2}'
```

Contoh respons (200 OK):
```json
{
    "id": 1,
    "sepal_length": 5.2,
    "sepal_width": 3.6,
    "petal_length": 1.5,
    "petal_width": 0.2,
    "predicted_species": "setosa",
    "timestamp": "2025-10-10T08:00:00.000000Z"
}
```

## Contoh DELETE
Hapus resource berdasarkan ID. Biasanya mengembalikan 204 No Content saat sukses.

Contoh:
```bash
curl -X DELETE "http://<host>/api/v1/logs/1"
```

Contoh respons sukses:
Status: 204 No Content

Contoh respons jika tidak ditemukan:
Status: 404 Not Found
{
    "detail": "Not found."
}

## Contoh POST (cURL)
curl -X POST "http://<host>/api/v1/logs" \
    -H "Content-Type: application/json" \
    -d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'

Contoh respons:
```json
{
  "id": 8,
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2,
  "predicted_species": "setosa",
  "timestamp": "2025-10-16T11:49:59.897550Z"
}
```
