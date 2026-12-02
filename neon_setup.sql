-- SIM Bawang Merah Nusantara: skrip Neon. Jalankan tiap bagian pada SQL Editor project yang namanya tertulis.
-- Sumber: Kementan Pusdatin, Outlook Bawang Merah 2023 (BPS diolah Pusdatin).

-- ======== PROJECT 1: db_PRODUKSI_WILAYAH ========
CREATE TABLE produksi_wilayah (
    tingkat VARCHAR(10) NOT NULL,
    provinsi VARCHAR(40) NOT NULL,
    wilayah VARCHAR(60) NOT NULL,
    tahun INT NOT NULL,
    produksi_ton DECIMAL(14,2) NOT NULL,
    sumber_id VARCHAR(10) NOT NULL,
    catatan TEXT,
    updated_at TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (tingkat, provinsi, wilayah, tahun)
);

INSERT INTO produksi_wilayah
(tingkat, provinsi, wilayah, tahun, produksi_ton, sumber_id, catatan)
VALUES
('provinsi', 'Jawa Tengah', 'Jawa Tengah', 2018, 445586, 'K01', NULL),
('provinsi', 'Jawa Tengah', 'Jawa Tengah', 2019, 481890, 'K01', NULL),
('provinsi', 'Jawa Tengah', 'Jawa Tengah', 2020, 611165, 'K01', NULL),
('provinsi', 'Jawa Tengah', 'Jawa Tengah', 2021, 564255, 'K01', NULL),
('provinsi', 'Jawa Tengah', 'Jawa Tengah', 2022, 556510, 'K01', NULL),
('provinsi', 'Jawa Timur', 'Jawa Timur', 2018, 367032, 'K01', NULL),
('provinsi', 'Jawa Timur', 'Jawa Timur', 2019, 407877, 'K01', NULL),
('provinsi', 'Jawa Timur', 'Jawa Timur', 2020, 454584, 'K01', NULL),
('provinsi', 'Jawa Timur', 'Jawa Timur', 2021, 500992, 'K01', NULL),
('provinsi', 'Jawa Timur', 'Jawa Timur', 2022, 478393, 'K01', NULL),
('provinsi', 'Nusa Tenggara Barat', 'Nusa Tenggara Barat', 2018, 212885, 'K01', NULL),
('provinsi', 'Nusa Tenggara Barat', 'Nusa Tenggara Barat', 2019, 188255, 'K01', NULL),
('provinsi', 'Nusa Tenggara Barat', 'Nusa Tenggara Barat', 2020, 188740, 'K01', NULL),
('provinsi', 'Nusa Tenggara Barat', 'Nusa Tenggara Barat', 2021, 222620, 'K01', NULL),
('provinsi', 'Nusa Tenggara Barat', 'Nusa Tenggara Barat', 2022, 201155, 'K01', NULL),
('provinsi', 'Jawa Barat', 'Jawa Barat', 2018, 167770, 'K01', NULL),
('provinsi', 'Jawa Barat', 'Jawa Barat', 2019, 173463, 'K01', NULL),
('provinsi', 'Jawa Barat', 'Jawa Barat', 2020, 164827, 'K01', NULL),
('provinsi', 'Jawa Barat', 'Jawa Barat', 2021, 170650, 'K01', NULL),
('provinsi', 'Jawa Barat', 'Jawa Barat', 2022, 193318, 'K01', NULL),
('provinsi', 'Sumatera Barat', 'Sumatera Barat', 2018, 113864, 'K01', NULL),
('provinsi', 'Sumatera Barat', 'Sumatera Barat', 2019, 122399, 'K01', NULL),
('provinsi', 'Sumatera Barat', 'Sumatera Barat', 2020, 153770, 'K01', NULL),
('provinsi', 'Sumatera Barat', 'Sumatera Barat', 2021, 200366, 'K01', NULL),
('provinsi', 'Sumatera Barat', 'Sumatera Barat', 2022, 207376, 'K01', NULL),
('provinsi', 'Sulawesi Selatan', 'Sulawesi Selatan', 2018, 92392, 'K01', NULL),
('provinsi', 'Sulawesi Selatan', 'Sulawesi Selatan', 2019, 101762, 'K01', NULL),
('provinsi', 'Sulawesi Selatan', 'Sulawesi Selatan', 2020, 124381, 'K01', NULL),
('provinsi', 'Sulawesi Selatan', 'Sulawesi Selatan', 2021, 183210, 'K01', NULL),
('provinsi', 'Sulawesi Selatan', 'Sulawesi Selatan', 2022, 175160, 'K01', NULL),
('provinsi', 'Sumatera Utara', 'Sumatera Utara', 2018, 16337, 'K01', NULL),
('provinsi', 'Sumatera Utara', 'Sumatera Utara', 2019, 18072, 'K01', NULL),
('provinsi', 'Sumatera Utara', 'Sumatera Utara', 2020, 29222, 'K01', NULL),
('provinsi', 'Sumatera Utara', 'Sumatera Utara', 2021, 53962, 'K01', NULL),
('provinsi', 'Sumatera Utara', 'Sumatera Utara', 2022, 64835, 'K01', NULL),
('provinsi', 'Bali', 'Bali', 2018, 24267, 'K01', NULL),
('provinsi', 'Bali', 'Bali', 2019, 19687, 'K01', NULL),
('provinsi', 'Bali', 'Bali', 2020, 14207, 'K01', NULL),
('provinsi', 'Bali', 'Bali', 2021, 23215, 'K01', NULL),
('provinsi', 'Bali', 'Bali', 2022, 31492, 'K01', NULL),
('provinsi', 'DI Yogyakarta', 'DI Yogyakarta', 2018, 14950, 'K01', NULL),
('provinsi', 'DI Yogyakarta', 'DI Yogyakarta', 2019, 16999, 'K01', NULL),
('provinsi', 'DI Yogyakarta', 'DI Yogyakarta', 2020, 18811, 'K01', NULL),
('provinsi', 'DI Yogyakarta', 'DI Yogyakarta', 2021, 29809, 'K01', NULL),
('provinsi', 'DI Yogyakarta', 'DI Yogyakarta', 2022, 22307, 'K01', NULL),
('provinsi', 'Jambi', 'Jambi', 2018, 10058, 'K01', NULL),
('provinsi', 'Jambi', 'Jambi', 2019, 9686, 'K01', NULL),
('provinsi', 'Jambi', 'Jambi', 2020, 11977, 'K01', NULL),
('provinsi', 'Jambi', 'Jambi', 2021, 13264, 'K01', NULL),
('provinsi', 'Jambi', 'Jambi', 2022, 16050, 'K01', NULL),
('provinsi', 'Provinsi lainnya', 'Provinsi lainnya', 2018, 38296, 'K01', NULL),
('provinsi', 'Provinsi lainnya', 'Provinsi lainnya', 2019, 40154, 'K01', NULL),
('provinsi', 'Provinsi lainnya', 'Provinsi lainnya', 2020, 43762, 'K01', NULL),
('provinsi', 'Provinsi lainnya', 'Provinsi lainnya', 2021, 42249, 'K01', NULL),
('provinsi', 'Provinsi lainnya', 'Provinsi lainnya', 2022, 35764, 'K01', NULL),
('nasional', 'Indonesia', 'Indonesia', 2018, 1503436, 'K01', NULL),
('nasional', 'Indonesia', 'Indonesia', 2019, 1580243, 'K01', NULL),
('nasional', 'Indonesia', 'Indonesia', 2020, 1815445, 'K01', NULL),
('nasional', 'Indonesia', 'Indonesia', 2021, 2004590, 'K01', NULL),
('nasional', 'Indonesia', 'Indonesia', 2022, 1982360, 'K01', NULL),
('kabupaten', 'Jawa Tengah', 'Kabupaten Brebes', 2022, 383680, 'K01', NULL),
('kabupaten', 'Jawa Tengah', 'Kabupaten Demak', 2022, 51081, 'K01', NULL),
('kabupaten', 'Jawa Tengah', 'Kabupaten lainnya', 2022, 121749, 'K01', NULL),
('kabupaten', 'Jawa Timur', 'Kabupaten Nganjuk', 2022, 193988, 'K01', 'Label sumber ''2022'', tetapi total tabel (500.992 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Jawa Timur', 'Kabupaten Probolinggo', 2022, 58481, 'K01', 'Label sumber ''2022'', tetapi total tabel (500.992 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Jawa Timur', 'Kabupaten Malang', 2022, 51221, 'K01', 'Label sumber ''2022'', tetapi total tabel (500.992 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Jawa Timur', 'Kabupaten Sampang', 2022, 39694, 'K01', 'Label sumber ''2022'', tetapi total tabel (500.992 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Jawa Timur', 'Kabupaten Bojonegoro', 2022, 33234, 'K01', 'Label sumber ''2022'', tetapi total tabel (500.992 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Jawa Timur', 'Kabupaten lainnya', 2022, 124373, 'K01', 'Label sumber ''2022'', tetapi total tabel (500.992 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Nusa Tenggara Barat', 'Kabupaten Bima', 2022, 142014, 'K01', 'Label sumber ''2022'', tetapi total tabel (222.620 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Nusa Tenggara Barat', 'Kabupaten Sumbawa', 2022, 31493, 'K01', 'Label sumber ''2022'', tetapi total tabel (222.620 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Nusa Tenggara Barat', 'Kabupaten lainnya', 2022, 49112, 'K01', 'Label sumber ''2022'', tetapi total tabel (222.620 ton) sama dengan angka provinsi 2021; kemungkinan data 2021. Perlu dicek.'),
('kabupaten', 'Jawa Barat', 'Kabupaten Bandung', 2022, 77279, 'K01', NULL),
('kabupaten', 'Jawa Barat', 'Kabupaten Cirebon', 2022, 40024, 'K01', NULL),
('kabupaten', 'Jawa Barat', 'Kabupaten Garut', 2022, 35011, 'K01', NULL),
('kabupaten', 'Jawa Barat', 'Kabupaten Majalengka', 2022, 33319, 'K01', NULL),
('kabupaten', 'Jawa Barat', 'Kabupaten lainnya', 2022, 7685, 'K01', NULL);

-- ======== PROJECT 2: db_NASIONAL ========
CREATE TABLE bawang_merah_nasional (
    tahun INT PRIMARY KEY,
    luas_jawa_ha DECIMAL(12,2),
    luas_luar_jawa_ha DECIMAL(12,2),
    luas_indonesia_ha DECIMAL(12,2),
    produksi_jawa_ton DECIMAL(14,2),
    produksi_luar_jawa_ton DECIMAL(14,2),
    produksi_indonesia_ton DECIMAL(14,2),
    harga_produsen_rp_kg DECIMAL(12,2),
    harga_konsumen_rp_kg DECIMAL(12,2),
    sumber_id VARCHAR(10) NOT NULL,
    catatan TEXT,
    updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE proyeksi_nasional (
    tahun INT PRIMARY KEY,
    jenis VARCHAR(10) NOT NULL,
    luas_panen_ha DECIMAL(12,2),
    produktivitas_ku_ha DECIMAL(8,2),
    produksi_ton DECIMAL(14,2),
    konsumsi_langsung_ton DECIMAL(14,2),
    tercecer_ton DECIMAL(14,2),
    bibit_ton DECIMAL(14,2),
    horeka_ton DECIMAL(14,2),
    industri_ton DECIMAL(14,2),
    impor_ton DECIMAL(14,2),
    ekspor_ton DECIMAL(14,2),
    neraca_ton DECIMAL(14,2),
    sumber_id VARCHAR(10) NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT now()
);

INSERT INTO bawang_merah_nasional
(tahun, luas_jawa_ha, luas_luar_jawa_ha, luas_indonesia_ha, produksi_jawa_ton, produksi_luar_jawa_ton, produksi_indonesia_ton, harga_produsen_rp_kg, harga_konsumen_rp_kg, sumber_id, catatan)
VALUES
(1990, 50315, 19766, 70081, NULL, NULL, 495183, 930, 1379, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1991, 48069, 22920, 70989, NULL, NULL, 509013, 857, 1282, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1992, 46638, 22275, 68913, NULL, NULL, 528311, 957, 1383, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1993, 53064, 22059, 75123, NULL, NULL, 561267, 1313, 1900, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1994, 56617, 28013, 84630, NULL, NULL, 636864, 1221, 1901, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1995, 48125, 29085, 77210, NULL, NULL, 592548, 1473, 2375, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1996, 62644, 33648, 96292, NULL, NULL, 768567, 1630, 2731, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1997, 54373, 34167, 88540, NULL, NULL, 605736, 1565, 2515, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1998, 51468, 28030, 79498, NULL, NULL, 599304, 4491, 8221, 'K01', 'Produksi Jawa/Luar Jawa 1990-1998 tidak dipakai: angka Lampiran 4 tidak konsisten dengan total nasional'),
(1999, 79519, 24770, 104289, 694520, 243773, 938293, 4996, 8518, 'K01', NULL),
(2000, 63779, 20259, 84038, 591948, 180870, 772818, 4300, 6206, 'K01', NULL),
(2001, 62489, 19658, 82147, 664999, 196151, 861150, 5129, 8246, 'K01', NULL),
(2002, 58394, 21473, 79867, 562762, 203810, 766572, 5241, 8966, 'K01', NULL),
(2003, 66626, 21403, 88029, 590110, 172685, 762795, 5407, 7005, 'K01', NULL),
(2004, 67250, 21457, 88707, 596181, 161218, 757399, 5118, 6635, 'K01', NULL),
(2005, 62485, 21129, 83614, 576247, 156363, 732610, 6524, 8124, 'K01', NULL),
(2006, 67279, 21909, 89188, 623998, 170933, 794931, 7566, 9667, 'K01', NULL),
(2007, 70319, 23375, 93694, 628950, 173860, 802810, 7491, 9470, 'K01', NULL),
(2008, 69764, 21575, 91339, 695503, 158112, 853615, 11558, 14668, 'K01', NULL),
(2009, 77188, 26821, 104009, 732233, 232931, 965164, 10953, 14050, 'K01', NULL),
(2010, 86309, 23325, 109634, 846793, 202141, 1048934, 11757, 18894, 'K01', NULL),
(2011, 68033, 25634, 93667, 686745, 206379, 893124, 12923, 25928, 'K01', NULL),
(2012, 70926, 28593, 99519, 733654, 230541, 964195, 12816, 21949, 'K01', NULL),
(2013, 75097, 23840, 98937, 789520, 221253, 1010773, 14801, 30751, 'K01', NULL),
(2014, 90912, 29792, 120704, 956652, 277332, 1233984, 15591, 26511, 'K01', NULL),
(2015, 86888, 35238, 122126, 886923, 342261, 1229184, 16025, 25246, 'K01', NULL),
(2016, 105006, 44629, 149635, 1005698, 441163, 1446860, 18678, 39274, 'K01', NULL),
(2017, 106154, 52018, 158172, 964493, 505662, 1470155, 26652, 31272, 'K01', NULL),
(2018, 104862, 51917, 156779, 996217, 507219, 1503436, 21673, 27680, 'K01', NULL),
(2019, 108591, 50604, 159195, 1081773, 498470, 1580243, 23310, 30082, 'K01', NULL),
(2020, 130070, 56830, 186900, 1250790, 564656, 1815445, 26684, 37494, 'K01', NULL),
(2021, 128906, 65669, 194575, 1266897, 737693, 2004590, 23914, 30641, 'K01', NULL),
(2022, 125232, 59752, 184984, 1251902, 730458, 1982360, 27084, 36345, 'K01', NULL);

INSERT INTO proyeksi_nasional
(tahun, jenis, luas_panen_ha, produktivitas_ku_ha, produksi_ton, konsumsi_langsung_ton, tercecer_ton, bibit_ton, horeka_ton, industri_ton, impor_ton, ekspor_ton, neraca_ton, sumber_id)
VALUES
(2022, 'aktual', 184984, 107.2, 1982360, 833777, 163743, 198236, 165579, 165579, 701, 4143, 452004, 'K01'),
(2023, 'proyeksi', 199567, 107.43, 2143972, 825498, 177092, 214397, 40527, 40527, 1089, 2565, 844455, 'K01'),
(2024, 'proyeksi', 207271, 109.53, 2270311, 845375, 187528, 227031, 47070, 47070, 1317, 1317, 916238, 'K01'),
(2025, 'proyeksi', 214975, 111.49, 2396650, 857929, 197963, 239665, 36554, 36554, 1094, 1094, 1027985, 'K01'),
(2026, 'proyeksi', 222680, 113.3, 2522989, 877540, 208399, 252299, 28387, 28387, 909, 909, 1127978, 'K01'),
(2027, 'proyeksi', 230384, 115.0, 2649328, 896740, 218834, 264933, 22045, 22045, 755, 755, 1224731, 'K01');

-- ======== PROJECT 3: db_PERDAGANGAN ========
CREATE TABLE perdagangan_konsumsi (
    tahun INT PRIMARY KEY,
    vol_ekspor_ton DECIMAL(14,2),
    nilai_ekspor_ribu_usd DECIMAL(14,2),
    vol_impor_ton DECIMAL(14,2),
    nilai_impor_ribu_usd DECIMAL(14,2),
    konsumsi_perkapita_kg DECIMAL(6,2),
    jumlah_penduduk_juta DECIMAL(8,3),
    konsumsi_nasional_ribu_ton DECIMAL(10,2),
    sumber_id VARCHAR(10) NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT now()
);

INSERT INTO perdagangan_konsumsi
(tahun, vol_ekspor_ton, nilai_ekspor_ribu_usd, vol_impor_ton, nilai_impor_ribu_usd, konsumsi_perkapita_kg, jumlah_penduduk_juta, konsumsi_nasional_ribu_ton, sumber_id)
VALUES
(1996, 7171, 1621, 42057, 15647, NULL, NULL, NULL, 'K01'),
(1997, 3189, 778, 43084, 14381, NULL, NULL, NULL, 'K01'),
(1998, 176, 47, 43017, 11500, NULL, NULL, NULL, 'K01'),
(1999, 8603, 2771, 35775, 9068, NULL, NULL, NULL, 'K01'),
(2000, 6753, 1835, 56711, 12914, NULL, NULL, NULL, 'K01'),
(2001, 5992, 1671, 47946, 12475, NULL, NULL, NULL, 'K01'),
(2002, 6816, 2189, 32929, 9069, 2.21, 211.439, 466.36, 'K01'),
(2003, 5402, 2421, 42008, 12370, 2.23, 214.251, 477.03, 'K01'),
(2004, 4637, 1889, 48927, 14240, 2.2, 217.077, 476.53, 'K01'),
(2005, 4259, 1520, 53071, 15412, 2.37, 219.898, 520.56, 'K01'),
(2006, 15701, 6366, 78462, 30106, 2.09, 222.735, 464.56, 'K01'),
(2007, 9357, 3492, 107649, 44097, 3.01, 225.59, 679.9, 'K01'),
(2008, 12314, 4534, 128015, 53814, 2.74, 228.455, 626.58, 'K01'),
(2009, 12822, 4348, 67330, 28942, 2.52, 231.294, 583.72, 'K01'),
(2010, 3234, 1814, 73270, 33862, 2.53, 234.139, 592.12, 'K01'),
(2011, 13792, 6594, 160467, 77444, 2.36, 236.973, 559.75, 'K01'),
(2012, 18754, 8552, 120354, 53615, 2.76, 239.816, 662.75, 'K01'),
(2013, 4982, 2985, 93737, 52814, 2.06, 242.646, 501.03, 'K01'),
(2014, 4439, 2978, 74903, 28309, 2.49, 245.433, 610.44, 'K01'),
(2015, 9434, 8706, 17698, 6092, 2.71, 255.462, 692.67, 'K01'),
(2016, 1643, 928, 1664, 2030, 2.83, 258.497, 730.55, 'K01'),
(2017, 7623, 9537, 194, 374, 2.57, 261.356, 671.71, 'K01'),
(2018, 6262, 6994, 228, 510, 2.76, 264.162, 728.65, 'K01'),
(2019, 8767, 10586, 241, 545, 2.8, 266.912, 747.37, 'K01'),
(2020, 8534, 13741, 900, 1357, 2.7, 270.204, 729.82, 'K01'),
(2021, 4143, 7097, 701, 793, 2.93, 272.679, 797.86, 'K01'),
(2022, 2565, 4180, 1089, 1492, 3.02, 275.72, 833.78, 'K01');

-- ======== PROJECT 4: db_PUSAT_BAWANG_MERAH (tabel kosong; diisi Colab, kecuali sumber_data) ========
CREATE TABLE wilayah_pusat (
    tingkat VARCHAR(10) NOT NULL,
    provinsi VARCHAR(40) NOT NULL,
    wilayah VARCHAR(60) NOT NULL,
    tahun INT NOT NULL,
    produksi_ton DECIMAL(14,2) NOT NULL,
    pangsa_persen DECIMAL(6,2),
    pertumbuhan_persen DECIMAL(8,2),
    peringkat INT,
    sumber_id VARCHAR(10),
    catatan TEXT,
    updated_at TIMESTAMPTZ,
    PRIMARY KEY (tingkat, provinsi, wilayah, tahun)
);

CREATE TABLE nasional_pusat (
    tahun INT PRIMARY KEY,
    luas_jawa_ha DECIMAL(12,2),
    luas_luar_jawa_ha DECIMAL(12,2),
    luas_indonesia_ha DECIMAL(12,2),
    produksi_jawa_ton DECIMAL(14,2),
    produksi_luar_jawa_ton DECIMAL(14,2),
    produksi_indonesia_ton DECIMAL(14,2),
    harga_produsen_rp_kg DECIMAL(12,2),
    harga_konsumen_rp_kg DECIMAL(12,2),
    vol_ekspor_ton DECIMAL(14,2),
    nilai_ekspor_ribu_usd DECIMAL(14,2),
    vol_impor_ton DECIMAL(14,2),
    nilai_impor_ribu_usd DECIMAL(14,2),
    konsumsi_perkapita_kg DECIMAL(6,2),
    jumlah_penduduk_juta DECIMAL(8,3),
    konsumsi_nasional_ribu_ton DECIMAL(10,2),
    produktivitas_indonesia_ton_ha DECIMAL(8,2),
    produktivitas_jawa_ton_ha DECIMAL(8,2),
    produktivitas_luar_jawa_ton_ha DECIMAL(8,2),
    margin_harga_rp_kg DECIMAL(12,2),
    margin_harga_persen DECIMAL(6,2),
    neraca_perdagangan_ton DECIMAL(14,2),
    rasio_produksi_konsumsi DECIMAL(8,2),
    catatan TEXT,
    updated_at TIMESTAMPTZ
);

CREATE TABLE proyeksi_pusat (
    tahun INT PRIMARY KEY,
    jenis VARCHAR(10) NOT NULL,
    luas_panen_ha DECIMAL(12,2),
    produktivitas_ku_ha DECIMAL(8,2),
    produksi_ton DECIMAL(14,2),
    konsumsi_langsung_ton DECIMAL(14,2),
    tercecer_ton DECIMAL(14,2),
    bibit_ton DECIMAL(14,2),
    horeka_ton DECIMAL(14,2),
    industri_ton DECIMAL(14,2),
    impor_ton DECIMAL(14,2),
    ekspor_ton DECIMAL(14,2),
    neraca_ton DECIMAL(14,2),
    sumber_id VARCHAR(10),
    updated_at TIMESTAMPTZ
);

CREATE TABLE sumber_data (
    sumber_id VARCHAR(10) PRIMARY KEY,
    nama_sumber TEXT NOT NULL,
    jenis_sumber VARCHAR(60),
    url TEXT,
    peringkat INT NOT NULL,
    keterangan TEXT
);

CREATE TABLE ntb_kabupaten (
    kabupaten VARCHAR(60) NOT NULL,
    tahun INT NOT NULL,
    produksi_ton DECIMAL(14,2),
    luas_panen_ha DECIMAL(12,2),
    produktivitas_ton_ha DECIMAL(8,2),
    sumber_id VARCHAR(10),
    updated_at TIMESTAMPTZ,
    PRIMARY KEY (kabupaten, tahun)
);

INSERT INTO sumber_data (sumber_id, nama_sumber, jenis_sumber, url, peringkat, keterangan)
VALUES
('K01', 'Kementan Pusdatin - Outlook Bawang Merah 2023 (sumber: BPS, diolah Pusdatin)', 'Kementerian / BPS', 'https://satudata.pertanian.go.id/assets/docs/publikasi/Outlook_Bawang_Merah_2023.pdf', 1, 'Lampiran 1-12 dan Tabel 5.1-5.4; seluruh data nasional, provinsi, kabupaten sentra, harga, perdagangan, konsumsi, proyeksi'),
('K02', 'Satu Data NTB - Produksi, Luas Panen dan Produktivitas Bawang Merah berdasarkan Kabupaten/Kota (Dinas Pertanian dan Perkebunan NTB)', 'Pemerintah daerah', 'https://data.ntbprov.go.id/index.php/dataset/9d3dc4bd-4c71-44b3-8505-6203658f9fd6/show', 1, 'Opsional: diunggah manual dari tombol Download CSV (periode 2013-2025 menurut halaman dataset)');
