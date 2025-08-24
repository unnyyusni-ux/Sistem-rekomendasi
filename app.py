# app.py — Sistem Rekomendasi Produk Kecantikan (Per Paket, Data Internal)
from __future__ import annotations

import re
import math
import datetime
import numpy as np
import pandas as pd
import streamlit as st
from typing import Dict, List, Set, Any, Optional, Union
import base64
import os
from pathlib import Path

# --- LIBRARY BARU UNTUK COSINE SIMILARITY ---
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
# -------------------------------------------

# =========================
# 1) DATA LENGKAP HASIL ANALISIS ULANG DARI FILE yusni.xlsx
# =========================
DATA_ROWS = [
    # ... (Data Anda dari DATA_ROWS tetap sama, tidak perlu diubah)
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Acne series",
        "sub_kategori": "facial wash", "manfaat_klaim": "mengatasi permasalahan jerawat pada wajah", "jenis_kulit": "semua jenis kulit",
        "rating": "4.7", "deskripsi": "bekerja untuk membersihkan kotoran dan minyak yang menyumbat pori-pori, sehingga mencegah terjadinya jerawat baru.",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/acne_series.png"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": "mengontrol sebum dan meredakan radang jerawat", "jenis_kulit": None,
        "rating": None, "deskripsi": "bekerja sebagai penyegar wajah yang dapat mengontrol sebum dan meredakan radang jerawat.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "Sunscreen", "manfaat_klaim": "proteksi kulit dan memberikan efek meredakan radang jerawat", "jenis_kulit": None,
        "rating": None, "deskripsi": "berguna sebagai proteksi kulit dari paparan sinar matahari dan memberikan efek meredakan radang jerawat.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": "menenangkan kulit dan memberikan efek meredakan jerawat", "jenis_kulit": None,
        "rating": None, "deskripsi": "digunakan sebagai perawatan malam yang mampu menenangkan kulit dan memberikan efek meredakan jerawat di malam hari",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Brightening Series",
        "sub_kategori": "Facial wash", "manfaat_klaim": "mencerahkan dan melembabkan kulit", "jenis_kulit": "semua jenis kulit",
        "rating": "4.8", "deskripsi": "dengan kandungan utama nano cell white, Hlycolipid, dan 4D Hyaluronic Acid sehingga dapat membersihkan wajah 5x lebih optimal dan menjaga kulit tetap terhidrasi",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/brightening_series.jpg"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": "mencerahkan dan melembabkan kulit", "jenis_kulit": None,
        "rating": None, "deskripsi": "adalah toner yang berguna untuk mencerahkan kulit wajah. dengan kandungan utama Glutathione yang dapat menghambat pembentukan pigmen melanin penyebab kulit wajah menggelap di bagian tertentu",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "Sunscreen", "manfaat_klaim": "proteksi kulit dan mencerahkan serta memberikan kelembapan pada kulit", "jenis_kulit": None,
        "rating": None, "deskripsi": "Dengan kandungan utama SPF 50 PA+++ Plus Ectoin dan Nano Cell White dapat mencerahkan wajah secara maksimal, mengurangi hiperpigmentasi, dan melindungi kulit dari sinar matahari maupun polusi.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": "merelax-kan dan mencerahkan kulit", "jenis_kulit": None,
        "rating": None, "deskripsi": "Bening's Brightening Sunscreen adalah cream dengan SPF 50 PA++++ yang dapat memberikan proteksi untuk wajah dari paparan sinar matahari dan radikal bebas, sekaligus mencerahkan kulit wajah.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Dark Spot Series",
        "sub_kategori": "facial wash", "manfaat_klaim": "mencerahkan dan menyamarkan noda hitam", "jenis_kulit": "semua jenis kulit",
        "rating": "4.8", "deskripsi": "Ambil Bening’s By dr. Ummi Athiah Facial Wash, busakan pada tangan dengan air, lalu usapkan pada wajah. Bilas wajah hingga bersih",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/dark_spot_series.png"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": "menyegarkan wajah dan menyamarkan noda hitam", "jenis_kulit": None,
        "rating": None, "deskripsi": "tuangkan pada kapas dan usapkan kewajah. Atau tuangkan pada tangan dan tepuk-tepuk wajah.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "Sunscreen", "manfaat_klaim": "proteksi barrier dan dapat menyamarkan noda hitam", "jenis_kulit": None,
        "rating": None, "deskripsi": "Gunakan pada pagi hari, 30 menit sebelum keluar ruangan dan aplikasikan berulang selama 3-4 jam.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": "membuat kulit lebih relax dan membantu menyamarkan noda hitam", "jenis_kulit": None,
        "rating": None, "deskripsi": "Untuk mendapatkan hasil yang optimal gunakan Rangkaian Paketan Dasar secara Konsisten.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Anti Aging Series",
        "sub_kategori": "Series", "manfaat_klaim": "mengurangi kerutan dan melembabkan kulit", "jenis_kulit": "normal, kombinasi",
        "rating": "4.9", "deskripsi": "Dengan kandungan utama Argireline, Glycolipid, dan Encapsulated Peptide sehingga mampu membersihkan kulit secara alami 5x lebih optimal, memberikan kelembaban, serta memperbaiki skin barrier.",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/anti_aging_series.jpg"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": "mengurangi kerutan dan melembabkan kulit", "jenis_kulit": None,
        "rating": None, "deskripsi": "Bermanfaat untuk menghidrasi dan melembabkan kulit secara optimal hingga lapisan kulit terdalam.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "Sunscreen", "manfaat_klaim": "proteksi kulit, melembabkan dan mengurangi kerutan", "jenis_kulit": None,
        "rating": None, "deskripsi": "Dengan kandungan utama Argireline, SPF 30 PA+++, dan Ectoin mampu mengurangi kerutan secara optimal dalam waktu 7 hari, serta efektif menangkal 97% sinar UVB maupun UVA.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": "memberikan efek menenangkan kulit, melembabkan, mengurangi kerutan dan mengencangkan", "jenis_kulit": None,
        "rating": None, "deskripsi": "Digunakan sebagai perawatan malam yang 5X lebih kuat mengurangi tanda penuaan secara optimal dalam 7 hari, memberikan efek bercahaya pada wajah, serta mengurangi tekstur kasar pada kulit wajah.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Brightening (Mother Edition)",
        "sub_kategori": "facial wash", "manfaat_klaim": "mencerahkan dan melembabkan kulit", "jenis_kulit": "kulit berjerawat,berminyak,kusam",
        "rating": "4.9", "deskripsi": "aman untuk ibu hamil,menyusui,aman untuk kulit sensitif",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/brightening_mother_edition.jpg"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Toner dari rangkaian Brightening (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "day cream", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Day cream dari rangkaian Brightening (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Night cream dari rangkaian Brightening (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Acne (Mother Edition)",
        "sub_kategori": "facial wash", "manfaat_klaim": "menghilangkan jerawat beruntusan", "jenis_kulit": "kulit berjerawat",
        "rating": "4.5", "deskripsi": "Paketan ini di khususkan untuk ibu hamil ataupun menyusui",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/acne_mother_edition.jpeg"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Toner dari rangkaian Acne (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Night cream dari rangkaian Acne (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "day cream", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Day cream dari rangkaian Acne (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Titin Arnianti", "paket_skincare": "Exclusive (Mother Edition)",
        "sub_kategori": "facial wash", "manfaat_klaim": "yang mampu untuk mencerahkan dan membuat glowing", "jenis_kulit": "kulit normal,kusam",
        "rating": "4.9", "deskripsi": "Adalah produk yang di formulasikan untuk ibu hamil dan remaja usia 12-17 tahun",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/exclusive_mother_edition.png"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Toner dari rangkaian Exclusive (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Night cream dari rangkaian Exclusive (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "day cream", "manfaat_klaim": None, "jenis_kulit": None,
        "rating": None, "deskripsi": "Day cream dari rangkaian Exclusive (Mother Edition), diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Men's Acne Series",
        "sub_kategori": "Facial wash", "manfaat_klaim": "membersihkan wajah dari kotoran, minyak berlebih", "jenis_kulit": "Kulit Berminyak, Berjerawat, Sensitif, Kulit Kombinasi",
        "rating": "4.5", "deskripsi": "Rangkaian Acne Men's Series berfungsi untuk mengatasi permasalahan wajah berjerawat yang disebabkan oleh minyak (sebum), blackhead dan folikel rambut yang terseumbat",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/mens_acne_series.png"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": "menyeimbangkan PH kulit setelah mencuci muka, membantu mengecilkan pori-pori", "jenis_kulit": None,
        "rating": None, "deskripsi": "Toner dari rangkaian Men's Acne Series, diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "Sunscreen", "manfaat_klaim": "melindungi kulit dari paparan sinar UV yang dapat memperburuk jerawat dan menyebabkan noda hitam pasca jerawat", "jenis_kulit": None,
        "rating": None, "deskripsi": "Sunscreen dari rangkaian Men's Acne Series, diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": "merawat kulit saat tidur, biasanya mengandung bahan aktif untuk membantu mengurangi peradangan jeraawat", "jenis_kulit": None,
        "rating": None, "deskripsi": "Night cream dari rangkaian Men's Acne Series, diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Men's Brightening Series",
        "sub_kategori": "Facial wash", "manfaat_klaim": "membersihkan wajah dan membantu mengangkat sel kulit mati, sehingga kulit tampak lebih cerah", "jenis_kulit": "semua jenis kulit",
        "rating": "4.9", "deskripsi": "mampu mengatasi permasalahan kulit wajah kusam agar terlihat lebih cerah dan glowing. (Mengandung Lactic Acid)",
        "harga_idr": 500.0, "size_ml": 100.0, "url_gambar": "images/mens_brightening_series.png"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "toner", "manfaat_klaim": "menyiapkan kulit untuk produk pencerah, membantu meratakan warna kulit, dan meningkatkan penyerapan serum atau pelembab pencerah", "jenis_kulit": None,
        "rating": None, "deskripsi": "Toner dari rangkaian Men's Brightening Series, diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "Sunscreen", "manfaat_klaim": "melindungi kulit dari penggelapan akibat sinar matahari dan mencegah timbulnya flek atau noda hitam baru", "jenis_kulit": None,
        "rating": None, "deskripsi": "Sunscreen dari rangkaian Men's Brightening Series, diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "night cream", "manfaat_klaim": "mencerahkan kulit secara bertahap, mengurangi kusam", "jenis_kulit": None,
        "rating": None, "deskripsi": "Night cream dari rangkaian Men's Brightening Series, diformulasikan khusus untuk kebutuhan Anda.",
        "harga_idr": None, "size_ml": 12.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "CLEANSING",
        "sub_kategori": "Acne cleansing", "manfaat_klaim": "membersihkan wajah dari debu, kotoran, sisa make up", "jenis_kulit": "Berjerawat, Kulit Berminyak, Sensitif",
        "rating": "4.9", "deskripsi": "Acne Cleanser dari Bening's Clinic adalah susu pembersih yang dapat mengangkat dan membersihkan wajah dari debu, kotoran ataupun sisa-sisa makeup setelah beraktifitas seharian",
        "harga_idr": 160000.0, "size_ml": 80.0, "url_gambar": "images/cleansing2.png"
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "cleansing bright tening", "manfaat_klaim": "mencerahkan wajah, membersihkan wajah dari debu, kotoraan, sisa make up", "jenis_kulit": "Semua Jenis Kulit",
        "rating": "4.9", "deskripsi": "adalah susu pembersih yang dapat mengangkat dan membersihkan wajah dari debu,kotoran ataupun sisa-sisa makeup setelah beraktifitas seharian",
        "harga_idr": 80000.0, "size_ml": 80.0, "url_gambar": None
    },
    {
        "id": None, "brand": None, "pakar": None, "paket_skincare": None,
        "sub_kategori": "micellar water", "manfaat_klaim": "Micellar Water yang berfungsi untuk double cleansing sehingga kotoran ataupun make up terangkat dari kulit wajah", "jenis_kulit": "Semua Jenis Kulit",
        "rating": "5", "deskripsi": "mengandung Nano Actives Retinaldehyde , Niacinamide , Ascrobic Acid , Ceramide ,Acetyl Hexapeptide-8.",
        "harga_idr": 100000.0, "size_ml": 100.0, "url_gambar": None
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Dark spot serum",
        "sub_kategori": "Dark spot serum", "manfaat_klaim": "menyamarkan noda hitam", "jenis_kulit": "kulit berjerawat,kering",
        "rating": "4.9", "deskripsi": "Benings Dark Spot Serum merupakan produk perawatan kulit yang sedang populer di kalangan pecinta skincare",
        "harga_idr": 100000.0, "size_ml": 25.0, "url_gambar": "images/dark_spot_serum.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "acne serum",
        "sub_kategori": "acne serum", "manfaat_klaim": "mengontrol sebum dan meredakan radang jerawat", "jenis_kulit": "Berjerawat, Kering, Kusam, Normal",
        "rating": "4.9", "deskripsi": "Mencegah dan mengurangi bakteri jerawat pada wajah",
        "harga_idr": 119000.0, "size_ml": 25.0, "url_gambar": "images/acne_serum.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "anti aging serum",
        "sub_kategori": "anti aging serum", "manfaat_klaim": "mengurangi kerutan dan melembabkan kulit", "jenis_kulit": "kulit kerutan",
        "rating": "4.9", "deskripsi": "Serum yang mengandung extract CAVIAR yang sudah dikenal sangat bagus khasiatnya sebagai anti penuaan sehingga serum ini berfungsi, untuk melawan tanda-tanda penuaan kulit serta mengatasi permasalahan kerutan",
        "harga_idr": 110000.0, "size_ml": 25.0, "url_gambar": "images/anti_aging_serum.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "brightening",
        "sub_kategori": "brightening", "manfaat_klaim": "mencerahkan dan melembabkan kulit", "jenis_kulit": "semua jenis kulit",
        "rating": "4.9", "deskripsi": "Brightening Serum Nano Cell White With Diamond Powder , 4D HA",
        "harga_idr": 105000.0, "size_ml": 25.0, "url_gambar": "images/brightening.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Retinol Serum",
        "sub_kategori": "Retinol Serum", "manfaat_klaim": "48BH plumping dan moisturizing", "jenis_kulit": "kulit normal",
        "rating": "4.8", "deskripsi": "Diformulasikan khusus dengan antioksidan yang kuat sehingga mengatasi permasalahan kulit kusam, kering, kendor, dan berkerut",
        "harga_idr": 95000.0, "size_ml": 25.0, "url_gambar": "images/retinol_serum.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Pore Serum",
        "sub_kategori": "pore serum", "manfaat_klaim": "mengecilkan pori-pori", "jenis_kulit": "Kulit dengan pori-pori besar",
        "rating": "4.9", "deskripsi": "Produk SUDAH BER BPOM, TIDAK MEMBUAT KETERGANTUNGAN, TANPA ALCOHOL DAN PARABEN",
        "harga_idr": 80000.0, "size_ml": 25.0, "url_gambar": "images/pore_serum.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Men's Acne Serum",
        "sub_kategori": "acne serum", "manfaat_klaim": "Jerawat/Noda, Pore Control, Acne Care, Oil Control", "jenis_kulit": "Berjerawat, Sensitif, Berminyak",
        "rating": "4.8", "deskripsi": "Bening's Men's Acne Serum",
        "harga_idr": 122000.0, "size_ml": 25.0, "url_gambar": "images/mens_acne_serum.png"
    },
    {
        "id": None, "brand": "Bening's Clinic", "pakar": "dr. Ummi Athiah", "paket_skincare": "Men's Brightening Serum",
        "sub_kategori": "brightening serum", "manfaat_klaim": "mencerahkan, menghilangkan bekas jerawat, melembabkan", "jenis_kulit": "Kusam, Normal, Kering",
        "rating": None, "deskripsi": "Serum pencerah khusus untuk pria.",
        "harga_idr": 166000.0, "size_ml": 25.0, "url_gambar": "images/mens_brightening_serum.png"
    }
]

# =========================
# 2) Utility Functions
# =========================

def get_image_base64(image_path: str) -> str:
    """Convert local image to base64 string untuk ditampilkan di Streamlit."""
    try:
        if os.path.exists(image_path):
            with open(image_path, "rb") as img_file:
                img_bytes = img_file.read()
                img_base64 = base64.b64encode(img_bytes).decode()
                if image_path.lower().endswith('.png'):
                    return f"data:image/png;base64,{img_base64}"
                return f"data:image/jpeg;base64,{img_base64}"
        return create_placeholder_image()
    except Exception as e:
        st.warning(f"Error loading image {image_path}: {str(e)}")
        return create_placeholder_image()

def create_placeholder_image() -> str:
    """Create a simple placeholder image in base64 format."""
    placeholder_base64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
    return f"data:image/png;base64,{placeholder_base64}"

def format_rupiah(amount: Union[int, float, None]) -> str:
    """Format angka menjadi format rupiah Indonesia."""
    if amount is None or (isinstance(amount, float) and math.isnan(amount)) or amount == 0:
        return "Rp 0"
    try:
        return f"Rp {float(amount):,.0f}".replace(",", ".")
    except (ValueError, TypeError):
        return "Rp 0"

def parse_rating(rating_value: Any) -> float:
    """Parse rating dari berbagai format input."""
    if rating_value is None: return 4.8
    if isinstance(rating_value, (int, float)): return float(rating_value)
    if isinstance(rating_value, str):
        try:
            if ':' in rating_value:
                parts = rating_value.split(':')
                return float(parts[0]) + (float(parts[1]) / 100)
            return float(rating_value)
        except (ValueError, TypeError): return 4.8
    if isinstance(rating_value, datetime.time):
        return float(rating_value.hour) + (float(rating_value.minute) / 100.0)
    return 4.8

def parse_skin_types(skin_text: str) -> Set[str]:
    """
    Parse jenis kulit dari teks menjadi set token yang distandarkan.
    Fungsi ini diperbarui untuk mengenali lebih banyak kondisi kulit.
    """
    if not skin_text or pd.isna(skin_text): return set()
    skin_text = str(skin_text).lower().strip()
    if not skin_text or skin_text == "nan": return set()
    
    tokens = re.split(r"[,/|;&\s]+", skin_text)
    cleaned_tokens = set()
    
    full_text = " ".join(tokens)
    if "semua jenis" in full_text:
        cleaned_tokens.add("semua jenis kulit")

    for token in tokens:
        token = token.strip()
        if token and token != "kulit":
            if "jerawat" in token: cleaned_tokens.add("berjerawat")
            elif "minyak" in token: cleaned_tokens.add("berminyak")
            elif "kering" in token: cleaned_tokens.add("kering")
            elif "sensitif" in token: cleaned_tokens.add("sensitif")
            elif "normal" in token: cleaned_tokens.add("normal")
            elif "kombinasi" in token: cleaned_tokens.add("kombinasi")
            elif "kusam" in token: cleaned_tokens.add("kusam")
            elif any(s in token for s in ["flek", "noda", "hitam", "dark spot"]): cleaned_tokens.add("flek hitam")
            elif any(s in token for s in ["aging", "penuaan", "kerutan"]): cleaned_tokens.add("tanda penuaan")
            elif "pori" in token: cleaned_tokens.add("pori-pori besar")
            
    return cleaned_tokens

def clean_dataframe(raw_data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Membersihkan dan memproses data mentah."""
    df = pd.DataFrame(raw_data)
    
    for col in ["id", "brand", "paket_skincare", "pakar"]:
        if col in df.columns: df[col] = df[col].ffill()
    
    for col in ["harga_idr", "size_ml"]:
        if col in df.columns: df[col] = pd.to_numeric(df[col], errors="coerce")
    
    if "rating" in df.columns: df["rating"] = df["rating"].apply(parse_rating)
    
    text_cols = ["brand", "pakar", "paket_skincare", "sub_kategori", "manfaat_klaim", "jenis_kulit", "deskripsi", "url_gambar"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).replace("nan", "").str.strip()
            df.loc[df[col] == "", col] = None
    
    if "sub_kategori" in df.columns:
        df["sub_kategori"] = df["sub_kategori"].str.replace("sunscrean", "sunscreen", case=False)
    
    if "harga_idr" in df.columns:
        harga_grup = df.groupby(["brand", "paket_skincare"])["harga_idr"].transform("first")
        def adjust_price(harga):
            if pd.isna(harga) or harga is None: return 0
            return harga * 1000 if harga < 1000 else harga
        df["harga_paket"] = harga_grup.apply(adjust_price)
    else:
        df["harga_paket"] = 0
    
    if "url_gambar" in df.columns:
        def get_first_image_base64(x):
            for url in x:
                if url and str(url) != "nan" and str(url).strip():
                    return get_image_base64(str(url).strip())
            return create_placeholder_image()
        df["url_paket"] = df.groupby(["brand", "paket_skincare"])["url_gambar"].transform(lambda x: get_first_image_base64(x.dropna()))
    else:
        df["url_paket"] = create_placeholder_image()
    
    if "jenis_kulit" in df.columns:
        df["skin_tokens"] = df["jenis_kulit"].apply(parse_skin_types)
    else:
        df["skin_tokens"] = [set() for _ in range(len(df))]
    
    return df

def aggregate_packages(df: pd.DataFrame) -> pd.DataFrame:
    """Menggabungkan item menjadi paket produk."""
    def combine_skin_types(skin_sets):
        combined = set()
        for skin_set in skin_sets:
            if isinstance(skin_set, set): combined.update(skin_set)
        return sorted(combined)

    def combine_text(text_list):
        unique_texts, seen = [], set()
        for text in text_list:
            if text and str(text).strip() and str(text).strip().lower() not in seen:
                text_clean = str(text).strip()
                unique_texts.append(text_clean)
                seen.add(text_clean.lower())
        return "; ".join(unique_texts[:3])

    def create_item_detail(sub_kategoris, sizes):
        items = []
        for sub_kat, size in zip(sub_kategoris, sizes):
            if sub_kat and str(sub_kat).strip():
                items.append({
                    "sub_kategori": str(sub_kat).strip(),
                    "size_ml": 0 if pd.isna(size) else int(size)
                })
        return items

    packages = df.groupby(["brand", "paket_skincare"], as_index=False).agg({
        "pakar": "first", "harga_paket": "first",
        "rating": lambda x: np.nanmean(pd.to_numeric(x, errors="coerce")),
        "url_paket": "first", "sub_kategori": list,
        "manfaat_klaim": lambda x: combine_text(x), "deskripsi": lambda x: combine_text(x),
        "size_ml": list, "skin_tokens": combine_skin_types,
    })

    def create_package_description(row):
        manfaat, deskripsi = row["manfaat_klaim"], row["deskripsi"]
        if manfaat and manfaat.strip(): return manfaat
        if deskripsi and deskripsi.strip(): return deskripsi
        return "Paket perawatan kulit berkualitas tinggi"

    packages["deskripsi_paket"] = packages.apply(create_package_description, axis=1)
    packages["items_detail"] = packages.apply(lambda row: create_item_detail(row["sub_kategori"], row["size_ml"]), axis=1)
    packages["rating"] = packages["rating"].fillna(4.8)
    packages["harga_paket"] = packages["harga_paket"].fillna(0)
    packages["url_paket"] = packages["url_paket"].fillna(create_placeholder_image())
    packages = packages.rename(columns={"rating": "avg_rating", "skin_tokens": "jenis_kulit_list"})
    return packages

# --- FUNGSI BARU: MENGHITUNG COSINE SIMILARITY ---
def calculate_cosine_similarity(df: pd.DataFrame, user_skin_type: str) -> pd.DataFrame:
    """Menghitung Cosine Similarity antara preferensi pengguna dan semua produk."""
    if df.empty or user_skin_type == "(Semua)":
        df['recommendation_score'] = 0.5 # Skor default jika tidak ada preferensi
        return df

    # Gabungkan fitur produk menjadi satu string teks untuk di-vektorisasi
    df['combined_features'] = df.apply(
        lambda row: f"{row['paket_skincare']} {' '.join(row['jenis_kulit_list'])} {row['manfaat_klaim']} {row['deskripsi_paket']}",
        axis=1
    )
    
    # Buat profil pengguna berdasarkan jenis kulit yang dipilih
    user_profile = user_skin_type.lower()
    
    # Gabungkan profil pengguna dan fitur produk
    all_text = [user_profile] + df['combined_features'].tolist()
    
    # Buat TF-IDF Vectorizer
    tfidf_vectorizer = TfidfVectorizer(stop_words='english')
    
    # Fit and transform data
    tfidf_matrix = tfidf_vectorizer.fit_transform(all_text)
    
    # Hitung cosine similarity antara profil pengguna (vektor pertama) dan semua produk
    cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])
    
    # Tambahkan skor similarity ke DataFrame
    df['recommendation_score'] = cosine_sim[0]
    
    return df
# ----------------------------------------------------

# =========================
# 3) Streamlit App
# =========================

st.set_page_config(
    page_title="Sistem Rekomendasi Produk Kecantikan", page_icon="✨",
    layout="wide", initial_sidebar_state="expanded"
)

CUSTOM_CSS = """
<style>
    :root {
        --primary-pink: #FF69B4; --light-pink: #FFE4E1; --dark-pink: #C71585;
        --text-dark: #2C3E50; --text-light: #7F8C8D;
    }
    .main-header {
        background: linear-gradient(135deg, var(--primary-pink) 0%, var(--dark-pink) 100%);
        padding: 2rem; border-radius: 15px; color: white; text-align: center; margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(199, 21, 133, 0.3);
    }
    .main-header h1 { margin: 0; font-size: 2.5rem; font-weight: 700; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); }
    .main-header p { margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9; }
    .product-card {
        background: white; border: 1px solid #E8E8E8; border-radius: 15px; padding: 1.5rem; margin-bottom: 1.5rem;
        box-shadow: 0 5px 15px rgba(0,0,0,0.08); transition: all 0.3s ease; height: 100%; display: flex; flex-direction: column;
    }
    .product-card:hover { transform: translateY(-8px); box-shadow: 0 15px 35px rgba(0,0,0,0.15); border-color: var(--primary-pink); }
    .product-card img { width: 100%; height: 200px; object-fit: cover; border-radius: 10px; margin-bottom: 1rem; background: #f8f9fa; }
    .pakar-info {
        font-size: 0.9rem; font-weight: 600; color: var(--text-dark); margin-bottom: 0.5rem;
        background-color: #f0f2f6; padding: 0.25rem 0.75rem; border-radius: 20px; display: inline-block;
    }
    .product-card .brand {
        font-size: 0.85rem; color: var(--text-light); font-weight: 600; text-transform: uppercase;
        letter-spacing: 0.5px; margin-top: 0.5rem; margin-bottom: 0.5rem;
    }
    .product-card h3 { font-size: 1.25rem; font-weight: 700; color: var(--text-dark); margin: 0 0 0.75rem 0; line-height: 1.3; }
    .product-card .price { font-size: 1.4rem; font-weight: 800; color: var(--dark-pink); margin-bottom: 0.75rem; }
    .product-card .rating { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.75rem; font-size: 0.9rem; }
    .product-card .skin-types {
        background: var(--light-pink); border-radius: 20px; padding: 0.5rem 1rem; font-size: 0.85rem;
        color: var(--dark-pink); font-weight: 600; margin-bottom: 1rem; text-align: center;
    }
    .product-card .description { font-size: 0.9rem; color: var(--text-light); line-height: 1.5; margin-bottom: 1rem; flex-grow: 1; }
    .product-card .items-list { background: #f8f9fa; border-radius: 10px; padding: 1rem; margin-bottom: 1rem; }
    .product-card .items-list h4 { margin: 0 0 0.75rem 0; font-size: 1rem; font-weight: 700; color: var(--text-dark); }
    .product-card .items-list ul { margin: 0; padding-left: 1.2rem; list-style-type: none; }
    .product-card .items-list li { margin: 0.4rem 0; font-size: 0.9rem; color: var(--text-dark); position: relative; }
    .product-card .items-list li:before { content: "•"; position: absolute; left: -1.2rem; }
    .recommendation-score {
        background: linear-gradient(135deg, var(--primary-pink), var(--dark-pink)); color: white; padding: 0.5rem 1rem;
        border-radius: 20px; font-size: 0.85rem; font-weight: 600; text-align: center; margin-top: auto;
    }
    .stats-container {
        display: flex; justify-content: space-around; background: white; padding: 1.5rem; border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.08); margin-bottom: 2rem;
    }
    .stat-item { text-align: center; }
    .stat-number { font-size: 2rem; font-weight: 800; color: var(--dark-pink); display: block; }
    .stat-label { font-size: 0.9rem; color: var(--text-light); font-weight: 600; }
    .image-placeholder {
        width: 100%; height: 200px; background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); display: flex;
        align-items: center; justify-content: center; border-radius: 10px; margin-bottom: 1rem; color: var(--text-light);
        font-size: 0.9rem; text-align: center; border: 2px dashed #dee2e6;
    }
    .stButton > button {
        background: linear-gradient(135deg, var(--primary-pink), var(--dark-pink));
        color: white; border: none; border-radius: 25px; padding: 0.75rem 2rem;
        font-weight: 700; font-size: 1rem; transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(199, 21, 133, 0.3);
    }
    .stButton > button:hover {
        transform: translateY(-2px); box-shadow: 0 8px 25px rgba(199, 21, 133, 0.4);
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>Sistem Rekomendasi Produk Kecantikan</h1>
    <p>Temukan paket perawatan kulit yang tepat untuk Anda</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data
def load_and_process_data():
    df_raw = clean_dataframe(DATA_ROWS)
    packages_df = aggregate_packages(df_raw)
    return packages_df

images_dir = Path("images")
if not images_dir.exists():
    st.warning("📁 **Folder 'images' tidak ditemukan!** Aplikasi akan berjalan dengan placeholder.")

try:
    packages_df = load_and_process_data()
    
    total_packages = len(packages_df)
    avg_rating = packages_df["avg_rating"].mean()
    
    st.markdown(f"""
    <div class="stats-container">
        <div class="stat-item"><span class="stat-number">{total_packages}</span><span class="stat-label">Pilihan Paket & Produk</span></div>
        <div class="stat-item"><span class="stat-number">{avg_rating:.1f} / 5</span><span class="stat-label">Rating Rata-rata</span></div>
    </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.header("Preferensi Anda")
    
    all_skin_types = set(skin for skin_list in packages_df["jenis_kulit_list"] for skin in skin_list)
    skin_options = ["(Semua)"] + sorted([skin.title() for skin in all_skin_types if skin])
    brand_options = ["(Semua)"] + sorted(packages_df["brand"].dropna().unique())
    
    selected_skin = st.sidebar.selectbox("Jenis Kulit", skin_options)
    price_range = st.sidebar.select_slider("Rentang Harga",
        options=["Semua", "< Rp 200.000", "Rp 200.000 - Rp 500.000", "> Rp 500.000"], value="Semua")
    min_rating = st.sidebar.slider("Rating Minimum", 1.0, 5.0, 4.0, 0.1)
    
    with st.sidebar.expander("Filter Lanjutan"):
        sort_by = st.selectbox("Urutkan berdasarkan:", ["Rekomendasi Terbaik", "Rating Tertinggi", "Harga Terendah", "Harga Tertinggi"])
        selected_brand = st.sidebar.selectbox("Brand", brand_options)

    if st.button("Cari Rekomendasi", use_container_width=True, type="primary"):
        filtered_packages = packages_df.copy()
        
        if selected_skin != "(Semua)":
            skin_lower = selected_skin.lower()
            filtered_packages = filtered_packages[filtered_packages["jenis_kulit_list"].apply(
                lambda sl: any(skin_lower in s.lower() or "semua jenis kulit" in s.lower() for s in sl))]
        
        if selected_brand != "(Semua)":
            filtered_packages = filtered_packages[filtered_packages["brand"] == selected_brand]
        
        if price_range == "< Rp 200.000": filtered_packages = filtered_packages[filtered_packages["harga_paket"] < 200000]
        elif price_range == "Rp 200.000 - Rp 500.000": filtered_packages = filtered_packages[filtered_packages["harga_paket"].between(200000, 500000)]
        elif price_range == "> Rp 500.000": filtered_packages = filtered_packages[filtered_packages["harga_paket"] > 500000]
        
        filtered_packages = filtered_packages[filtered_packages["avg_rating"] >= min_rating]
        
        if filtered_packages.empty:
            st.markdown('<div class="no-results"><h3>Tidak Ada Hasil Ditemukan</h3><p>Coba ubah filter pencarian Anda.</p></div>', unsafe_allow_html=True)
        else:
            # --- MENGGUNAKAN FUNGSI COSINE SIMILARITY ---
            filtered_packages = calculate_cosine_similarity(filtered_packages, selected_skin)
            # ---------------------------------------------
            
            if sort_by == "Rekomendasi Terbaik": filtered_packages = filtered_packages.sort_values(["recommendation_score", "avg_rating"], ascending=[False, False])
            elif sort_by == "Rating Tertinggi": filtered_packages = filtered_packages.sort_values("avg_rating", ascending=False)
            elif sort_by == "Harga Terendah": filtered_packages = filtered_packages.sort_values("harga_paket", ascending=True)
            else: filtered_packages = filtered_packages.sort_values("harga_paket", ascending=False)
            
            st.subheader(f"{len(filtered_packages)} Rekomendasi Terbaik untuk Anda")
            
            cols = st.columns(3)
            for idx, (_, package) in enumerate(filtered_packages.iterrows()):
                with cols[idx % 3]:
                    skin_display = ", ".join([s.title() for s in package["jenis_kulit_list"]]) or "Semua Jenis Kulit"
                    items_html = "".join([f'<li><strong>{item["sub_kategori"].title()}</strong> ({item["size_ml"]} ml)</li>' for item in package["items_detail"]])
                    desc = package["deskripsi_paket"]
                    score_percent = int(package["recommendation_score"] * 100)
                    img_src = package.get('url_paket', create_placeholder_image())
                    img_tag = f'<img src="{img_src}">' if img_src.startswith('data:image') else '<div class="image-placeholder">📷<br>Gambar Produk</div>'
                    pakar_html = f"<div class='pakar-info'>🧑‍⚕️ {package['pakar']}</div>" if package.get('pakar') else ""

                    # --- PEMBARUAN TEKS REKOMENDASI ---
                    card_html = f"""
                    <div class="product-card">
                        {img_tag}
                        {pakar_html}
                        <div class="brand">{package['brand']}</div>
                        <h3>{package['paket_skincare']}</h3>
                        <div class="price">{format_rupiah(package['harga_paket'])}</div>
                        <div class="rating"><span>⭐ {package['avg_rating']:.1f}</span><span style="color: #7F8C8D;">Rating</span></div>
                        <div class="skin-types">{skin_display}</div>
                        <div class="description">{desc}</div>
                        <div class="items-list"><h4>Isi Paket:</h4><ul>{items_html}</ul></div>
                        <div class="recommendation-score">Tingkat Kesamaan: {score_percent}%</div>
                    </div>
                    """
                    # -----------------------------------
                    st.markdown(card_html, unsafe_allow_html=True)

except Exception as e:
    st.error(f"Terjadi kesalahan: {str(e)}")
    st.info("Silakan muat ulang halaman atau hubungi administrator.")

st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; color: #7F8C8D;">
    <p><strong>Sistem Rekomendasi Produk Kecantikan</strong></p>
    <p>Design by A² Developer</p>
</div>
""", unsafe_allow_html=True)