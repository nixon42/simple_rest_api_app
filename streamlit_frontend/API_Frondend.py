import streamlit as st
import requests
import json
import pandas as pd

st.set_page_config(layout="centered")
st.title("🌷 API Klasifikasi Spesies Bunga Iris")
st.markdown("""
<div style="text-align:center">
<h2>🌸 Kelompok 2 — Sistem Cerdas (Tugas 6)</h2>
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
st.subheader("Masukkan empat pengukuran bunga untuk mendapatkan prediksi.")

# Base URL API Backend Anda (pastikan dev server Django berjalan di port 8000)
# Editable melalui UI — ubah jika backend berjalan di URL berbeda
default_base = "http://127.0.0.1:8000/api/v1/logs/"
BASE_API = st.text_input('REST API', value=default_base)

LOGS_URL = BASE_API

# Membuat Form Input
with st.form("iris_form"):
    # Input fitur dengan widget number_input yang otomatis elegan
    sl = st.number_input('Sepal Length (cm)', min_value=0.0, max_value=10.0, value=5.1, step=0.1)
    sw = st.number_input('Sepal Width (cm)', min_value=0.0, max_value=10.0, value=3.5, step=0.1)
    pl = st.number_input('Petal Length (cm)', min_value=0.0, max_value=10.0, value=1.4, step=0.1)
    pw = st.number_input('Petal Width (cm)', min_value=0.0, max_value=10.0, value=0.2, step=0.1)
    
    # Tombol Submit
    submitted = st.form_submit_button("Prediksi Spesies")

# Logika Pemanggilan API
if submitted:
    # 1. Siapkan data JSON sesuai format API backend (FastAPI/DRF)
    payload = {
        "sepal_length": sl,
        "sepal_width": sw,
        "petal_length": pl,
        "petal_width": pw
    }
    
    # 2. Panggil API dengan requests
    try:
        # POST to logs endpoint — viewset will compute prediction in perform_create
        response = requests.post(LOGS_URL, json=payload, timeout=5)

        if response.status_code in (200, 201):
            result = response.json()
            # viewset returns created IrisPredictionLog with 'predicted_species' and 'id'
            species = result.get('predicted_species') or result.get('species_prediction') or result.get('predicted')
            log_id = result.get('id') or result.get('log_id')

            st.success(f"✅ **HASIL PREDIKSI:** Spesies bunga ini kemungkinan besar adalah **{str(species).upper()}**")
            if log_id:
                st.info(f"Log disimpan dengan id: {log_id}")

            # Tampilkan data yang dikirim/diterima (opsional)
            st.markdown("---")
            st.dataframe(pd.DataFrame([{
                'sepal_length': sl,
                'sepal_width': sw,
                'petal_length': pl,
                'petal_width': pw,
                'predicted_species': species
            }]))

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