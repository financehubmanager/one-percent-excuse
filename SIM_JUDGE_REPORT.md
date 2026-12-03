# SIM_JUDGE_REPORT — The One Percent Excuse

- **Tanggal:** 3 Des 2026 ~07:45 WIB
- **Entry (NEW):** "I died at 1% with 214 tabs open. I closed 213 of them myself. Tab 214 was your flight check-in. It leaves in 40 minutes, with or without you." — 141 karakter / 141 byte, sha256 `9a869af734bac45065f89f4047fd47bac036dc84be1ad7808b1cf2e6302d9a3b`
- **Kriteria:** ~/workspace/makefun/judge-briefs.md §81 (k1–k5 berurut dari RULES.txt kit)
- **Provider: DeepSeek SAJA** (Sandbase, model deepseek/deepseek-v4.1-flash:free). **Gemini 429** pada percobaan pertama (3 Des ~07:38 WIB, "no retry left"). Kalibrasi DeepSeek TIDAK mentransfer 1:1 dari Gemini — verdict ini opini kedua/cadangan, bukan pengganti verdict Gemini.
- **Total:** 4 duel × 2 panggilan = 8 panggilan, 37.170 token. JSON duel: ~/workspace/makefun/sim-judge/work-one-percent/duel-*.json

## Verdict: WORTH SUBMIT

Panel win rate **4/4 = 1,00**. NEW menang semua duel. Tidak ada putaran fixer dari sim (verdict WORTH SUBMIT, bukan ITERASI LAGI). Entry ini versi pertama — tidak ada versi lama (OLD) untuk diduelkan; panel hanya melawan referensi top rank + baseline on-brief, sesuai aturan sim-judge untuk entry pertama.

## Hasil duel vs TOP RANK (wajib, aturan 2 Des 2026)

| Duel | Hasil | Margin | Kriteria penentu |
|---|---|---|---|
| NEW vs Excuse #1 final (796.665, 5.843 entry) | NEW menang 2/2 | +5,0 | k1 |
| NEW vs Fortune R2 #11 (68,7%) | NEW menang 2/2 | +5,0 | k1 |
| NEW vs Monday Commit v3 final #43 (66,6%) | NEW menang 2/2 | +5,0 | k1 |
| NEW vs baseline klise k5 on-brief ("I am at 1%. Please plug me in before I die.") | NEW menang 2/2 | +4,0 | k2 |

Referensi: `sim-judge/references/monday-excuse-ref-excuse1.json`, `fortune-r2-11.json`, `monday-excuse-ref-mondaycommit-v3.json`. Hanya dibaca untuk dinilai, TIDAK PERNAH disalin.

## CAVEAT JUJUR (wajib dibaca sebelum submit)

1. **Ketiga margin +5,0 vs referensi top rank TERINFLASI struktural.** Ketiga referensi itu off-subject untuk bounty ini (simulasi bounty, streak/keluarga, commit message prod) — mereka kalah k1 otomatis karena bukan lelucon laptop-mati-di-1%, bukan karena baris kita mengalahkan baris laptop top yang on-brief (referensi on-brief belum ada karena bounty blind dan field masih 0 submission saat kit diunduh). Semua 3 duel diputuskan di k1. **JANGAN menulis di laporan user bahwa sim memprediksi kemenangan atas #1.**
2. **Sinyal yang bermakna: +4,0 vs baseline klise k5 (on-brief).** Duel ini seri di k1 dan k3, diputus k2 ("A has a real comic turn; B is a flat plea") dan k5 (sudut tab/flight-check-in segar vs klise charger). Ini bukti baris ini mengalahkan lelucon 1% yang generik — tapi baseline itu lemah (dibuat sendiri sebagai klise), jadi +4,0 adalah batas bawah, bukan ukuran melawan kompetitor nyata.
3. **Kelemahan yang sim ungkap: k4 (satu napas).** Vs baseline, k4 dimenangkan B ("B is tighter and fits one breath more cleanly"); vs Fortune, k4 juga ke B ("A uses a multi-sentence setup, though it still pays off"). Baris 141 karakter dengan 4 kalimat adalah yang terpanjang di antara pola pemenang bounty sejenis (median ~90 byte). Bila R1 memberi skor rendah, revisi berikutnya harus memangkas kalimat tanpa menghilangkan beat kedua (flight check-in).
4. **Kelemahan lain (dari tester, dikonfirmasi sim secara implisit):** twist akhir mengandalkan konsekuensi situasi (ketinggalan pesawat) lebih daripada punchline yang bisa dikutip; "with or without you" sedikit penekanan berlebih, bukan info baru. Sim tidak menguji ini secara langsung karena semua duel diputus k1/k2.

## Gap skor vs top rank

Tidak ada gap skor numerik yang bisa ditulis jujur: referensi top rank bukan dari bounty ini (skor mereka 796.665 / 68,7% / 66,6% diukur di bounty lain dengan juri dan field berbeda), dan margin +5,0 adalah kemenangan brief-fit (k1), bukan selisih kualitas antar-baris sejenis. Yang terukur: NEW mengalahkan baseline on-brief dengan margin +4,0 di k2 — itu satu-satunya perbandingan sejenis di panel ini.

## Keputusan

Lanjut ke repo + push + bundle + submit (top-level). Bila R1 (3 Des 23:20 WIB) memberi skor rendah, revisi v2 harus: (a) pangkas ke ~90–110 karakter dengan tetap mempertahankan beat kedua berupa fakta/peristiwa baru, (b) ganti "with or without you" dengan punchline yang bisa dikutip.
