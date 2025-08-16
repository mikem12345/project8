import streamlit as st

# --- Konfigurasi Halaman ---
st.set_page_config(page_title="Portofolio Saya", page_icon=":wave:", layout="wide")

# --- Header ---
with st.container():
    st.subheader("Halo, Saya Mike Marantika :wave:")
    st.title("Staf Akuntansi - Koperasi Karya Eka Warsa Tanggel (KEWT) " \
    "Kabupaten Pati")
    st.write("Saya suka mengolah data dan membangun model prediktif. Di sini kamu bisa lihat portofolio saya!")

# --- Tentang Saya ---
with st.container():
    st.write("---")
    left_col, right_col = st.columns(2)
    with left_col:
        st.header("Tentang Saya")
        st.markdown(
    """
    <div style='text-align: justify'>
            Saya seorang Akuntan yang berdedikasi dan berorientasi pada hal detail. Dengan background pendidikan yang kuat di bidang akuntansi serta hasrat untuk analisis keuangan dan penilaian risiko, sangat analitis dengan pengalaman sebagai Akuntan Senior di Koperasi Karya Eka Warsa Tanggel dengan 4 tahun pengalaman, Audit Internal dengan 7 tahun pengalaman di PT PNM, dan Seorang Penggemar Analis Data.
    </div>
    """,
    unsafe_allow_html=True
        )
        st.write("[LinkedIn saya >](https://linkedin.com/in/mikemarantika)")

# --- Proyek-Proyek ---
with st.container():
    st.write("---")
    st.header("Beberapa Proyek Yang Saya Kerjakan")
    st.write("##")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📊 Coffe Sales Analisis")
        st.write("Mengidentifikasi tren dan pola pembelian kopi untuk menyusun strategi berbasis data dalam meningkatkan pendapatan")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project1)")

    with col2:
        st.subheader("📊 Data Cleaning")
        st.write("Membersihkan dan mempersiapkan data untuk analisis lebih lanjut.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project2)")

    col3, col4 = st.columns(2)
    with col3:
        st.subheader("📊 Advanced SQL Queries")
        st.write("Membuat kueri SQL yang kompleks untuk analisis data yang lebih mendalam.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project3)")

    with col4:
        st.subheader("📊 Regression with Regularization")
        st.write("Membangun model regresi dengan teknik regularisasi untuk meningkatkan akurasi.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project4)")

    col5, col6 = st.columns(2)
    with col5:
        st.subheader("📊 Exploring Machine Learning Models with Python: Advanced Classification Techniques")
        st.write("Menerapkan teknik klasifikasi lanjutan menggunakan berbagai algoritma pembelajaran mesin.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project5)")

    with col6:
        st.subheader("📊 Machine Learning Exploring Clustering Techniques with Python")
        st.write("Menerapkan teknik clustering untuk mengelompokkan data.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project6)")

    col7, col8 = st.columns(2)
    with col7:
        st.subheader("📊 Hyperparameter Tuning with Python")
        st.write("Menerapkan teknik tuning hyperparameter untuk meningkatkan kinerja model.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project7)")

    with col8:
        st.subheader("📊 Portofolio Building with Streamlit")
        st.write("Menerapkan teknik untuk membangun portofolio interaktif menggunakan Streamlit.")
        st.write("[Lihat Proyek](https://github.com/mikem12345/project8)")

# --- Kontak ---
with st.container():
    st.write("---")
    st.header("Kontak Saya")
    st.write("##")
    st.write("""
        📧 Email: mikemarantika@yahoo.co.id
        💼 LinkedIn: https://linkedin.com/in/mikemarantika
        📱 GitHub: https://github.com/mikem12345
    """)

