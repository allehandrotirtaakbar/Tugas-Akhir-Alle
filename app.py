import streamlit as st
import pandas as pd

# Load CSS (tampilannya saya bagusin dikit pak hehe)
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Judul Aplikasi
st.title("Web App Sorting dan Searching")

# Membaca data CSV
df = pd.read_csv("data.csv")

# Menampilkan Data
st.subheader("Data Awal")
st.dataframe(df, 
             use_container_width=True,
             height=400
)

# Pencarian
st.subheader("Searching")

keyword = st.text_input("Cari Data")
if keyword:
    hasil = df[
        df["Nama"].str.contains(keyword, case=False) |
        df["Jurusan"].str.contains(keyword, case=False)
    ]
    st.dataframe(hasil)

# Sorting 
kolom = st.selectbox(
    "Pilih Kolom",
    df.columns
)
urutan = st.radio(
    "Urutan",
    ["Ascending", "Descending"],
    horizontal=True
)
ascending = True if urutan == "Ascending" else False

sorted_df = df.sort_values(
    by=kolom,
    ascending=ascending
)
st.dataframe(sorted_df)




