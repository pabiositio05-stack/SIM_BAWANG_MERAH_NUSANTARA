# 🧅 Bawang Merah Nusantara

Dashboard Streamlit untuk memantau produksi, produktivitas, harga, perdagangan, konsumsi, dan proyeksi bawang merah Indonesia, dengan sorotan provinsi sentra dan Sumatera Utara.

**Alur data:** 3 project Neon sumber → notebook Colab (validasi + sinkronisasi + kolom turunan) → project Neon pusat → dashboard Streamlit.

## Sumber data
Kementan Pusdatin, *Outlook Bawang Merah 2023* (bersumber BPS, diolah Pusdatin): produksi 10 provinsi sentra 2018–2022, kabupaten sentra, luas panen, produksi, dan harga nasional 1990–2022, ekspor-impor 1996–2022, konsumsi 2002–2022, proyeksi 2023–2027.
Sumber kedua opsional: Satu Data NTB (produksi, luas panen, produktivitas per kabupaten/kota NTB, diunggah manual).
Tidak ada data simulasi. Catatan kualitas data ada pada tab *Data & Sumber*.

## Struktur repo
```
app.py                          dashboard Streamlit
requirements.txt
.streamlit/config.toml          tema
.streamlit/secrets.toml.example contoh kredensial (secrets.toml asli tidak di-commit)
notebooks/Praktikum_SIM_BAWANG_MERAH_NUSANTARA_Sinkronisasi.ipynb
sql/neon_setup.sql              DDL + INSERT semua project Neon
```

## 1. Akun read-only untuk dashboard (disarankan)
Di Neon Console project `db_PUSAT_BAWANG_MERAH`: *Roles & Databases → Add role* (`dashboard_ro`, simpan password). Lalu di SQL Editor:
```sql
GRANT USAGE ON SCHEMA public TO dashboard_ro;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO dashboard_ro;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO dashboard_ro;
```
Ambil connection string untuk role tersebut (dialog *Connect* → pilih role).

## 2. Jalankan lokal
```bash
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml   # isi pusat_url
streamlit run app.py
```

## 3. Upload ke GitHub
```bash
git init
git add .
git status                      # pastikan secrets.toml TIDAK tampil
git commit -m "Dashboard Bawang Merah Nusantara"
git branch -M main
git remote add origin https://github.com/USERNAME/bawang-merah-nusantara.git
git push -u origin main
```
Buat repository kosong lebih dulu di github.com (*New repository*, tanpa README). Password GitHub diganti *Personal Access Token*.

## 4. Deploy di Streamlit Community Cloud
1. share.streamlit.io → login dengan GitHub → **Create app**.
2. Pilih repository, branch `main`, file `app.py`.
3. **Advanced settings → Secrets**:
```toml
[neon]
pusat_url = "postgresql://dashboard_ro:PASSWORD@HOST.neon.tech/neondb?sslmode=require"
```
4. **Deploy**. Alamat `https://NAMA.streamlit.app` muncul setelah 2–3 menit.

## 5. Memperbarui data
Ubah data di project sumber → jalankan ulang notebook sinkronisasi → dashboard memuat ulang maksimal 10 menit kemudian (atau tombol *Muat ulang data*).

## Masalah umum
- *Gagal terhubung ke database*: periksa Secrets; Neon gratis tidur saat idle, muat ulang setelah beberapa detik.
- *Tabel pusat masih kosong*: notebook sinkronisasi belum dijalankan.
- Tab NTB hanya muncul setelah sel 11 notebook (unggah CSV NTB) dijalankan.

Bukan publikasi resmi BPS/Kementan.
