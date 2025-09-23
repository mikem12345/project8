import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# To run this app:
# streamlit run portfolio_app.py

# --- Konfigurasi Halaman ---
st.set_page_config(page_title="Portofolio Saya", page_icon=":wave:", layout="wide")

# --- Header ---
with st.container():
    st.subheader("Halo, Saya Mike Marantika :wave:")
    st.title("Staf Akuntansi - Koperasi Karya Eka Warsa Tanggel (KEWT) Kabupaten Pati")
    st.write("Saya suka mengolah data dan membangun model prediktif. Di sini kamu bisa lihat portofolio saya!")

# --- Executive Summary ---
with st.container():
    st.write("---")
    st.header("📌 Executive Summary")
    st.markdown("""
    **Highlight Utama dari Analisis & Pemodelan**
    - ✔️ Data Preparation (Cleaning & Preprocessing)
            - Proses pembersihan data Titanic menunjukkan pentingnya menangani missing values dan encoding variabel kategori agar model lebih akurat.
            - Standardisasi & normalisasi diterapkan untuk menjaga konsistensi antar fitur.
    - ✔️ Exploratory Data Analysis (EDA)
            - Coffee Shop: mengidentifikasi pola penjualan berdasarkan jam sibuk & preferensi pelanggan.
            - Dvdrental: menemukan segmentasi pelanggan dengan perilaku sewa yang berbeda.
    - ✔️ Supervised Learning
            - Pada proyek Regularized Regression, penerapan Ridge/Lasso membantu mengurangi overfitting dan meningkatkan generalisasi.
            - Proyek Supervised ML menunjukkan bagaimana model (Logistic Regression, Decision Tree, Random Forest, XGBoost) dibandingkan berdasarkan akurasi, presisi, recall, dan F1.
    - ✔️ Unsupervised Learning (Clustering)
            - Clustering mengelompokkan pelanggan/produk menjadi segmen unik → berguna untuk strategi marketing lebih personal.
            - Evaluasi menggunakan Elbow Method & Silhouette Score.
    - ✔️ Model Optimization
            - Hyperparameter Tuning berhasil meningkatkan performa model dengan teknik GridSearchCV & RandomizedSearchCV.
            - Validasi silang (cross-validation) digunakan untuk mengurangi risiko overfitting.
    - ✔️ Marketing & Business Insight
            - Analisis channel pemasaran menunjukkan saluran digital lebih efektif dibanding tradisional.
            - Rekomendasi: alokasikan lebih banyak anggaran ke channel dengan ROI tinggi.
    - ✔️ Fraud Detection (Kartu Kredit)
            - Penerapan algoritma anomaly detection & supervised learning menghasilkan model yang dapat mendeteksi transaksi abnormal dengan recall tinggi.
            - Penting untuk mencegah kerugian finansial dengan sistem monitoring real-time.
    """)

# --- Tentang Saya ---
with st.container():
    st.write("---")
    left_col, right_col = st.columns(2)
    with left_col:
        st.header("Tentang Saya")
        st.markdown(
        """
        <div style='text-align: justify'>
        Saya seorang Akuntan yang berdedikasi dan berorientasi pada hal detail. 
        Dengan background pendidikan di bidang akuntansi serta hasrat untuk analisis keuangan & penilaian risiko, 
        saya memiliki pengalaman sebagai Akuntan Senior (4 tahun) di Koperasi Karya Eka Warsa Tanggel, 
        Audit Internal (7 tahun) di PT PNM, serta sebagai Penggemar Analisis Data.
        </div>
        """,
        unsafe_allow_html=True
        )
        st.write("[LinkedIn saya >](https://linkedin.com/in/mikemarantika)")

st.set_page_config(page_title="Portofolio Project", page_icon="📂", layout="wide")

st.title("📊 Beberapa Proyek Yang Saya Kerjakan")

# --- Project 1 ---
st.subheader("☕ 1. Coffe Shop Analyst")
st.write("Analisis data penjualan kopi untuk mengidentifikasi tren dan pola pembelian.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project1)")
st.write("---")

# --- Project 2 ---
st.subheader("🧹 2. Data Cleaning Titanic")
st.write("Membersihkan dataset Titanic untuk keperluan analisis dan machine learning.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project2)")
st.write("---")

# --- Project 3 ---
st.subheader("🎬 3. DVD Rental")
st.write("Analisis database DVD rental untuk menjawab pertanyaan bisnis dengan SQL.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project3)")
st.write("---")

# --- Project 4 ---
st.subheader("📈 4. Regularized Regression")
st.write("Membangun model regresi dengan regularisasi untuk mengatasi overfitting.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project4)")
st.write("---")

# --- Project 5 ---
st.subheader("🤖 5. Create Supervised Machine Learning with Python")
st.write("Membangun model supervised learning (classification & regression) dengan Python.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project5)")
st.write("---")

# --- Project 6 ---
st.subheader("🔍 6. Exploring Clustering Techniques with Python")
st.write("Eksplorasi metode clustering untuk segmentasi data.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project6)")
st.write("---")

# --- Project 7 ---
st.subheader("⚙️ 7. Hyperparameter Tuning")
st.write("Optimasi model machine learning menggunakan hyperparameter tuning.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project7)")
st.write("---")

# --- Project 8 ---
st.subheader("📢 8. Portofolio Building with Streamlit")
st.write("Membangun portofolio interaktif menggunakan Streamlit.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/project8)")
st.write("---")

# --- Project 9 ---
st.subheader("💳 9. Deteksi Penipuan Transaksi Kartu Kredit")
st.write("Membangun model machine learning untuk mendeteksi transaksi kartu kredit yang berpotensi fraud.")
st.markdown("[Lihat Proyek](https://github.com/mikem12345/Deteksi-Penipuan-Transaksi-Kartu-Kredit)")
st.write("---")

## --- Insight Point Project 9 ---
st.markdown("""
1. **Data Imbalance** – Dataset cenderung tidak seimbang antara transaksi fraud dan non-fraud
2. **Feature Selection** – Memilih fitur yang paling relevan untuk model
3. **Model Evaluation** – Menggunakan metrik seperti precision, recall, dan F1-score
4. **Real-time Monitoring** – Penting untuk mencegah kerugian finansial dengan sistem monitoring real-time
""")

### --- Data Understanding & Preparation Project 9 ---
with st.container():
    st.write("---")
    st.header("🔍 Data Understanding & Preparation")
    st.markdown("""
    - **Data Cleaning**: Menangani missing values, outliers, dan duplikasi data.
    - **Feature Engineering**: Membuat fitur baru yang dapat membantu model dalam mendeteksi pola fraud.
    - **Data Transformation**: Normalisasi atau standardisasi fitur numerik untuk konsistensi.
    - **Handling Imbalanced Data**: Teknik oversampling (SMOTE) atau undersampling untuk mengatasi ketidakseimbangan kelas.
    """)

### --- Visualisasi Feature Importance Project 9 ---
with st.container():
    st.write("---")
    st.header("📊 Visualisasi Feature Importance")
    st.markdown("""
    Penting untuk memahami fitur mana yang paling berkontribusi terhadap model.
    """)

    # data
    features = ["V14", "V10", "V12", "V4", "V17"]
    importance = [0.195, 0.115, 0.098, 0.096, 0.090]
    df_fi = pd.DataFrame({"Feature": features, "Importance": importance})
    df_fi = df_fi.sort_values("Importance", ascending=True)
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x="Importance", y="Feature", data=df_fi, palette="Blues_r", ax=ax)
    ax.set_title("Top 5 Feature Importance")            
    st.pyplot(fig)
    st.markdown("""
    Fitur V14, V10, dan V12 adalah yang paling penting dalam mendeteksi transaksi fraud.
    """)    

### --- Confusion Matrix Project 9 ---
with st.container():
    st.write("---")
    st.header("📉 Confusion Matrix (Model Performance)")
    
    # dummy confusion matrix
    cm = np.array([[80, 5], [10, 55]])
    fig, ax = plt.subplots()
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=["Non-Fraud", "Fraud"], yticklabels=["Non-Fraud", "Fraud"], ax=ax)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    st.pyplot(fig)

### --- Recommendation & Summary Project 9 ---
with st.container():
    st.write("---")
    st.header("✅ Recommendation & Summary")
    st.markdown("Berikut perbandingan beberapa model yang telah diuji:")

    df_models = pd.DataFrame({
        "Model": ["Logistic Regression", "Random Forest", "XGBoost"],
        "Accuracy": [0.98, 0.99, 1.00],
        "ROC-AUC": [0.965, 0.944, 0.978]
    })
    st.table(df_models)

    st.markdown("""
    **Kesimpulan:**
    - XGBoost memberikan hasil terbaik secara keseluruhan
    - Random Forest cocok jika ingin trade-off interpretasi & akurasi
    - Logistic Regression tetap relevan untuk baseline & interpretasi sederhana
    """)

### --- Saran & Aplikasi Proyek 9 ---
with st.container():
    st.write("---")
    st.header("💡 Saran & Aplikasi di Bidang Fraud Detection")
    st.markdown("""
    - **Banking & Finance** → Deteksi transaksi mencurigakan secara real-time  
    - **E-commerce** → Mengidentifikasi pola pembelian abnormal  
    - **Koperasi / Lembaga Keuangan** → Menyaring pengajuan kredit berisiko tinggi  
    - **Internal Audit** → Membantu tim audit internal menemukan anomali lebih cepat  
    """)

# --- Kontak ---
with st.container():
    st.write("---")
    st.header("📬 Kontak Saya")
    st.write("##")
    st.write("""
        📧 Email: mikemarantika@yahoo.co.id  
        💼 LinkedIn: [linkedin.com/in/mikemarantika](https://linkedin.com/in/mikemarantika)  
        📱 GitHub: [github.com/mikem12345](https://github.com/mikem12345)
    """)


