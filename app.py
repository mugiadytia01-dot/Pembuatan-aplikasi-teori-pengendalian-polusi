import streamlit as st
import pandas as pd
import io
import os
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Pembuatan Aplikasi Teori", 
    layout="wide"
)

# ==========================================
# 2. HEADER SECTION DENGAN LOGO (DIBENARKAN)
# ==========================================
col1, col2 = st.columns([1.5, 8.5])

# Menentukan jalur pasti (absolute path) ke folder script ini berada
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "logo_unisba.png")

with col1:
    # Mengecek apakah file logo_unisba.png ada di folder app.py
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, use_container_width=True)
    else:
        # Jika file belum ditemukan, tampilkan info lokasi pencarian
        st.warning("⚠️ Logo belum ditemukan.")
        st.caption(f"Pastikan file `logo_unisba.png` ada di:\n`{LOGO_PATH}`")

with col2:
    st.markdown("# Analisis Instrumen Ekonomi dalam Pengendalian Polusi: Studi Kasus Pajak $NO_x$ Swedia")
    
    sub_col1, sub_col2 = st.columns([1, 1])
    with sub_col1:
        st.markdown("### Ekonomi Pembangunan")
    with sub_col2:
        st.markdown("Dosen Pengampu: Yukha Sundaya")
    
    st.markdown("Dikembangkan Oleh: Muhamad Bagya Adytia (10090224006)")

st.divider()

# ==========================================
# 3. PENJELASAN TEORI & DATA DUMMY PESAING
# ==========================================
st.title("🏭 Simulasi Kebijakan Lingkungan: Pajak $NO_x$ Swedia")
st.markdown("""
Aplikasi ini menyimulasikan kebijakan pajak lingkungan untuk emisi Nitrogen Oksida ($NO_x$) berdasarkan **Bab 14 Buku Tietenberg**. 
Sistem ini menggunakan mekanisme **Refunded Emission Payment**, di mana pendapatan pajak dikembalikan kepada industri berdasarkan proporsi energi bersih yang mereka produksi.
""")

# Data statis untuk 2 pabrik pesaing
data_pesaing = {
    "Nama Pabrik": ["Pabrik 2 (Pesaing)", "Pabrik 3 (Pesaing)"],
    "Emisi NOx (Ton)": [50, 80],
    "Produksi Energi (MWh)": [400, 700]
}
df_pesaing = pd.DataFrame(data_pesaing)

# ==========================================
# 4. SIDEBAR: INPUT PENGGUNA (SIMULATOR)
# ==========================================
st.sidebar.header("🎛️ Panel Kontrol Manajer Pabrik")
st.sidebar.markdown("Atur parameter operasional Pabrik Anda:")

emisi_user = st.sidebar.slider("Tingkat Emisi NOx (Ton)", min_value=10, max_value=150, value=40, step=5)
energi_user = st.sidebar.slider("Kapasitas Produksi Energi (MWh)", min_value=100, max_value=1000, value=600, step=50)

st.sidebar.markdown("---")
st.sidebar.markdown("**Variabel Pembiayaan & Kebijakan**")
investasi_teknologi = st.sidebar.slider("Biaya Investasi Filter Polusi ($)", min_value=0, max_value=200000, value=50000, step=10000)
tarif_pajak = st.sidebar.number_input("Tarif Pajak per Ton NOx ($)", value=5000, step=500)

# Kalkulasi Matematika
total_emisi = emisi_user + df_pesaing["Emisi NOx (Ton)"].sum()
total_energi = energi_user + df_pesaing["Produksi Energi (MWh)"].sum()
total_pajak_negara = tarif_pajak * total_emisi

pajak_dibayar_user = tarif_pajak * emisi_user
proporsi_energi_user = energi_user / total_energi
refund_diterima_user = total_pajak_negara * proporsi_energi_user

# Penambahan variabel investasi ke dalam perhitungan laba bersih
net_profit = refund_diterima_user - pajak_dibayar_user - investasi_teknologi

# ==========================================
# 5. TAMPILAN UTAMA & PENJABARAN RUMUS
# ==========================================
col_sim1, col_sim2 = st.columns([1, 1])

with col_sim1:
    st.subheader("🧮 Memahami Persamaan Kebijakan")
    st.markdown("Laba bersih perusahaan ($\pi$) didapatkan dari total *refund* dikurangi kewajiban pajak dan biaya investasi teknologi ($C$)")
    
    # Menampilkan rumus format LaTeX ala buku teks
    st.latex(r"\pi = \left[ \left( t \cdot \sum E \right) \cdot \left( \frac{Q_i}{\sum Q} \right) \right] - (t \cdot E_i) - C")
    
    st.markdown("Dengan nilai parameter saat ini:")
    st.markdown(f"""
    * **$t$ (Tarif Pajak):** ${tarif_pajak:,.0f}
    * **$\sum E$ (Total Emisi Industri):** {total_emisi} Ton
    * **$\sum Q$ (Total Energi Industri):** {total_energi} MWh
    * **$E_i$ (Emisi Pabrik Anda):** {emisi_user} Ton
    * **$Q_i$ (Energi Pabrik Anda):** {energi_user} MWh
    * **$C$ (Biaya Investasi):** ${investasi_teknologi:,.0f}
    """)
    
    st.markdown(f"Maka, laju margin keuntungan ($\pi$) pabrik Anda saat ini adalah:")
    st.markdown(f"**[{total_pajak_negara:,.0f} × ({energi_user} / {total_energi})] - {pajak_dibayar_user:,.0f} - {investasi_teknologi:,.0f} = ${net_profit:,.0f}**")

with col_sim2:
    st.subheader("💰 Dasbor Keuangan Pabrik Anda")
    
    # Kotak metrik dinamis
    metrik1, metrik2 = st.columns(2)
    metrik1.metric(label="Pajak yang Dibayarkan", value=f"${pajak_dibayar_user:,.0f}")
    metrik2.metric(label="Pengembalian Dana (Refund)", value=f"${refund_diterima_user:,.0f}", delta=f"Porsi: {proporsi_energi_user*100:.1f}%")
    
    st.divider()
    
   # Output Keputusan Strategis
    if net_profit > 0:
        st.success(f"🎉 **STRATEGI BERHASIL!** Meskipun Anda berinvestasi **\${investasi_teknologi:,.0f}** pada teknologi bersih, pabrik Anda sangat efisien. Anda meraup keuntungan bersih dari regulasi ini sebesar **\${net_profit:,.0f}**.")
    elif net_profit < 0:
        st.error(f"⚠️ **STRATEGI GAGAL!** Emisi pabrik Anda terlalu tinggi atau biaya investasi tidak tertutupi oleh porsi energi. Anda menelan kerugian bersih sebesar **\${abs(net_profit):,.0f}**.")
    else:
        st.warning("⚖️ **BREAK-EVEN!** Tidak ada untung maupun rugi finansial dari kebijakan ini.")

st.divider()

# ==========================================
# GRAFIK SIMULASI (GAYA MATPLOTLIB)
# ==========================================
st.markdown("### 📊 Kurva Profitabilitas vs Tingkat Emisi")
st.write("Grafik di bawah ini memproyeksikan potensi keuntungan atau kerugian Pabrik Anda jika Anda mengubah tingkat emisi, dengan asumsi variabel lain (energi dan pesaing) konstan.")

# 1. Membuat rentang data simulasi emisi (dari 0 hingga 150 ton)
rentang_emisi = np.linspace(0, 150, 100)
profit_simulasi = []

# 2. Menghitung profit untuk setiap titik emisi
for e_sim in rentang_emisi:
    tot_emisi_sim = e_sim + df_pesaing["Emisi NOx (Ton)"].sum()
    tot_pajak_sim = tarif_pajak * tot_emisi_sim
    refund_sim = tot_pajak_sim * proporsi_energi_user
    pajak_dibayar_sim = tarif_pajak * e_sim
    profit_s = refund_sim - pajak_dibayar_sim - investasi_teknologi
    profit_simulasi.append(profit_s)

# 3. Menggambar Grafik
fig, ax = plt.subplots(figsize=(10, 4))

# Membuat garis utama
ax.plot(rentang_emisi, profit_simulasi, color="black", linewidth=2, label="Garis Keuntungan")

# Membuat batas titik impas (Break-even line di angka 0)
ax.axhline(0, color="gray", linestyle="--", linewidth=1)

# Mewarnai area di bawah garis
ax.fill_between(rentang_emisi, profit_simulasi, 0, where=(np.array(profit_simulasi) >= 0), color="lightblue", alpha=0.5)
ax.fill_between(rentang_emisi, profit_simulasi, 0, where=(np.array(profit_simulasi) < 0), color="lightcoral", alpha=0.5)

# Menambahkan Titik Kondisi Saat Ini (Titik Hijau besar)
warna_titik = "green" if net_profit >= 0 else "red"
ax.scatter([emisi_user], [net_profit], color=warna_titik, s=150, zorder=5, label="Kondisi Saat Ini")

# Format tampilan grafik agar rapi seperti di contoh
ax.set_title("Hubungan Tingkat Emisi dan Laba Bersih", fontsize=12)
ax.set_xlabel("Tingkat Emisi NOx Pabrik (Ton)", fontsize=10)
ax.set_ylabel("Laba Bersih ($)", fontsize=10)
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend()

# Menampilkan ke Streamlit
st.pyplot(fig)

# ==========================================
# 6. DATA SEKUNDER & VISUALISASI
# ==========================================
st.subheader("📉 Analisis Empiris: Keberhasilan Pajak $NO_x$ Swedia (1992-2007)")
st.write("Visualisasi ini membuktikan bahwa mekanisme pasar (*Market-Based Instrument*) mendorong perusahaan memisahkan (*decoupling*) pertumbuhan produksi dari peningkatan polusi.")

csv_data = """Tahun,Produksi_Energi_GWh,Total_Emisi_NOx_Ton,Intensitas_Emisi_kg_per_MWh
1992,37500,15300,0.41
1993,39000,13000,0.33
1995,43000,12500,0.29
1997,46000,11800,0.26
2000,53000,11500,0.22
2003,58000,11300,0.19
2005,62000,11000,0.18
2007,67000,10500,0.16"""

df_nox = pd.read_csv(io.StringIO(csv_data))
df_nox.set_index("Tahun", inplace=True)

col_grafik1, col_grafik2 = st.columns(2)

with col_grafik1:
    st.markdown("**Tren Produksi Energi Nasional (GWh)**")
    st.line_chart(df_nox["Produksi_Energi_GWh"], color="#28a745") 

with col_grafik2:
    st.markdown("**Tren Intensitas Emisi (kg/MWh)**")
    st.line_chart(df_nox["Intensitas_Emisi_kg_per_MWh"], color="#dc3545") 

# ==========================================
# 7. SUMBER VALIDITAS (FOOTER)
# ==========================================
with st.expander("Lihat Referensi Data"):
    st.caption("1. **Data Historis (Grafik):** Diolah dari laporan resmi *Swedish Environmental Protection Agency (Naturvårdsverket)* mengenai evaluasi kebijakan *The Swedish NOx Charge*.")
    st.caption("2. **Persamaan Matematis:** Diadaptasi dari prinsip *Cost-Effective Policy* dalam *Environmental and Natural Resource Economics* oleh Tom Tietenberg.")

# Footer Sidebar (Kiri Bawah)
st.sidebar.markdown("---")
st.sidebar.caption("FEB UNISBA | Ekonomi Sumber Daya Alam")

# Footer Halaman Utama (Tengah Bawah)
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align: center; color: #888888; font-size: 0.85rem;'>"
    "Ekonomi Pembangunan Unisba. 2026"
    "</p>", 
    unsafe_allow_html=True
)