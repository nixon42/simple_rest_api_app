# 🌸 Kelompok 2 — Sistem Cerdas (Tugas 6)

REST API berbasis Django REST Framework untuk klasifikasi pelanggan churn. Tersedia satu endpoint utama untuk pencatatan data pengukuran dan prediksi kemungkinan churn menggunakan model DT yang sudah dilatih.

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
- Parameter (POST): `is_tv_subcriber`,`is_movie_package_subcriber`,`subscription_age`,`bill_avg`,`reamining_contract`,`service_failure_count`,`download_avg`,`upload_avg`, `download_over_limit`
- Menyimpan data ke database dan mengembalikan prediksi spesies dari model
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
- Pastikan model (file model yang diperlukan) ada pada path yang diharapkan oleh aplikasi. 