import streamlit as st
import pandas as pd
import plotly.express as px

# ===============================
# CONFIG
# ===============================
st.set_page_config(page_title="Bike Sharing Dashboard", layout="wide")

# ===============================
# LOAD DATA
# ===============================
df = pd.read_csv("main_data.csv")
df["dteday"] = pd.to_datetime(df["dteday"])

# ===============================
# TITLE
# ===============================
st.title("🚲 Bike Sharing Dashboard")
st.markdown("Dashboard ini menampilkan analisis penyewaan sepeda berdasarkan faktor lingkungan, waktu, dan tipe pengguna.")

st.divider()

# ===============================
# SIDEBAR FILTER
# ===============================
st.sidebar.header("🔍 Filter Data")

year = st.sidebar.selectbox("Pilih Tahun", [2011, 2012])

season = st.sidebar.multiselect(
    "Pilih Season",
    df["season"].unique(),
    default=df["season"].unique()
)

filtered_df = df[
    (df["yr"] == (year - 2011)) &
    (df["season"].isin(season))
]

# ===============================
# KPI
# ===============================
st.subheader("📊 Ringkasan Data")

col1, col2, col3 = st.columns(3)

col1.metric("Total Penyewaan", int(filtered_df["cnt"].sum()))
col2.metric("Rata-rata Penyewaan", round(filtered_df["cnt"].mean(), 2))
col3.metric("Penyewaan Maksimum", int(filtered_df["cnt"].max()))

st.divider()

# ===============================
# GRAFIK 1
# ===============================
st.subheader("📊 Pengaruh Suhu terhadap Penyewaan")

fig1 = px.scatter(
    filtered_df,
    x="temp",
    y="cnt",
    color="season",
    size="cnt",
    title="Hubungan Suhu dan Jumlah Penyewaan"
)

st.plotly_chart(fig1, use_container_width=True)

# ===============================
# GRAFIK 2
# ===============================
st.subheader("📈 Tren Penyewaan per Bulan")

monthly = filtered_df.groupby("mnth")["cnt"].mean().reset_index()

fig2 = px.line(
    monthly,
    x="mnth",
    y="cnt",
    markers=True,
    title="Tren Penyewaan Sepeda"
)

st.plotly_chart(fig2, use_container_width=True)

# ===============================
# GRAFIK 3
# ===============================
st.subheader("👥 Perbandingan Tipe Pengguna")

user_data = filtered_df[["casual", "registered"]].sum().reset_index()
user_data.columns = ["Tipe Pengguna", "Jumlah"]

fig3 = px.bar(
    user_data,
    x="Tipe Pengguna",
    y="Jumlah",
    color="Tipe Pengguna",
    title="Perbandingan Pengguna"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ===============================
# INSIGHT OTOMATIS
# ===============================
st.subheader("📌 Insight Otomatis")

avg_cnt = filtered_df["cnt"].mean()

if avg_cnt > 4500:
    st.success("Tingkat penyewaan tergolong tinggi pada periode yang dipilih.")
elif avg_cnt > 3000:
    st.info("Tingkat penyewaan berada pada kategori sedang.")
else:
    st.warning("Tingkat penyewaan tergolong rendah.")

# Insight cuaca
weather_avg = filtered_df.groupby("weathersit")["cnt"].mean()

best_weather = weather_avg.idxmax()
worst_weather = weather_avg.idxmin()

st.markdown(f"""
- Penyewaan tertinggi terjadi pada kondisi cuaca kategori **{best_weather}**
- Penyewaan terendah terjadi pada kondisi cuaca kategori **{worst_weather}**
""")

st.divider()

# ===============================
# REKOMENDASI
# ===============================
st.subheader("🚀 Rekomendasi Action Item")

st.markdown("""
Berdasarkan hasil analisis data, berikut beberapa rekomendasi yang dapat dilakukan:

- 📈 Menambah jumlah sepeda pada periode dengan tingkat penyewaan tinggi.
- 🌦️ Menyusun strategi khusus saat kondisi cuaca buruk untuk menjaga permintaan.
- 🕒 Mengoptimalkan distribusi sepeda pada waktu dan bulan dengan permintaan tinggi.
- 🎯 Meningkatkan promosi untuk pengguna kasual, terutama pada akhir pekan.
- 🔧 Mempertahankan dan meningkatkan layanan bagi pengguna terdaftar sebagai pengguna utama.
""")