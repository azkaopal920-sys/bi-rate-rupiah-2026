"""Gambar 18 (hlm 13) | Faktor lain di Fase 1 setelah selisih imbal hasil dan IHSG dimasukkan (poin log)."""
from gaya import *

d = pd.read_csv(HASIL / "kontribusi_fase.csv").query("fase == 'Fase 1'").set_index("model").fillna(0)
g = Gambar(760, 225, 3226)
ax = g.kanvas()
S = 134.6
for i, (k, nama) in enumerate((("(2) Utama", "Dolar + Asia (utama)"), ("Utama + selisih", "+ selisih imbal hasil"), ("Utama + IHSG", "+ IHSG"), ("(4) Sentimen", "+ keduanya"))):
    x, y = 212, 42 + 45.7 * i
    g.teks(207, y + 18, nama, ha="right")
    for v, warna in ((d.selisih[k], BIRU), (d.ihsg[k], NAVY), (d.faktor_lain[k], MERAH)):
        if v == 0: continue
        ax.add_patch(plt.Rectangle((x, y), v * S, 26, color=warna, lw=0))
        kecil = v * S < 40
        g.teks(x + v * S + 7 if kecil else x + v * S / 2, y + 17.5, angka(v), warna if kecil else "white", tebal=True, ha="left" if kecil else "center")
        x += v * S
legenda(ax, [(213, BIRU, "Selisih imbal hasil"), (379, NAVY, "IHSG"), (470, MERAH, "Belum terjelaskan")], 21.5)
g.simpan("Hal13_Gambar18")
