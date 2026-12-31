# Data dan kode: Ketika BI-Rate Tidak Cukup Ampuh Meredam Pelemahan Rupiah

Azka, Desember 2026

## Isi

| Berkas | Isi |
|---|---|
| `data/data_harian.csv` | Kurs, dolar, minyak, VIX, imbal hasil, dan IHSG harian, Desember 2016-22 Desember 2026 |
| `data/data_keputusan_bi.csv` | Keputusan BI-Rate sejak 2017, konsensus, kejutan, dan gerak rupiah sesudahnya |
| `kode/01_regresi_utama.py` | Tabel 1, kontribusi per fase (Gambar 8), dan Gambar 18 |
| `kode/02_kejutan_birate.py` | Kejutan BI-Rate (Gambar 22) dan hari keputusan di Tabel 3 |
| `kode/03_cek_angka_naskah.py` | Mencocokkan 64 angka di PDF dengan data dan hasil |
| `kode/04_tabel3_siklus.py` | Kolom "sekitar satu bulan kemudian" di Tabel 3 |
| `kode/05_uji_ketahanan.py` | Uji ketahanan halaman 6 dan korelasi mingguan halaman 13 |
| `kode/grafik/` | Kode 21 gambar, satu berkas per gambar. `jalankan_semua.py` membuat semuanya |
| `data/grafik/` | Data gambar yang dibaca kembali dari grafik final, lihat `SUMBER.txt` |
| `kode/Kajian_BI_Rate.do` | Versi Stata untuk regresi utama, faktor lain, dan kejutan BI-Rate |
| `hasil/` | Keluaran kode Python, log di `hasil/log`, pengecekan di `hasil/cek` |
| `grafik/PNG` | 22 berkas grafik yang dipakai di PDF. Gambar 1 dan tabel dibuat di Canva |
| `grafik` | Hasil kode grafik, PNG dan SVG |
| `kajian/` | PDF final |

## Cara menjalankan

- **Stata:** sesuaikan baris `cd` dan `global`, lalu jalankan `kode/Kajian_BI_Rate.do`. Sudah dijalankan pada 31 Desember 2026, 20 dari 20 pengecekan cocok dengan Python. Lognya ada di `hasil/log/Kajian_BI_Rate.log`.
- **Python:** `pip install pandas numpy statsmodels`, lalu `python kode/01_regresi_utama.py`
- **Grafik:** `python kode/grafik/jalankan_semua.py` (butuh matplotlib)

## Tiga angka yang paling mungkin ditanyakan

**3,4 poin faktor lain di Fase 1**
Rupiah melemah 5,77 poin log dari 2 Januari sampai 19 Mei 2026. Koefisien model utama (dilatih pada 2017-2025) dikalikan perubahan aktual menghasilkan: dolar -0,27, mata uang Asia +1,95, tren +0,73, jumlahnya 2,41. Sisanya 5,77 - 2,41 = 3,36.

**0,46 koefisien dolar**
Bila dolar luas menguat 1% dalam seminggu, rupiah rata-rata melemah sekitar 0,46%, dengan mata uang Asia dianggap tetap.

**-0,17% efek kejutan**
Kejutan = keputusan BI dikurangi konsensus. Setiap 25 bps di atas perkiraan berkaitan dengan penguatan rupiah 0,17% pada hari keputusan (selang 95%: -0,31 sampai -0,03). Lima hari kemudian -0,15, tetapi selangnya -0,46 sampai +0,17, sehingga tidak dapat dibedakan dari nol.

## Catatan metode

- Rupiah memakai JISDOR. Dolar luas dan imbal hasil AS 10 tahun pada selisih diberi jeda satu hari, karena JISDOR terbit sebelum pasar AS buka.
- Sampel: perubahan 5 hari kerja yang tidak saling tumpang tindih, 431 observasi.
- Galat baku: Newey-West 4 lag untuk regresi utama, HC3 untuk kejutan.
- Perintah `newey` di Stata memakai koreksi sampel kecil, jadi galat bakunya bisa berbeda sampai 0,003 dari Tabel 1. Koefisiennya sama.
- Hari libur diisi dengan nilai terakhir yang tersedia (kecuali JISDOR).
- Hasil menunjukkan keterkaitan, bukan hubungan sebab-akibat.

## Kolom `data_harian.csv`

`jisdor`, `idr_xe`, `myr`, `thb`, `php`, `inr`: kurs per dolar AS. `dolar_luas`: indeks dolar luas. `brent`: US$/barel. `vix`: indeks. `ust2`, `ust10`, `sbn10`: imbal hasil, persen. `ihsg`: indeks.

## Kolom `data_keputusan_bi.csv`

`bi_rate`, `perubahan`, `konsensus`, `kejutan`: poin persentase. `xe_hari0`, `xe_hari5`, `jisdor_hari1`: perubahan USD/IDR (%) sejak sehari sebelum keputusan; positif = rupiah melemah. `xe_hari0_bersih`: setelah dikurangi pengaruh dolar dan mata uang Asia. `xe_20hari_sebelum`: gerak 20 hari kerja sebelumnya.

## Sumber dan izin

Bank Indonesia (JISDOR, BI-Rate), FRED (dolar luas, Brent, VIX, imbal hasil AS), XE (kurs), Trading Economics dan Investing.com (SBN 10 tahun, IHSG, konsensus).

**Sebelum mengunggah ke tempat publik:** data XE, Trading Economics, dan Investing.com umumnya tidak boleh disebarkan ulang. Bagikan kodenya saja, lalu cantumkan sumbernya supaya pembaca mengunduh sendiri.

## Uji ketahanan (halaman 6 dan 13)

- **Rentang faktor lain:** dengan mengubah satu pilihan setiap kali, hasilnya 2,6-5,3 poin selama IHSG tidak masuk model. Kalau IHSG masuk, faktor lain turun menjadi 0,2-0,8, dan bisa sedikit negatif dengan kurs XE.
- **Satu dari sepuluh:** 10,1% jendela 85 hari selama 2017-2025 punya sisa sebesar Fase 1 atau lebih.
- **Beda antarfase:** tidak signifikan (p = 0,23 sampai 0,51, tergantung hari mulai minggu).
- **Korelasi mingguan 2026 dengan selisih imbal hasil:** -0,03 sampai +0,18, jadi memang hampir tidak ada.
- **Tabel 3:** satu bulan = 21 hari kerja. Pada 20 hari hasilnya +0,2, 0,0, dan +0,3.

## Kode grafik

Kode grafik yang pertama tidak tersimpan. Kode di `kode/grafik` ditulis ulang pada 30 Desember 2026, lalu hasilnya ditumpuk dengan gambar di PDF. Bentuk dan angkanya sama, letak tulisan bisa bergeser beberapa piksel.

## Yang belum lengkap

- **Berkas asli** untuk Gambar 3, 4, 10, 11 kanan, 12, 13, 16, 19, dan 20. Sementara ini memakai hasil baca balik di `data/grafik`. Sebagian sudah dicocokkan lagi dengan sumbernya, lihat `data/grafik/SUMBER.txt`.
