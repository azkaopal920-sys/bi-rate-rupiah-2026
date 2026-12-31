"""Gambar 7 (hlm 5) | Pelemahan rupiah kumulatif 2026 dan perkiraan model utama (poin log)."""
from gaya import *

d = data_harian()
x = pd.DataFrame({"rupiah": 100 * np.log(d.jisdor), "asia": 100 * np.log(d[["myr", "thb", "php", "inr"]]).mean(axis=1),
                  "dolar": (100 * np.log(d.dolar_luas)).shift(1)})["2026-01-02":"2026-12-18"]
b = pd.read_csv(HASIL / "tabel1_koefisien.csv").query("model == '(2) Utama'").set_index("variabel").koefisien
x -= x.iloc[0]
model = x.dolar * b.dolar + x.asia * b.asia + b.const * np.arange(len(x)) / 5
g = Gambar(760, 411.4, 2845)
ax = g.bidang(26, 8, 666, 381, (tgl(0), tgl(350.7)), (-3, 12.45), (0, 5, 10))
ax.fill_between(x.index, model, x.rupiah, color="#F3D9DB", lw=0)
ax.plot(x.index, model, color=ABU, lw=3.2)
ax.plot(x.index, x.rupiah, color=NAVY, lw=3.2)
for t in data_keputusan().query("perubahan > 0").loc["2026":].index:
    ax.axvline(t, color=MERAH, lw=1.6, ls=(0, (4, 2.5)))
for y, warna, baris in ((71, NAVY, ["Aktual", angka(x.rupiah.iloc[-1], 1, True)]), (123, "#6F7780", ["Perkiraan", "model " + angka(model.iloc[-1], 1, True)])):
    for i, t in enumerate(baris):
        g.teks(673, y + 18 * i, t, warna, tebal=True)
puncak = (x.rupiah - model)["2026-05-19"]
g.teks(181, 111, f"Jarak {angka(puncak)} poin", MERAH, tebal=True, ha="center")
g.kanvas().plot([194, 275], [120, 209], color=MERAH, lw=1.4)
g.teks(151.5, 29, "BI-Rate tetap 4,75%", ha="center")
g.teks(470, 29, "BI-Rate naik lima kali (garis merah)", MERAH, ha="center")
sumbu_y(ax, (0, 5, 10))
sumbu_x(ax, *awal_bulan())
g.simpan("Hal05_Gambar07")
