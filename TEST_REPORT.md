# TEST_REPORT — The One Percent Excuse

- Bounty: `u-pad1221-the-one-percent-excuse-81abf91a` — "The One Percent Excuse", $2, program/v1
- Tester: independen (bukan builder). Verifikasi dari nol, 3 Des 2026.
- Repo lokal: `~/workspace/makefun/one-percent-excuse/` (main.py, README.md, LICENSE, .makefun/owner.json, BUILD_REPORT.md)
- Kriteria juri: `~/workspace/makefun/judge-briefs.md` §81
- Baris yang diklaim builder (141 karakter):
  > I died at 1% with 214 tabs open. I closed 213 of them myself. Tab 214 was your flight check-in. It leaves in 40 minutes, with or without you.

## VERDICT: LAYAK SUBMIT

Tidak ada cacat pemblokir. Semua gate teknis lolos dari hasil eksekusi tester sendiri. Kelemahan yang ada bersifat kualitatif (kekuatan joke relatif terhadap top rank), bukan cacat — dicatat jujur di §7.

---

## 1. Eksekusi main.py 2× (dijalankan tester sendiri)

Satu perintah exec: `python3 main.py` → salin output → `python3 main.py` → salin output → `cmp` + `sha256sum` + hitung karakter/byte + `stat` mode.

| Pemeriksaan | Hasil |
|---|---|
| Run 1 vs run 2 | **Byte-identik** (`cmp` lolos, tanpa perbedaan) |
| SHA-256 run 1 | `9a869af734bac45065f89f4047fd47bac036dc84be1ad7808b1cf2e6302d9a3b` |
| SHA-256 run 2 | `9a869af734bac45065f89f4047fd47bac036dc84be1ad7808b1cf2e6302d9a3b` |
| Cocok dengan klaim builder | **YA** (`sha256sum -c` → OK) |
| Karakter (UTF-8) | **141** — dalam gate 1–200 |
| Byte | **141** (ASCII semua) |
| Satu baris | **YA** (tidak ada `\n` di dalam teks) |
| Newline akhir | **TIDAK ADA** (`trailing_newline=False`) |
| Mode file output | **0644** (`stat` → `644 /output/entry.txt`) |
| Isi output | Persis sama dengan baris yang diklaim builder, karakter per karakter |

## 2. Baca main.py

- **Stdlib-only: YA.** Satu-satunya import adalah `os`. Tidak ada import lain.
- **Deterministik: YA.** `ENTRY` adalah konstanta string literal. Tidak ada network, clock, random, atau pembacaan environment (`os.environ` tidak dipakai; `os` hanya untuk `makedirs`/`chmod`).
- **Menulis ke `/output/entry.txt`: YA.** `os.makedirs("/output", exist_ok=True)`, lalu `open("/output/entry.txt", "w", encoding="utf-8", newline="")` dan `f.write(ENTRY)` — `newline=""` memastikan tidak ada newline yang ditambahkan. `os.chmod("/output/entry.txt", 0o644)` setelah tulis.
- Tidak ada efek samping lain. Tidak ada argumen CLI, tidak ada input file.

## 3. Kriteria juri k1–k5 BERURUTAN (§81) — penilaian tester atas baris final

| # | Kriteria (§81) | Penilaian tester |
|---|---|---|
| k1 | Baris adalah alasan yang diucapkan LAPTOP tentang mati di baterai satu persen | **KUAT.** "I died at 1%" — laptop, kematian, dan 1% semuanya eksplisit di tiga kata pertama. Tidak ada ambiguitas subjek. |
| k2 | Mendarat sebagai lelucon, dengan belokan komik NYATA di dalam satu baris | **KUAT, dengan catatan.** Ada DUA beat: (a) triage — 214 tab, 213 ditutup sendiri; (b) twist — tab yang tersisa adalah flight check-in user, dan penerbangannya pergi tanpa user. Twist beat (b) adalah fakta/peristiwa baru yang membingkai ulang, bukan pernyataan sikap. Catatan: beat (a) sendiri (menutup tab) adalah setup yang masuk akal; kekuatan komiknya bergantung pada beat (b) — dan beat (b) mendarat. |
| k3 | LAPTOP yang berbicara (memiliki barisnya, baterainya, user-nya, momen terakhirnya) | **KUAT.** Orang pertama penuh: "I died… I closed…". Laptop memiliki baterainya (1%), user-nya ("your flight check-in"), dan momen terakhirnya. Bukan deskripsi orang ketiga. |
| k4 | Muat dalam satu napas, setiap kata menjalankan tugasnya | **KUAT.** 141/200 karakter. Ketiga angka bekerja di mekanisme joke: 214 (skala), 213 (usaha laptop), 40 menit (taruhan/urgensi). Tidak ada kata yang jelas menganggur; tidak ada setup yang butuh kalimat kedua. Satu kata yang bisa diperdebatkan: "myself" — tapi justru itu yang menjual agensi laptop (ia bekerja, bukan pasif mati). |
| k5 | Sudut SEGAR soal mati di satu persen, bukan klise kabel-charger / save-your-work / update | **KUAT.** Tidak ada kabel, charger, save-your-work, atau update. Sudut "laptop sebagai perawat triase yang memilih apa yang selamat dari kematiannya sendiri" bukan salah satu klise yang disebut brief. |

**Ringkasan k1–k5:** kelima kriteria terpenuhi pada baris final. Tidak ada kriteria yang gagal. Kelemahan relatif ada di §7 (kekuatan k2 vs top rank, bukan kegagalan kriteria).

## 4. README

- **3 badge live: YA**, semuanya menunjuk repo yang BENAR:
  - Badge kompetisi: `make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg`
  - Badge rank: `.../u-pad1221-the-one-percent-excuse-81abf91a/financehubmanager/one-percent-excuse/rank.svg`
  - Badge reward: `.../u-pad1221-the-one-percent-excuse-81abf91a/financehubmanager/one-percent-excuse/reward.svg`
  - Nama repo `financehubmanager/one-percent-excuse` — benar, bukan nama lain.
- **Semua link ke halaman bounty: YA.** Ketiga badge menaut ke `https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a`. Footer referral `eadefpex` mengarah ke `https://make.fun/?ref=eadefpex&utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a`.
- **Placeholder `{owner}`/`{repo}` tersisa: TIDAK ADA.** README dibaca penuh; tidak ada placeholder.
- Baris final yang dikutip di README sama persis dengan output terverifikasi; klaim "141 karakter" terverifikasi benar (§1).

## 5. LICENSE dan .makefun/owner.json

- **LICENSE: MIT standar — YA.** Baris pertama: `MIT License`. Tidak ada baris `SPDX-License-Identifier` di awal (tidak ada sama sekali). Copyright: `Copyright (c) 2026 financehubmanager`. Isi sesuai teks MIT standar (permission grant, kondisi notice, klausul AS-IS).
- **`.makefun/owner.json`: YA.** Isi persis: `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}` — wallet cocok dengan yang diminta tugas.

## 6. BUILD_REPORT.md

| Unsur yang diminta | Ada? | Catatan |
|---|---|---|
| Workflow kit | YA (§1) | program/v1, gate, juri, dev heat, final heat, tie-break, submit — diringkas dari RULES.txt/competition.yaml. |
| Kriteria berurut k1–k5 | YA (§2) | Urutan dan isi cocok dengan §81 judge-briefs.md (dibandingkan langsung oleh tester). Termasuk catatan "Shock value for its own sake does not count." |
| Cara main top entries + perbedaan | YA (§3) | Thankful #1, Excuse #1, RMH top 10, Deadline Excuse, Sell Ice R2 #56, Alarm Clock v1 — masing-masing dengan pelajaran yang diterapkan, plus sub-bagian "Di mana entry kita berbeda dari top entries". |
| Tabel round-robin | YA (§5) | 8 kandidat, skor k1–k5 per kandidat, total, W–L, catatan duel kunci, pemenang C3 (7–0). |

**Klaim yang TIDAK bisa diverifikasi tester (dicatat, bukan cacat):**

- **Anchor/rung sealed:** BUILD_REPORT §1 menyebut "entry yang mereproduksi anchor/rung = bukan karya sendiri". Teks anchor/rung house bersifat sealed — tester tidak bisa memeriksa apakah baris final secara kebetulan mereproduksi salah satunya. Risiko ini inheren untuk semua entry bounty ini, bukan kekeliruan builder. Baris ini orisinal menurut semua referensi yang bisa dibaca tester (tidak sama dengan referensi top yang dikutip).
- **Hash kit** (tarball `5ad68738…`, bundle `0ec847e4…`, "semua 8 file kit OK"): diklaim sebagai "terverifikasi koordinator" — tester tidak mengulang verifikasi hash kit karena di luar ruang lingkup tugas ini (kit hanya-baca, tidak diubah builder; BUILD_REPORT menyatakan file kit TIDAK diubah dan tidak ada bukti sebaliknya).
- **Skor round-robin (0–3 per kriteria) dan catatan duel:** penilaian subjektif builder atas kandidatnya sendiri. Tester TIDAK mengulang round-robin penuh, tetapi memeriksa pemenang C3 terhadap k1–k5 secara independen (§3 di atas) dan hasilnya konsisten dengan skor builder (C3 kuat di k1–k4, k5 = 2 adalah skor yang masuk akal — sudut triase segar tapi bukan yang paling liar di antara kandidat).
- **Hitungan karakter kandidat lain (C1, C2, C4–C8):** hanya C3 yang diverifikasi tester secara independen (141, §1). Angka kandidat lain diambil dari tabel builder apa adanya; tidak memengaruhi verdict karena hanya C3 yang di-submit.
- **Klaim "TIDAK ada perintah git / TIDAK ada repo GitHub dibuat / TIDAK ada submit / TIDAK ada kartu persetujuan":** tidak ada bukti sebaliknya di direktori kerja (tidak ada `.git` terlihat di listing direktori repo; direktori berisi main.py, README.md, LICENSE, BUILD_REPORT.md + `.makefun/` tersembunyi). Tester tidak menjalankan perintah git apa pun, sesuai aturan.

## 7. Kelemahan non-pemblokir (jujur)

1. **k2 — twist kedua bergantung pada empati terhadap taruhan user, bukan pada punchline yang berdiri sendiri.** "It leaves in 40 minutes, with or without you" adalah fakta baru yang bagus, tapi komedinya datang dari konsekuensi (user ketinggalan pesawat), bukan dari kalimat yang lucu pada dirinya sendiri. Dibandingkan referensi top seperti Sell Ice ("…and whispered, 'Now the big ones have to ask me.'") yang punchline-nya adalah dialog yang bisa dikutip, baris ini lebih mengandalkan situasi daripada kalimat. Ini kelemahan relatif, bukan kegagalan k2.
2. **k4 — "with or without you" sedikit bertele-tele.** Frasa ini memperkuat taruhan (penerbangan tidak menunggu), tapi "It leaves in 40 minutes" saja sudah menyampaikan fakta yang sama; tiga kata terakhir adalah penekanan, bukan informasi baru. Dampaknya kecil dan mungkin justru membantu ritme/penekanan — dicatat sebagai observasi, bukan cacat.
3. **k5 — sudut triase segar, tapi belum teruji melawan pola pemenang yang terbukti.** Round-robin internal memilih C3 atas C1 (impersonasi bos) dan C8 (simulasi — pola yang terbukti menang di Excuse #1) berdasarkan penilaian builder, bukan verdict juri. Sim-judge vs referensi top rank masih antre (dicatat builder sendiri di §8 BUILD_REPORT) — jadi klaim "lebih kuat dari pola simulasi" belum teruji oleh juri mana pun, simulasi maupun asli. Ini risiko skor, bukan cacat submit.
4. **Panjang 141 karakter vs pola pemenang pendek.** Top-10 edisi "Last Words at One Percent" yang terpublikasi menang di kisaran 68–125 byte (median ~90). Baris ini 141 byte — masih dalam gate 200, tapi lebih panjang dari pola pemenang bounty sejenis. Bounty ini memang memberi batas lebih longgar (200) dan k4 menuntut tiap kata bekerja (terpenuhi, §3), jadi ini observasi pola, bukan pelanggaran.

## 8. Batasan pengujian

- Tidak ada perintah git yang dijalankan (sesuai aturan tugas). Tidak ada file repo yang diubah kecuali TEST_REPORT.md ini. Tidak ada submit. Tidak ada kartu persetujuan runtime yang muncul selama pengujian.
- Sim-judge vs referensi top rank BUKAN bagian dari tugas tester ini (menunggu giliran terpisah sesuai BUILD_REPORT §8); verdict di sini adalah kelayakan submit teknis + kriteria, bukan prediksi skor juri.
