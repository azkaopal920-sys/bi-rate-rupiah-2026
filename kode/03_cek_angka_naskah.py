"""Mencocokkan angka di PDF dengan hitungan dari data/ dan hasil/.
Jalankan setelah 01 dan 02: python kode/03_cek_angka_naskah.py     (butuh pypdfium2)
Yang dicek hanya angka yang datanya ada di folder ini. Bagian yang belum punya data ditulis di README.
Tiap baris CEK: halaman, potongan kalimat, lalu (angka tertulis, hasil hitungan, toleransi pembulatan)."""
import csv, re, sys
from pathlib import Path
import pandas as pd
import pypdfium2 as pdfium
sys.stdout.reconfigure(encoding="utf-8")
AKAR = Path(__file__).resolve().parents[1]
d = pd.read_csv(AKAR / "data" / "data_harian.csv", parse_dates=["tanggal"], index_col="tanggal")
e = pd.read_csv(AKAR / "data" / "data_keputusan_bi.csv", parse_dates=["tanggal"])
k = pd.read_csv(AKAR / "hasil" / "tabel1_koefisien.csv").set_index(["model", "variabel"])
f = pd.read_csv(AKAR / "hasil" / "kontribusi_fase.csv").set_index(["model", "fase"])
g = pd.read_csv(AKAR / "hasil" / "gambar22_kejutan.csv").set_index("ukuran")
A, M, Z = "2026-01-02", "2026-05-19", "2026-12-18"                 # awal tahun, sehari sebelum BI-Rate naik, akhir data utama
ubah = lambda c, a, z: 100 * (d[c][z] / d[c][a] - 1)
def dua_hari(c, t): i = d.index.get_loc(pd.Timestamp(t)); return 100 * (d[c].iloc[i + 1] / d[c].iloc[i - 1] - 1)
selisih = 100 * (d.sbn10 - d.ust10); akhir25 = "2025-12-31"
naik = e[(e.perubahan > 0) & (e.tanggal >= "2018")]; siklus = naik.tanggal.dt.year.map(lambda t: "2018" if t == 2018 else "2022" if t < 2026 else "2026")
h0, n = naik.groupby(siklus).xe_hari0.mean(), naik.groupby(siklus).size()
U, S4 = "(2) Utama", "(4) Sentimen"; T3, D1, B0 = .00051, .0501, .501
def koef(v, *m): return [(t, k.koefisien[(x, v)], T3) for t, x in m]
CEK = [
 (1, "Rp18.423 per dolar AS", [(18423, d.jisdor[Z], 0)]), (1, "Rp16.741", [(16741, d.jisdor["2020-04"].max(), 0)]), (1, "Rp13.485", [(13485, d.jisdor["2017-01-03":].iloc[0], 0)]),
 (1, "hampir Rp1.700 lebih mahal", [(1700, d.jisdor[Z] - d.jisdor[A], 5)]),
 (2, "Rp17.719 per dolar AS", [(17719, d.jisdor[M], 0)]),
 (3, "naik kumulatif 150 basis poin menjadi 6,25%", [(150, 100 * e[e.tanggal >= "2026"].perubahan.sum(), .01), (6.25, e.bi_rate.iloc[-1], 0)]),
 (3, "melemah 4,0% dari 19 Mei", [(4.0, ubah("jisdor", M, Z), D1)]),
 (4, "nyaris tidak bergerak (−0,1%), tetapi rupiah melemah 5,9%", [(-.1, ubah("dolar_luas", A, M), D1), (5.9, ubah("jisdor", A, M), D1)]),
 (4, "dolar menguat 5,4% dan rupiah melemah sebesar 4,0%", [(5.4, ubah("dolar_luas", M, Z), D1), (4.0, ubah("jisdor", M, Z), D1)]),
 (5, "sudah 3,4 poin lebih lemah", [(3.4, f.faktor_lain[(U, "Fase 1")], D1)]),
 (5, "menyempit menjadi 2,2 poin", [(2.2, f.faktor_lain[(U, "Fase 1")] + f.faktor_lain[(U, "Fase 2")], D1)]),
 (5, "menyumbang 3,4 dari 5,8 poin", [(5.8, f.total[(U, "Fase 1")], D1)]), (5, "menahan pelemahan 1,2 poin", [(-1.2, f.faktor_lain[(U, "Fase 2")], D1)]),
 (6, "0,715*** (0,116) 0,463*** (0,134) 0,432*** (0,139) 0,303*** (0,075)", koef("dolar", (.715, "(1) Dolar"), (.463, U), (.432, "(3) Global"), (.303, S4)) + [(.116, k.galat_baku[("(1) Dolar", "dolar")], T3), (.134, k.galat_baku[(U, "dolar")], T3), (.139, k.galat_baku[("(3) Global", "dolar")], T3), (.075, k.galat_baku[(S4, "dolar")], T3)]),
 (6, "0,570*** (0,092) 0,607*** (0,097) 0,538*** (0,084)", koef("asia", (.570, U), (.607, "(3) Global"), (.538, S4))),
 (6, "−0,007 (0,008)", koef("brent", (-.007, "(3) Global"))), (6, "0,003 (0,003)", koef("vix", (.003, "(3) Global"))), (6, "−0,646* (0,384)", koef("ust2", (-.646, "(3) Global"))),
 (6, "1,663*** (0,299)", koef("selisih", (1.663, S4))), (6, "0,320 0,394 0,409 0,498", [(t, k.r2[(m, "dolar")], T3) for t, m in ((.320, "(1) Dolar"), (.394, U), (.409, "(3) Global"), (.498, S4))]),
 (6, "5,3 3,4 4,0 0,8", [(t, f.faktor_lain[(m, "Fase 1")], D1) for t, m in ((5.3, "(1) Dolar"), (3.4, U), (4.0, "(3) Global"), (.8, S4))]),
 (6, "431 observasi", [(431, k.n[(U, "dolar")], 0)]), (6, "rupiah sekitar 0,46%", [(.46, k.koefisien[(U, "dolar")], .0051)]),
 (10, "IHSG kehilangan sekitar 41% nilainya, sedangkan rupiah sekitar 9%", [(41, 100 - 100 * d.ihsg.iloc[-1] / d.ihsg[A], B0), (9, 100 - 100 * d.jisdor[A] / d.jisdor.iloc[-1], B0)]),
 (11, "bertambah 201 basis poin", [(201, 100 * (d.sbn10.iloc[-1] - d.sbn10[akhir25]), B0)]), (11, "Sebanyak 80 basis poin", [(80, 100 * (d.ust10.iloc[-1] - d.ust10[akhir25]), B0)]),
 (11, "121 basis poin", [(121, selisih.iloc[-1] - selisih[akhir25], B0)]), (11, "dari 182 ke 315 bps", [(182, selisih["2026-09-30"], B0), (315, selisih.iloc[-1], B0)]),
 (12, "IHSG turun 14,8% dalam dua hari, rupiah hanya melemah 0,1%", [(-14.8, dua_hari("ihsg", "2026-10-16"), D1), (.1, abs(dua_hari("idr_xe", "2026-10-16")), D1)]),
 (13, "rupiah sekitar 0,19%", [(.19, k.koefisien[("Utama + selisih", "selisih")] / 10, .0051)]), (13, "menyusut dari 3,4 menjadi 0,8 poin", [(.8, f.faktor_lain[(S4, "Fase 1")], D1)]),
 (14, "melemah sekitar 1,3% dalam 20 hari", [(1.3, naik.xe_20hari_sebelum.mean(), D1)]), (14, "Pola 19 kenaikan BI-Rate", [(19, len(naik), 0)]),
 (15, "105 keputusan sejak 2018", [(105, e.kejutan.notna().sum(), 0)]), (15, "0,17%", [(-.17, g.efek_25bps["Hari keputusan (XE)"], .0051)]),
 (15, "2018 6 −0,3", [(6, n["2018"], 0), (-.3, h0["2018"], D1)]), (15, "2022–2024 8 +0,1", [(8, n["2022"], 0), (.1, h0["2022"], D1)]), (15, "2026 5 −0,5", [(5, n["2026"], 0), (-.5, h0["2026"], D1)]),
 (15, "rupiah menguat 1,5%", [(-1.5, e.set_index("tanggal").xe_hari0["2026-06-09"], D1)]), (17, "(−3,7 poin)", [(-3.7, f.faktor_lain[(S4, "Fase 2")], D1)]),
]
# ---------------------------------------------------------------- pencocokan
pdf = pdfium.PdfDocument(next((AKAR / "kajian").glob("*.pdf")))
rapi = lambda t: re.sub(r"\s+", " ", t.replace("\ufffe", "-").replace("\u00ad", "")).replace("- ", "-")
HAL = {i + 1: rapi(p.get_textpage().get_text_range()) for i, p in enumerate(pdf)}
hasil, salah = [], 0
for hlm, kalimat, daftar in CEK:
    ada = rapi(kalimat) in HAL[hlm]
    ok = ada and all(abs(t - float(h)) <= tol for t, h, tol in daftar); salah += not ok
    hasil.append((hlm, kalimat, "; ".join(f"{t} = {float(h):.3f}" for t, h, _ in daftar), "cocok" if ok else "PERIKSA" if ada else "KALIMAT TIDAK KETEMU"))
    if not ok: print("  ", hasil[-1])
(AKAR / "hasil" / "cek").mkdir(parents=True, exist_ok=True)
with open(AKAR / "hasil" / "cek" / "cek_angka_naskah.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["halaman", "potongan_naskah", "tertulis_dan_hasil_hitung", "status"]); w.writerows(hasil)
print(len(CEK), "potongan naskah,", sum(len(d) for *_, d in CEK), "angka. Perlu diperiksa:", salah)
