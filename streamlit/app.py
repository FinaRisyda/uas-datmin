
import streamlit as st
import pandas as pd
from pathlib import Path

# Lokasi folder dataset dan hasil analisis
LOKASI_DATA = Path(__file__).resolve().parent.parent

# Pengaturan halaman
st.set_page_config(
    page_title="Dashboard Data Mining",
    layout="wide"
)

st.title("Dashboard Association Rules Analysis")
st.write("Analisis kombinasi program iklan TV Kawanua.")

# Menu navigasi
menu = st.sidebar.selectbox(
    "Pilih Halaman",
    [
        "Data dan EDA",
        "Rekomendasi Paket Iklan",
        "Aturan Asosiasi"
    ]
)

# ==========================================
# HALAMAN 1: DATA DAN EDA
# ==========================================

if menu == "Data dan EDA":

    st.header("Data dan Exploratory Data Analysis")

    file_data = LOKASI_DATA / "FP-DM-X-00-DATASET.csv"

    df = pd.read_csv(
        file_data,
        sep=";",
        encoding="utf-8-sig",
        dtype=str
    )

    col1, col2 = st.columns(2)

    col1.metric("Jumlah Data", f"{len(df):,}")
    col2.metric("Jumlah Program", df["nama_program"].nunique())

    st.subheader("Data Dataset")

    st.dataframe(
        df.head(20),
        use_container_width=True
    )


# ==========================================
# HALAMAN 2: REKOMENDASI PAKET IKLAN
# ==========================================

elif menu == "Rekomendasi Paket Iklan":

    st.header("Rekomendasi Kombinasi Paket Iklan")

    file_paket = LOKASI_DATA / "rekomendasi_paket.csv"

    data_paket = pd.read_csv(file_paket)

    st.write(
        "Kandidat paket iklan berdasarkan hasil "
        "Association Rules Analysis."
    )

    st.dataframe(
        data_paket,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Interpretasi Hasil")

    for _, row in data_paket.iterrows():

        st.markdown(f"**{row['Paket']}**")

        st.write(
            f"Jumlah transaksi: {row['Jumlah Transaksi']} | "
            f"Jumlah pengiklan: {row['Jumlah Pengiklan']}"
        )

        st.write(
            f"Confidence: {row['Confidence']:.2%} | "
            f"Lift: {row['Lift']:.4f}"
        )

        st.write(
            f"Hasil uji tanpa IK0046: "
            f"{row['Hasil Uji Tanpa IK0046']}"
        )

        st.divider()


# ==========================================
# HALAMAN 3: ATURAN ASOSIASI
# ==========================================

elif menu == "Aturan Asosiasi":

    st.header("Hasil Association Rules")

    file_aturan = LOKASI_DATA / "aturan_rekomendasi.csv"

    data_aturan = pd.read_csv(file_aturan)

    st.write(
        "Berikut hasil aturan asosiasi yang telah melalui "
        "proses penyaringan."
    )

    # Ringkasan hasil
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Jumlah Aturan",
        len(data_aturan)
    )

    col2.metric(
        "Confidence ≥ 80%",
        len(data_aturan[data_aturan["confidence"] >= 0.80])
    )

    col3.metric(
        "Lift > 1",
        len(data_aturan[data_aturan["lift"] > 1])
    )

    # Tabel aturan asosiasi
    st.subheader("Tabel Aturan Asosiasi")

    kolom_tampil = [
        "antecedents",
        "consequents",
        "support",
        "confidence",
        "lift",
        "jumlah_transaksi",
        "jumlah_pengiklan"
    ]

    st.dataframe(
        data_aturan[kolom_tampil],
        use_container_width=True,
        hide_index=True
    )

    # Grafik 10 aturan dengan transaksi terbanyak
    st.divider()

    st.subheader("10 Aturan dengan Jumlah Transaksi Terbanyak")

    data_transaksi = data_aturan.sort_values(
        by="jumlah_transaksi",
        ascending=False
    ).head(10).copy()

    data_transaksi["Aturan"] = (
        data_transaksi["antecedents"]
        + " → "
        + data_transaksi["consequents"]
    )

    st.bar_chart(
        data_transaksi.set_index("Aturan")["jumlah_transaksi"],
        horizontal=True
    )

    # Grafik 10 aturan dengan lift tertinggi
    st.subheader("10 Aturan dengan Lift Tertinggi")

    data_lift = data_aturan.sort_values(
        by="lift",
        ascending=False
    ).head(10).copy()

    data_lift["Aturan"] = (
        data_lift["antecedents"]
        + " → "
        + data_lift["consequents"]
    )

    st.bar_chart(
        data_lift.set_index("Aturan")["lift"],
        horizontal=True
    )
