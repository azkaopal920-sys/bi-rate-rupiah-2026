# When the BI-Rate Is Not Enough to Halt the Rupiah's Slide

*Ketika BI-Rate Tidak Cukup Ampuh Meredam Pelemahan Rupiah.* December 2026, in Indonesian.
Azka Azfalah Nauval, Economics and Development Studies, Universitas Padjadjaran.
[Read the study (PDF)](kajian/) | [LinkedIn post](https://lnkd.in/p/gdxyxd-H)

**Question.** Bank Indonesia raised its policy rate five times in 2026. Why did the rupiah keep falling?

**Findings**
- From 2 January to 19 May the rupiah lost 5.8 log points. The dollar, Asian currencies and trend explain 2.4 of them, and 3.4 are left over.
- A 25 bps surprise hike goes with a 0.17% stronger rupiah on decision day. Five working days later the effect can no longer be told apart from zero.

![Actual rupiah against the model](grafik/PNG/Hal05_Gambar07.png)

## Method
- OLS on non-overlapping five-day changes, 2017 to 2025, 431 observations, Newey-West errors with four lags. The coefficients are then applied to 2026.
- Event study of 105 rate decisions, with the surprise measured against market consensus and HC3 errors.

## Files
| Folder | Contents |
|---|---|
| `kode/` | Python (01 regression, 02 surprises, 03 checks the numbers in the PDF, 04 Table 3, 05 robustness) and a Stata do-file. All 20 Stata checks match Python, see `hasil/log/Kajian_BI_Rate.log` |
| `kode/grafik/` | One script per chart, plus `jalankan_semua.py` to run them all |
| `hasil/` | Output tables and logs |
| `data/` | The columns that can be shared. `data/grafik/` holds values read back from the final charts, see `SUMBER.txt` there |
| `grafik/` | Charts, PNG and SVG |
| `CATATAN_METODE.md` | Notes on method, columns and known gaps (Indonesian) |

## Running the code
The scripts expect `data/data_harian.csv` and `data/data_keputusan_bi.csv`. Both hold XE, Trading Economics, Investing.com and Cboe (VIX) data, so they are not in this repository. The public files keep the Bank Indonesia, Federal Reserve and EIA columns. `CATATAN_METODE.md` lists every column and source, so the full files can be rebuilt.

```
pip install -r requirements.txt
python kode/01_regresi_utama.py
python kode/grafik/jalankan_semua.py
```

13 of the 21 chart scripts run on the public files alone. The other eight need the full files.

The chart scripts were rewritten after publication because the original plotting code was not kept. Their output was overlaid on the published charts to check it.

## My role
Topic, framework, data processing (Python, Stata), choice of findings, editing and layout (Canva). AI helped with source search, code, draft text, charts and checks.

## Limits
The results show association, not cause and effect. Bank Indonesia tends to raise rates when the rupiah is under pressure, so this study does not show that the policy failed.
