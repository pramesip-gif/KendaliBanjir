import streamlit as st
import pandas as pd
from datetime import datetime

# Konfigurasi Halaman
st.set_page_config(page_title="Sistem Pantau Banjir", page_icon="🌊")

# Header
st.title("🌊 Sistem Pengendali & Pemantau Banjir")
st.markdown("Masukkan nilai debit air secara manual untuk menentukan status peringatan.")

# Sidebar untuk Input Data
st.sidebar.header("Input Data Manual")
debit_input = st.sidebar.number_input("Masukkan Debit Air (m³/s):", min_value=0.0, step=0.1)
lokasi = st.sidebar.selectbox("Pilih Lokasi Bendungan:", ["Bendungan A", "Bendungan B", "Pintu Air C"])

# Logika Penentuan Status
def cek_status(debit):
    if debit < 50:
        return "Normal", "✅", "Kondisi aman. Tetap pantau cuaca."
    elif 50 <= debit < 100:
        return "Waspada (Siaga 3)", "🟡", "Air mulai naik. Petugas harap bersiap."
    elif 100 <= debit < 150:
        return "Siaga (Siaga 2)", "🟠", "Himbauan evakuasi dini untuk warga bantaran sungai."
    else:
        return "Bahaya (Siaga 1)", "🔴", "EVAKUASI SEGERA! Potensi banjir besar."

status, ikon, pesan = cek_status(debit_input)

#---

### Tampilan Informasi Utama
col1, col2 = st.columns(2)

with col1:
    st.metric(label="Debit Air Saat Ini", value=f"{debit_input} m³/s")

with col2:
    st.subheader(f"Status: {ikon} {status}")

st.info(pesan)

# Simulasi Penyimpanan Data (Log)
st.subheader("📜 Log Riwayat Pemantauan")
data_log = {
    "Waktu": [datetime.now().strftime("%H:%M:%S")],
    "Lokasi": [lokasi],
    "Debit (m³/s)": [debit_input],
    "Status": [status]
}
df = pd.DataFrame(data_log)
st.table(df)

# Tips Penanganan
with st.expander("Lihat Protokol Keselamatan"):
    st.write("""
    1. Pastikan saluran air tidak tersumbat sampah.
    2. Siapkan tas siaga bencana (dokumen penting, obat, makanan).
    3. Pantau terus informasi dari BMKG dan pihak berwenang.
    """)