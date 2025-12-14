import streamlit as st
import requests
import json
import pandas as pd

st.set_page_config(layout="centered")
st.title("🌷 API Prediksi pelanggan churn")
st.markdown("""
<div style="text-align:center">
<h2>🌸 Kelompok 2 — Sistem Cerdas (UAS)</h2>
<p><strong>Anggota:</strong></p>
<ul style="list-style:none; padding-left:0;">
    <li>🧑‍💻 <strong>Alief Cahyo Utomo</strong> — 2113030101</li>
    <li>👩‍💻 <strong>Tri Vera Wahyuningsih</strong> — 2313030139</li>
    <li>👩‍🎓 <strong>Annisa Tian Firdaus</strong> — 2313030030</li>
    <li>🧑‍🎓 <strong>Aura Sevryan</strong> — 2113030025</li>
    <li>🧑‍🔬 <strong>Dema Dana Chanso</strong> — 2313030044</li>
    <li>🧑‍🏫 <strong>Mahfud Hasyim Al Husin</strong> — 2313030112</li>
</ul>
<p>✨ Aplikasi frontend sederhana menggunakan Streamlit yang berinteraksi dengan backend Django REST Framework.</p>
<p>🔧 Ubah kolom <em>REST API</em> jika backend berjalan di alamat berbeda.</p>
</div>
""", unsafe_allow_html=True)
st.subheader("Masukkan Data untuk melakukan prediksi.")

# Base URL API Backend Anda (pastikan dev server Django berjalan di port 8000)
# Editable melalui UI — ubah jika backend berjalan di URL berbeda
default_base = "http://127.0.0.1:8000/api/v1/logs/"
BASE_API = st.text_input('REST API', value=default_base)

LOGS_URL = BASE_API

# Membuat Form Input
with st.form("data_form"):
    # Input fitur dengan widget number_input yang otomatis elegan
    is_tv_subcriber = st.selectbox('Apakah pelanggan berlangganan TV?', options=[
                                   0, 1], format_func=lambda x: 'Ya' if x == 1 else 'Tidak', index=0)
    is_movie_package_subcriber = st.selectbox('Apakah pelanggan berlangganan paket movie?', options=[
                                              0, 1], format_func=lambda x: 'Ya' if x == 1 else 'Tidak', index=0)
    subscription_age = st.number_input(
        'Berapa tahun telah berlangganan?', min_value=0.0, value=0.3, step=0.1)
    bill_avg = st.number_input(
        'Rata-rata tagihan dalam 3 bulan terakhr (0-20 rendah, 20-40 sedang, >40 tinggi)', min_value=0.0, value=10.0, step=1.0)
    reamining_contract = st.number_input(
        'Sisa kontrak (dalam tahun)', min_value=0.0, value=2.0, step=0.1)
    service_failure_count = st.number_input(
        'Menghubungi CS dalam 3 bulan terakhir', min_value=0, value=3, step=1)
    download_avg = st.number_input(
        'Rata-rata kecepatan unduh 3 bulan (Mbps)', min_value=0.0, value=0.0, step=0.1)
    upload_avg = st.number_input(
        'Rata-rata kecepatan unggah 3 bulan (Mbps)', min_value=0.0, value=0.0, step=0.1)
    download_over_limit = st.number_input(
        'Jumlah kali melebihi FUP', min_value=0, value=0, step=1)
    
    # Tombol Submit
    submitted = st.form_submit_button("Prediksi Churn")

# Logika Pemanggilan API
if submitted:
    # 1. Siapkan data JSON sesuai format API backend (FastAPI/DRF)
    payload = {
        'is_tv_subcriber': is_tv_subcriber,
        'is_movie_package_subcriber': is_movie_package_subcriber,
        'subscription_age': subscription_age,
        'bill_avg': bill_avg,
        'reamining_contract': reamining_contract,
        'service_failure_count': service_failure_count,
        'download_avg': download_avg,
        'upload_avg': upload_avg,
        'download_over_limit': download_over_limit
    }
    
    # 2. Panggil API dengan requests
    try:
        # POST to logs endpoint — viewset will compute prediction in perform_create
        response = requests.post(LOGS_URL, json=payload, timeout=5)

        if response.status_code in (200, 201):
            result = response.json()
            # viewset returns created IrisPredictionLog with 'predicted_species' and 'id'
            prediksi = result.get('predicted_churn')
            log_id = result.get('id') or result.get('log_id')

            st.success(
                f"✅ **HASIL PREDIKSI:** Pelanggan ini kemungkinan besar akan **{'PUTUS (CHURN)' if prediksi else 'TIDAK PUTUS'}**")
            if log_id:
                st.info(f"Log disimpan dengan id: {log_id}")

            # Tampilkan data yang dikirim/diterima (opsional)
            st.markdown("---")
            st.dataframe(pd.DataFrame([
                {**payload, 'predicted_churn': prediksi, 'log_id': log_id}
            ]))

        else:
            st.error(f"⚠️ Gagal memanggil API. Status code: {response.status_code}. Detail: {response.text}")
    
    except requests.exceptions.ConnectionError:
        st.error("❌ Koneksi gagal. Pastikan API backend berjalan di URL yang benar!")
    except requests.exceptions.Timeout:
        st.error("❌ Request timeout. Pastikan backend merespon cepat atau cek koneksi.")


st.markdown('---')
st.header('📚 Prediction Logs')

# Controls for logs
col1, col2 = st.columns([1, 3])
with col1:
    if st.button('Refresh logs'):
        pass  # handled below by always fetching
    delete_id = st.number_input('ID untuk hapus (kosong = tidak ada)', min_value=0, value=0, step=1)
    if delete_id:
        if st.button('Hapus log'):
            try:
                del_resp = requests.delete(f"{LOGS_URL}{delete_id}/", timeout=5)
                if del_resp.status_code in (200, 204):
                    st.success(f"Log {delete_id} berhasil dihapus")
                else:
                    st.error(f"Gagal menghapus log {delete_id}. Status: {del_resp.status_code}. {del_resp.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Error saat menghapus: {e}")

with col2:
    st.write('Klik Refresh logs untuk memuat ulang. Anda dapat menghapus entri dengan memasukkan ID dan menekan Hapus log.')

# Fetch and display logs
try:
    logs_resp = requests.get(LOGS_URL, timeout=5)
    if logs_resp.status_code == 200:
        logs = logs_resp.json()
        if isinstance(logs, dict) and 'results' in logs:
            # paginated response
            df = pd.DataFrame(logs['results'])
        else:
            df = pd.DataFrame(logs)

        if not df.empty:
            # format timestamp column if present
            if 'timestamp' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
            st.dataframe(df.sort_values('timestamp', ascending=False) if 'timestamp' in df.columns else df)
        else:
            st.info('Tidak ada log prediksi.')
    else:
        st.error(f"Gagal memuat logs. Status: {logs_resp.status_code}. {logs_resp.text}")
except requests.exceptions.RequestException as e:
    st.error(f"Gagal memuat logs: {e}")