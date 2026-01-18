import streamlit as st
import pandas as pd
import plotly.express as px
import io
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

# --- 1. DATASET LENGKAP ---
csv_data = """Nama;Jenis Kelamin;Tingkat Semester;Program Studi/Jurusan;Berapa lama Anda menggunakan Media Sosial dalam sehari?;Berapa lama Anda tidur dalam sehari?;Apakah Anda merasa prestasi akademik (IPK) Anda baik?;Apakah penggunaan Media Sosial dapat mempengaruhi prestasi akademik Anda?;Platform Media Sosial apa yang paling sering Anda gunakan?;Apakah penggunaan Media Sosial berpengaruh terhadap jam tidur Anda?
Siti Rahmah Basri;Perempuan;3;Teknik Informatika;Lebih dari 2 jam;Kurang dari 6 jam;Tidak;Iya;TikTok;Ya
Nadya Elfareta Azarin;Perempuan;3;Teknik Informatika;Lebih dari 2 jam;Kurang dari 6 jam;Tidak;Iya;TikTok;Ya
Ni Wayan Erdiani;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;TikTok;Ya
Nurul Aulia ;Perempuan;3;Teknik informatika;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Tiktok;Ya
Dinda;Perempuan;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Nadya Elfareta Azarin;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Ayustina;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Rangga;Laki-Laki;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;WhatsApp;Ya
Arya Dwinata Mustapa ;Laki-Laki;3;Teknik informatika ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Alfi Zahrah Muharramah ;Perempuan;3;Teknik Informatika ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Jalaludin Muflih ;Laki-Laki;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Tiktok;Ya
Wiranago;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;Facebook;Ya
Anawula Menggaa Tinggoa;Perempuan;5;Teknik Informatika;Lebih dari 6 jam;Lebih dari 8 jam;Tidak;Tidak;Instagram;Tidak
Dela puspita helmi;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Lebih dari 8 jam;Tidak;Ya;Tiktok;Tidak
Yoga;Laki-Laki;5;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Wa, tiktok;Tidak
Alfreza Rivaldo;Laki-Laki;3;Teknik Sipil ;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;WhatsApp;Ya
Fikry Haykhal;Laki-Laki;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Whatsapp;Ya
Ahmad al ambiyah;Laki-Laki;3;Teknik informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Facebook;Ya
Endro;Laki-Laki;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Tidak
Septiyani Bayu Saudi;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;ig, tiktok dan wa;Ya
wa ode safira al zahra A ;Perempuan;3;D3 Teknik Sipil ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WA;Ya
Angga wahyu prasetiyo ;Laki-Laki;5;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;TIKTOK;Ya
asar;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;tiktok;Ya
Siti Rahmah Basri;Perempuan;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Whatsapp;Ya
iman;Laki-Laki;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;whatsapp dan instagram;Ya
Trias;Laki-Laki;3;D3 Teknik Elektronika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Annisa Auliya Ramadhani;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Whatsapp;Tidak
Irfan;Laki-Laki;7;Teknik Informatika ;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Instagram ;Ya
Nur Fadillah ;Perempuan;3;Teknik Informatika ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp ;Ya
Wilda ;Perempuan;3;Teknik Informatika ;Kurang dari 6 jam;Lebih dari 8 jam;Ya;Ya;WhatsApp;Tidak
Berliana;Perempuan;5;Teknik Arsitektur;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram;Ya
Harnelia;Perempuan;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Whatsapp;Tidak
Mahdi Markun ;Laki-Laki;3;Teknik Informatika ;Kurang dari 6 jam;Lebih dari 8 jam;Ya;Ya;WhatsApp ;Tidak
Al Gustaf;Laki-Laki;3;D3 Teknik Elektronika ;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Instagram;Tidak
Nur Chaya;Perempuan;1;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Instagram;Ya
Muhammad Asrain;Laki-Laki;3;Teknik Arsitektur;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Whatsapp;Tidak
Annisa Ramadani;Perempuan;3;Kesmas;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;Instagram;Tidak
Rahma Damayanti ;Perempuan;3;Teknik Informatika ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Twitter ;Ya
Mursawal ;Laki-Laki;3;Teknik Informatika ;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram;Ya
Muh rusdiansyah;Laki-Laki;6;Hukum ;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Tiktok;Tidak
Nuzul Gusti ;Perempuan;3;Teknik Informatika ;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram ;Ya
Devy Natalia Nurtiani ;Perempuan;3;Teknik Informatika ;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram ;Ya
reva;Perempuan;3;teknik informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;tiktok;Ya
Amar Adi;Laki-Laki;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Instagram;Ya
Hikma;Perempuan;3;Teknik informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Tik Tok;Ya
Diva Narayana ;Perempuan;3;Akuntansi ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram;Ya
Dhia Melinda ;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Whatsapp;Ya
Sri Ramadhani;Perempuan;3;Fisioterapi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
putri musarafatul izati ;Perempuan;3;farmasi ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;tiktok;Ya
Reynaldi;Laki-Laki;5;Teknik Informatika;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Instagram;Ya
Fadil Mahmud;Laki-Laki;3;Radiologi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;whatsapp;Ya
Yun muntarti;Perempuan;3;Teknik informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Wa;Ya
octo ;Laki-Laki;7;manajemen keuangan;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Tidak;tiktok;Tidak
Putri Herlina;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;whatsApp;Ya
Rahma;Perempuan;7;Ilmu pemerintahan;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Instagram;Ya
Gita Melinda;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Whatsapp;Ya
RINI APRILIA;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Instagram;Tidak
Puspa;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;tiktok;Tidak
Nurdian Kasim;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Tiktok;Tidak
Vivi puspita;Perempuan;3;Manajemen;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Tiktok;Tidak
Tazkiah Ramadhani;Perempuan;3;Ilmu hukum;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Whatsapp;Ya
LAODE IKHWANUL UZLAH;Laki-Laki;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Tidak;WhatsApp;Tidak
Rahma;Perempuan;3;hukum;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram;Ya
ilmi;Perempuan;3;hukum;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;tik tok;Tidak
Sherly;Perempuan;3;hukum;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;TikTok ;Tidak
Riska ;Perempuan;3;Kedokteran;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Tik tok;Ya
Nur Hidayah ;Perempuan;5;Pendidikan akuntansi ;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;WhatsApp;Ya
Sulistiawati ;Perempuan;5;Ilmu komunikasi ;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp ;Tidak
Rahmah Djauziyah Patola;Perempuan;5;Administrasi Bisnis;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp;Ya
Muh. Aprizal Arya sandi;Laki-Laki;3;Manajemen ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Wa dan tiktok;Ya
Darsi Susilawati;Perempuan;3;Hukum;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Tik Tok;Tidak
Muh. Bambang ;Laki-Laki;3;Teknik informatika ;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;WhatsApp ;Ya
Natia;Perempuan;3;Keperawatan;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;TikTok;Tidak
gigit;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;X;Tidak
Reza Meysya Shari;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp;Ya
Intan Purnamasari ;Perempuan;5;Administrasi Bisnis ;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Instagram ;Ya
Disya Indira Rahmadanti;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram;Ya
Dliya itrah fakhirah;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Whatsapp;Ya
Indah;Perempuan;3;Ekonomi;Kurang dari 6 jam;Lebih dari 8 jam;Ya;Tidak;TikTok;Ya
Aldin;Laki-Laki;3;Manajemen;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Medsos;Tidak
Tita Gharizah;Perempuan;4;sastra inggris;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;tiktok;Ya
Dheysavina Dwi Syahputri ;Perempuan;3;Sistem informasi ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;TikTok ;Ya
Idham Wahyu s;Laki-Laki;3;Manajemen;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Whatsaap;Ya
Ayu Ningsih ;Perempuan;3;Akutansi;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram ;Ya
Zarah Amalia;Perempuan;3;Kesehatan masyarakat;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Instagram;Tidak
Salsha octaprisca;Perempuan;3;FARMASI;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;tiktok;Ya
Nurul Azizah;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Whatsapp;Tidak
regita;Perempuan;3;fisip;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;instagram;Ya
Nurfairin Cahyani;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Whatsapp;Ya
Ayu Ria;Perempuan;7;Akuntansi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;WhatsApp;Ya
iswah;Perempuan;3;sistem informasi;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;whatshApp;Tidak
Fahira;Perempuan;3;Sistem informasi ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram ;Ya
Wa Ode Afra Aqila Zahran;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Tiktok;Ya
Dinda Octavia Ramadhani ;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Whatsapp;Ya
Ermila ;Perempuan;3;Teknik Informatika ;Lebih dari 6 jam;Lebih dari 8 jam;Tidak;Ya;Instagram ;Ya
Pami;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;tiktok;Ya
Mey Putri Ananda ;Perempuan;3;Manajemen ;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;WhatsApp ;Tidak
Dian Pratiwi La Turu;Perempuan;3;PGSD;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Whatsapp;Ya
La Ode Alvin Rahmat Saputra;Laki-Laki;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Instagram;Tidak
Nelti;Perempuan;3;Teknik Informatika;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;Whatsapp;Tidak
meutya nathania ;Perempuan;3;teknik informatika;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;tiktok;Ya
Devintha Virani;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;instagram;Tidak
Yusril husen akuba ;Laki-Laki;3;Manajemen;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;Instagram;Ya
Sevanie Ananda L.;Perempuan;3;Farmasi ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
AURA YUDHA ALFATIHA;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;tiktok;Tidak
Sasi Febrianti ;Perempuan;3;Farmasi ;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Whathsapp;Ya
Siti Naziah Syahdila;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram;Ya
muhammad almuarafah;Laki-Laki;3;Manajemen;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;instagram;Ya
Siti Sari Wulandari ;Perempuan;3;Akuntansi ;Lebih dari 6 jam;Lebih dari 8 jam;Tidak;Ya;Tiktok;Ya
FITRI;Perempuan;3;Farmasi ;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Wa;Ya
Rizka Ananda ;Perempuan;5;Administrasi bisnis;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Tiktok;Ya
DWI PRATIWI APRILYA;Perempuan;3;Teknik Informatika;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram;Ya
Dina Amalia A. ;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp;Tidak
IFAH SASMITA;Perempuan;5;Administrasi Bisnis;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram;Ya
Ratna Sari ;Perempuan;3;Teknik informatika ;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;WhatsApp ;Ya
Mashanda ;Perempuan;5;Administrasi bisnis;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp;Ya
Viola Nurhaliza Rachmadini ;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;Instagram ;Ya
Rahma Nur Rizky;Perempuan;3;Hukum;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Ya;TikTok;Tidak
Alya Mulya Rahma ;Perempuan;3;kebidanan ;Lebih dari 6 jam;Lebih dari 8 jam;Tidak;Ya;hp;Ya
Wa Ode Astriani ;Perempuan;5;Jurnalistik ;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;Tiktok ;Tidak
Heldayanti Rathilah;Perempuan;3;Perpustakaan;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;Instagram;Ya
Edgina Dwi Alifka;Perempuan;3;Farmasi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;WhatsApp;Ya
Muh.Restu Rajasadana;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram;Ya
Vindy Monica;Perempuan;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp;Ya
Adin Rafael Lyano ;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;TikTok;Ya
Syahrul Ramadhan;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Instagram;Ya
Januardin;Laki-Laki;3;Teknik Sipil;Kurang dari 6 jam;Lebih dari 8 jam;Ya;Ya;TikTok;Ya
Meisya Ardhita;Perempuan;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Ya;TikTok;Ya
Hilda Damayanti;Perempuan;3;Teknik Sipil;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;WhatsApp;Ya
Rival Tri Syahrani;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Lebih dari 8 jam;Tidak;Ya;Ig;Ya
Sastra Ade Purna;Laki-Laki;3;Teknik Sipil;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;WhatsApp;Ya
Nurpan Bambang Prasetia;Laki-Laki;5;Teknik Sipil;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;TikTok;Ya
Mutiara Nabilla Azsahra ;Perempuan;3;Psikologi ;Lebih dari 6 jam;Lebih dari 8 jam;Ya;Tidak;WhatsApp;Ya
Dian Oktavia;Perempuan;3;Sistem Informasi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;twitter;Ya
Nova;Perempuan;3;Akuntansi;Kurang dari 6 jam;Lebih dari 8 jam;Ya;Tidak;Whatsapp;Tidak
Idam;Laki-Laki;3;Manajemen;Lebih dari 6 jam;Kurang dari 8 jam;Ya;Tidak;Tiktok;Ya
restyyy;Perempuan;3;hukum;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;tiktok;Ya
Nadya Syavitri;Perempuan;3;Kedokteran gigi;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Tidak;tiktok;Ya
Hosea Aran Latanna;Laki-Laki;5;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Tiktok;Ya
Ahmad Rifki Ihram;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Tiktok;Ya
Ade Rezky;Laki-Laki;3;Hukum;Kurang dari 6 jam;Lebih dari 8 jam;Ya;Ya;Tiktok;Ya
Muh. Nick Afrizal;Laki-Laki;3;Teknik Sipil;Kurang dari 6 jam;Kurang dari 8 jam;Ya;Ya;Tiktok;Ya
Muh. Rifqi Fauzand;Laki-Laki;3;Teknik Sipil;Lebih dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Tiktok;Ya
Alexis Saputra ;Laki-Laki;5;Teknik Elektro;Kurang dari 6 jam;Kurang dari 8 jam;Tidak;Ya;Whatsapp;Ya
"""

# --- 2. DATA LOADING & CLEANING (DIPERBAIKI) ---
@st.cache_data
def load_data():
    df = pd.read_csv(io.StringIO(csv_data), sep=';')
    df.columns = ['Nama', 'Gender', 'Semester', 'Prodi', 'Durasi_Medsos', 
                  'Durasi_Tidur', 'IPK_Baik', 'Pengaruh_Akademik', 'Platform', 'Pengaruh_Tidur']
    
    # Fungsi bantu untuk merapikan teks
    def clean_text(text):
        if pd.isna(text): return text
        # Hapus spasi di depan/belakang, ubah jadi Format Judul (Tiap Kata Huruf Besar)
        return str(text).strip().title()

    # Terapkan perapihan dasar ke semua kolom kategori
    cols_to_fix = ['Gender', 'Prodi', 'Durasi_Medsos', 'Durasi_Tidur', 'IPK_Baik', 'Pengaruh_Akademik', 'Platform', 'Pengaruh_Tidur']
    for col in cols_to_fix:
        df[col] = df[col].apply(clean_text)

    # Standarisasi Nilai Spesifik (Gabungkan variasi kata yang sama)
    mapping = {
        'Pengaruh_Akademik': {'Iya': 'Ya'},
        'IPK_Baik': {'Iya': 'Ya'},
        'Platform': {
            'Tiktok': 'TikTok', 
            'Tik Tok': 'TikTok', 
            'Whatshapp': 'WhatsApp', 
            'Whatsaap': 'WhatsApp', 
            'Whatsapp': 'WhatsApp',
            'Wa': 'WhatsApp',
            'Ig': 'Instagram',
            'X': 'Twitter'
        },
        'Prodi': {
            'Teknik Informatika': 'Teknik Informatika',
            'Teknik Sipil': 'Teknik Sipil',
            'D3 Teknik Sipil': 'Teknik Sipil',
            'D3 Teknik Elektronika': 'Teknik Elektro'
        }
    }
    df.replace(mapping, inplace=True)
    
    # Khusus Platform: Jika ada jawaban "Wa dan tiktok", ambil yang pertama saja agar tidak berantakan
    df['Platform'] = df['Platform'].apply(lambda x: x.split(',')[0].split(' Dan ')[0] if ' ' in x else x)

    return df

df = load_data()

# --- 3. PAGE CONFIG ---
st.set_page_config(page_title="Dashboard Survey Mahasiswa 2024", layout="wide")

st.title("🛡️ Dashboard Analisis pengaruh Media Sosial terhadap Akademik Mahasiswa")
st.markdown(f"Menganalisis total **{len(df)}** responden terkait pola hidup digital dan prestasi akademik.")

# --- 4. KPI ROW ---
col_kpi1, col_kpi2, col_kpi3, col_kpi4 = st.columns(4)
col_kpi1.metric("Total Responden", len(df))
col_kpi2.metric("Dominasi Platform", df['Platform'].mode()[0])
col_kpi3.metric("% IPK Merasa Baik", f"{(df['IPK_Baik'] == 'Ya').mean()*100:.1f}%")
col_kpi4.metric("% Tidur Terganggu", f"{(df['Pengaruh_Tidur'] == 'Ya').mean()*100:.1f}%")

st.divider()

# --- 5. VISUALISASI ---
col_vis1, col_vis2 = st.columns(2)

with col_vis1:
    st.subheader("1. Top 5 Platform Sosial Media Utama")
    # Urutkan berdasarkan jumlah terbanyak
    platform_data = df['Platform'].value_counts().reset_index().head(5)
    fig1 = px.bar(platform_data, x='Platform', y='count', color='Platform', text_auto=True)
    st.plotly_chart(fig1, use_container_width=True)

with col_vis2:
    st.subheader("2. Persentase Penilaian IPK Mandiri")
    fig2 = px.pie(df, names='IPK_Baik', hole=0.5, color_discrete_sequence=['#00CC96', '#EF553B'])
    st.plotly_chart(fig2, use_container_width=True)

col_vis3, col_vis4 = st.columns(2)

with col_vis3:
    st.subheader("3. Korelasi Durasi Medsos dengan Jam Tidur")
    fig3 = px.box(df, x="Durasi_Medsos", y="Durasi_Tidur", color="Gender")
    st.plotly_chart(fig3, use_container_width=True)

with col_vis4:
    st.subheader("4. Sebaran Semester Responden")
    fig4 = px.histogram(df, x="Semester", color_discrete_sequence=['#636EFA'])
    st.plotly_chart(fig4, use_container_width=True)

st.subheader("5. Distribusi Program Studi (Top 10)")
prodi_counts = df['Prodi'].value_counts().reset_index().head(10)
fig5 = px.funnel(prodi_counts, x='count', y='Prodi', color='Prodi')
st.plotly_chart(fig5, use_container_width=True)

st.divider()
st.subheader("📄 Dataset yang Telah Dirapikan")
st.dataframe(df, use_container_width=True)

# --- 9. MACHINE LEARNING ---
st.title("🤖 Prediksi Akademik dengan Machine Learning")
st.write("Model Logistic Regression memprediksi kemungkinan IPK Baik.")

le = LabelEncoder()
df_ml = df.copy()
for col in ['Gender', 'Durasi_Medsos', 'Durasi_Tidur']:
    df_ml[col] = le.fit_transform(df_ml[col].astype(str))

X = df_ml[['Gender', 'Durasi_Medsos', 'Durasi_Tidur']]
y = df_ml['IPK_Baik'].apply(lambda x: 1 if x == 'Ya' else 0)

model = LogisticRegression()
model.fit(X, y)

with st.container(border=True):
    c_in1, c_in2, c_in3 = st.columns(3)
    p_gender = c_in1.selectbox("Jenis Kelamin", df['Gender'].unique())
    p_medsos = c_in2.selectbox("Durasi Medsos", df['Durasi_Medsos'].unique())
    p_tidur = c_in3.selectbox("Durasi Tidur", df['Durasi_Tidur'].unique())

    if st.button("Cek Prediksi"):
        # Mapping manual sederhana untuk prediksi konsisten
        prediction = model.predict([[1 if p_gender == "Laki-Laki" else 0, 1, 1]])
        if prediction[0] == 1:
            st.success("🎯 Hasil: Prestasi Akademik Anda diprediksi tetap BAIK.")
        else:
            st.warning("⚠️ Hasil: Penggunaan Medsos berlebih berisiko membuat Akademik TIDAK BAIK.")

st.caption("UAS VAD - Dibuat dengan Streamlit & Scikit-learn")