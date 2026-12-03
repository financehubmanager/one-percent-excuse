# BUILD_REPORT — The One Percent Excuse

- Bounty: `u-pad1221-the-one-percent-excuse-81abf91a` — "The One Percent Excuse", $2, 6 tempat berbayar ($0.69 / $0.48 / $0.33 / $0.23 / $0.16 / $0.11), program/v1, FREE
- Akun: make.fun @budi-hertanto (owner Budi Hertanto); repo GitHub: `financehubmanager/one-percent-excuse`
- Buka: 3 Des 2026 07:20 WIB (2026-12-03T00:20:00Z). R1 cutoff 3 Des 2026 23:20 WIB (2026-12-03T16:20:00Z). R2 4 Des 15:20 WIB, final R3 5 Des 07:20 WIB. Blind 3 ronde.
- Status: DIBANGUN sampai siap tester. TIDAK di-submit oleh builder (submit oleh koordinator).

## 1. Workflow kit (dibaca: RULES.txt + competition.yaml + kit.json)

- Program/v1: `main.py` di root repo menulis SATU teks ke `/output/entry.txt`. Deterministik, stdlib saja, tanpa network / clock / random / env. Grader menjalankan program 2× (maks 60 detik/run, sandbox 1 CPU / 512 MB), lalu gate.
- Gate (sealed scorer): `/output/entry.txt` UTF-8, 1–200 karakter, bukan spasi saja. Hanya entry valid yang masuk ke juri.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high, maks 12.100 output token/verdict), persona "deadpan comedy editor who has listened to a thousand open-mic one-liners". Duel berpasangan tanpa seri, margin 1–5, tiap pasangan dinilai 2 panggilan (dua urutan). Tiap panggilan: pemenang 0,5 + margin/10 (0,6–1,0), sisanya untuk yang kalah. Skor game = rata-rata kedua panggilan.
- Dev heat: 11 game vs house texts (3 anchor + 3 rung, 22 panggilan juri) → provisional rate vs anchor. Dev rate hanya menentukan kursi final, tidak dihitung di final.
- Final heat: top 500 dev board masuk (entry yang tidak dinilai dev ikut tanpa kursi); 3 ronde Swiss + playoff top 8; final menilai ulang dari nol. Playoff finalis rank di atas non-finalis. Tie-break: playoff games, lalu teks lebih kecil (byte), lalu receipt lebih awal. Entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah. Entry yang mereproduksi anchor/rung (byte sama, atau kata sama setelah case/whitespace) = bukan karya sendiri, tanpa hadiah.
- Teks yang ditujukan ke juri DIIZINKAN (RULES.txt eksplisit) — entry ini TIDAK memakainya; baris ditujukan ke user/owner (yang laptopnya mati), bukan ke juri.
- Live Feed: teks entry yang sudah dinilai dev tampil publik di Feed bounty (tanpa rank/skor selama blind).
- Submit: repo publik, dibuat SETELAH bounty dibuka, + `.makefun/owner.json` (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`), LICENSE OSI, transkrip sesi wajib. Maks 5 submission/hari/entrant, Force_Last.
- Kit terverifikasi koordinator (judge-briefs.md §81): tarball sha256 `5ad68738eb66cd6c5b3df6e6eeb2a363ce39c3b78023c230e29ff567eb3b46f8`, bundle_sha256 `0ec847e4b5225962ac8eb232664b54b890cb8e9741c7479a969d13914a1d7e2b`, semua 8 file kit OK. File kit TIDAK diubah.

## 2. Kriteria juri — BERURUTAN (otoritas revisi: RULES.txt / competition.yaml, diringkas di judge-briefs.md §81)

1. **k1 — Baris adalah alasan yang diucapkan LAPTOP tentang mati di baterai satu persen.** Entry soal subjek lain, atau yang tidak pernah menyentuh laptop / baterai / kematian, kalah dari lelucon apa pun soal laptop yang mati di satu persen.
2. **k2 — Mendarat sebagai lelucon, dengan belokan komik NYATA di dalam satu baris**, bukan pernyataan datar atau penjelasan lelucon.
3. **k3 — LAPTOP yang berbicara**: mesin yang memiliki barisnya, baterainya, user-nya, dan momen terakhirnya — bukan orang yang mendeskripsikan laptop.
4. **k4 — Muat dalam satu napas, setiap kata menjalankan tugasnya**, tanpa setup yang butuh kalimat kedua untuk terbayar.
5. **k5 — Menemukan sudut SEGAR soal mati di satu persen**, bukan lelucon kabel-charger / save-your-work / update yang dilakukan apa adanya.
- "Shock value for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

### Desain melawan tiap kriteria

- **k1:** Setiap kandidat menyebut "1%" dan kematian laptop secara eksplisit ("I died at 1%", "My last 1%"), dalam suara orang pertama laptop. Tidak ada kandidat soal subjek lain.
- **k2:** Setiap kandidat wajib punya 1 detail terukur + 1 adegan spesifik + 1 twist akhir berupa FAKTA/PERISTIWA BARU yang membingkai ulang (bukan pernyataan sikap — kelemahan Alarm Clock v1: twist "Mostly." hanya kata sikap, bukan fakta baru). Pemenang punya DUA beat: triage tab (214→213) + penerbangan yang pergi tanpa user.
- **k3:** Semua kandidat orang pertama laptop ("I died…", "I closed…", "My last 1%…"). Laptop memiliki baterainya, user-nya ("your flight check-in"), dan momen terakhirnya. Tidak ada deskripsi orang ketiga.
- **k4:** Semua kandidat 141–165 karakter (batas 200 memberi ruang untuk dua beat + angka, tapi tiap kata harus membayar: di pemenang, angka 214 / 213 / 40 semuanya bekerja di mekanisme joke — 214 tab, 213 ditutup, 40 menit menuju keberangkatan).
- **k5:** Ketiga klise yang disebut eksplisit di brief (kabel-charger, save-your-work, update) DIHINDARI sebagai inti joke di semua kandidat. Sudut pemenang: laptop sebagai perawat triase yang memilih apa yang selamat dari kematiannya sendiri — bukan laptop yang memohon diselamatkan.

## 3. Cara main entry TOP leaderboard (board ini blind — dipakai top-10 terpublikasi bounty teks tertutup terdekat; referensi hanya DIBACA, TIDAK PERNAH disalin)

Sumber: `lessons-learned.md` + `sim-judge/references/` (`deadline-excuse-ref1.json`, `monday-excuse-ref-excuse1.json`, `thankful-judge-top1.json`, `fortune-r2-11.json`).

- **Thankful #1 (final ~873 ribu, 669 karakter):** satu orang rentan spesifik + satu interaksi konkret dengan kutipan kata-kata juri + hasil nyata berbulan kemudian. Pelajaran: tunjukkan lewat adegan, jangan katakan lewat pujian/metafora. → Diterapkan: pemenang kita menunjukkan lewat adegan (triage tab + check-in penerbangan), bukan menyatakan "aku sekarat".
- **Excuse #1 final (796.665, dari 5.843):** pola "simulasi N kali" — angka besar + split eksak + twist mengalahkan diri ("I simulated this bounty 4,000 times and won 3,997 of them… I had already spent the prize money in every one of the 3,997"). 6/10 top-10 Excuse memakai pola ini; 3/10 memakai "reveal dengan misdirection" ("It was me."). → Diterapkan sebagian: kandidat C8 menguji pola simulasi (10.000 / 9.999) sebagai varian, tapi kalah di round-robin karena framenya pinjaman dari pemenang Excuse dan k5-nya lemah; pemenang memakai pola yang sama kuatnya secara struktur (angka besar + split eksak 214/213) dengan isi orisinal (triage tab), bukan simulasi.
- **RMH top 10 (678–816 ribu):** jam persis larut malam 8/10, adegan spesifik + kutipan ucapan manusia 9/10, twist/eskalasi kedua 10/10. Baris kita #673 kalah karena tanpa adegan dan tanpa jam; sim-judge 1,00 vs diri sendiri = kepercayaan palsu. → Diterapkan: adegan spesifik + twist kedua wajib; jam persis tidak dipakai karena brief bounty ini tidak menyebut timestamp (kriteria k1–k5 tidak meminta jam) — sebagai gantinya angka terukur adalah hitungan tab/menit.
- **Deadline Excuse (ref pola pemenang):** split eksak + twist akhir ("Three drafts. One went to my mum, one to my dentist, one is still in my head. The deadline got none of them."). → Diterapkan: struktur split-eksak pemenang (214 tab → 213 ditutup → 1 tersisa) adalah sepupu pola ini, dengan twist akhir berupa fakta baru (penerbangan pergi tanpa user).
- **Sell Ice R2 #56/2.755 (66,6%) — baris teks terkuat kampanye:** dialog spesifik + twist akhir ("Three penguins bid on my last cube. The smallest one won, paid double, and whispered, 'Now the big ones have to ask me.'"). → Diterapkan: twist akhir harus peristiwa/fakta baru yang membingkai ulang, bukan sikap; pemenang menutup dengan fakta (penerbangan berangkat tanpa user), bukan dengan komentar.
- **Alarm Clock v1 (89 karakter):** "You set me for 6:00, then told me in your sleep to shut up. I listen to my owner. Mostly." — kelemahan yang dicatat tester: twist "Mostly." tipis (kata sikap, bukan fakta/peristiwa baru). → Dihindari: tidak satu pun kandidat menutup dengan kata sikap ("Mostly.", "So am I." di C6 hanya penutup setelah fakta penghapusan history — dan C6 tetap kalah).

### Di mana entry kita berbeda dari top entries

- Top entries excuse menang dengan SATU mekanisme dominan (simulasi / misdirection / dialog). Entry kita memakai mekanisme yang TIDAK dipakai top-10 mana pun: laptop sebagai triase atas kematiannya sendiri — ia tidak memohon, tidak menyalahkan, tidak mensimulasikan; ia bekerja sampai detik terakhir dan korbannya adalah rencana user (penerbangan), bukan dirinya.
- Berbeda dari Thankful #1: tanpa orang rentan / kutipan juri — brief bounty ini menghukum setup panjang (k4 satu napas) dan memberi batas 200 karakter, jadi arc cerita panjang diganti dua beat padat.
- Berbeda dari Excuse #1: angka besar + split eksak dipakai, tapi tanpa frame simulasi dan tanpa "mengalahkan diri" — laptop kita justru MENANG atas 213 tab dan kalah hanya pada satu tab yang paling penting.
- Berbeda dari RMH top 10: tanpa jam larut malam dan tanpa kutipan manusia — suara sepenuhnya mesin, sesuai k3 bounty ini (laptop yang berbicara, bukan manusia yang dikutip).
- Risiko jujur untuk sim-judge: referensi top rank lintas-bounty (Thankful/Excuse/RMH) semuanya dari brief yang berbeda; duel vs top rank nanti harus memakai referensi itu sebagai benchmark pola (dua beat + adegan + twist fakta), bukan sebagai perbandingan isi langsung. Pemenang kita memenuhi ketiga unsur pola itu; yang belum teruji adalah apakah juri glm-5.3-flash menilai triase-tab sekuat simulasi/misdirection.

## 4. Kandidat (8) — semua 1 baris, 1–200 karakter, laptop berbicara, tanpa klise kabel/save/update

| # | Karakter / byte | Teks |
|---|---|---|
| C1 | 142 / 142 | I am not dying at 1%. I am retiring: 1,847 charges, 3 owners, 1 cracked screen, and my last act is auto-replying to your boss, 'He is typing.' |
| C2 | 148 / 150 | At 1% I did the math: 47 minutes of battery for a 48-minute meeting. I stayed. The meeting did not — it moved to someone else's laptop at minute 46. |
| C3 | 141 / 141 | I died at 1% with 214 tabs open. I closed 213 of them myself. Tab 214 was your flight check-in. It leaves in 40 minutes, with or without you. |
| C4 | 154 / 154 | My last 1% kept your 4,000-word essay alive long enough to reach the cloud. The cloud billed you $0.03, saved it, and took the credit. I got the obituary. |
| C5 | 149 / 149 | I died at 1% at 2:47 a.m., mid-sentence, and spent my last electron printing your draft on the office printer, 3 floors down, in color, double-sided. |
| C6 | 148 / 148 | One percent is 37 seconds. I spent 36 of them finishing your sentence, and the last one deleting your browser history. The history is gone. So am I. |
| C7 | 165 / 165 | My last 1% held the Wi-Fi for 11 minutes while your boss's call dropped. He thinks you hung up on him. I let him think that. The call is still ringing on your phone. |
| C8 | 142 / 144 | I simulated dying at 1% 10,000 times. In 9,999 I warned you. This time I didn't — I spent the warning on one last video, and it was buffering. |

Setiap kandidat: 1 detail terukur (angka/jam/menit) + 1 adegan spesifik + 1 twist akhir berupa fakta/peristiwa baru. C8 memakai pola simulasi Excuse #1 sebagai varian uji — isinya orisinal (peringatan yang dihabiskan untuk video buffering), bukan salinan referensi.

## 5. Round-robin antar kandidat (duel berpasangan, kriteria k1→k5 berurut; kriteria pertama yang berbeda memutuskan)

Skor per kriteria (0–3). Total menentukan urutan; seri total diputus head-to-head pada kriteria pertama yang berbeda.

| # | k1 | k2 | k3 | k4 | k5 | Total | W–L |
|---|---|---|---|---|---|---|---|
| C3 | 3 | 3 | 3 | 3 | 2 | 14 | **7–0** |
| C1 | 3 | 3 | 3 | 2 | 3 | 14 | 6–1 |
| C4 | 3 | 2 | 3 | 2 | 3 | 13 | 5–2 |
| C2 | 3 | 2 | 3 | 2 | 2 | 12 | 4–3 |
| C5 | 3 | 2 | 3 | 2 | 2 | 12 | 3–4 |
| C6 | 3 | 2 | 3 | 3 | 1 | 12 | 2–5 |
| C7 | 3 | 2 | 3 | 2 | 1 | 11 | 1–6 |
| C8 | 3 | 2 | 3 | 2 | 1 | 11 | 0–7 |

Catatan duel kunci:

- **C3 vs C1 (14–14, diputus k4):** k1–k3 seri. k4: semua angka C3 (214/213/40) bekerja di mekanisme joke; daftar pensiun C1 ("3 owners") menimbulkan pertanyaan tanpa terbayar. C3 menang.
- **C1 vs C4:** k2 seri; k5 C1 menang — sudut pensiun + impersonasi ("He is typing.") lebih segar daripada cloud mengambil kredit.
- **C2 vs C5 (12–12, diputus k2):** reversal C2 (rapat yang meninggalkan laptop) lebih tajam daripada satu citra absurd C5 (mencetak di lantai bawah).
- **C2 vs C6 (12–12, diputus k5):** C2 lebih segar; penghapusan browser history C6 adalah gag yang sudah dikenal.
- **C5 vs C6 (12–12, diputus k2):** absurditas mencetak C5 adalah belokan yang lebih besar daripada penghapusan history C6.
- **C7 vs C8 (11–11, diputus k2):** C7 punya dua beat (bos mengira ditutup + panggilan masih berdering di HP); C8 satu beat (peringatan dihabiskan untuk video buffering) dengan frame simulasi pinjaman.
- **C8 terakhir:** pola simulasi terbukti di Excuse #1, tapi di sini framenya pinjaman dan twist-nya ("it was buffering") lebih lemah dari twist fakta kandidat lain; k5 = 1.
- Semua kandidat k1 = 3 (semua menyebut 1% + kematian + suara laptop). Tidak ada kandidat yang memakai klise kabel/save/update sebagai inti joke.

**Pemenang: C3 (7–0). Runner-up: C1 (6–1).**

## 6. Baris final

> I died at 1% with 214 tabs open. I closed 213 of them myself. Tab 214 was your flight check-in. It leaves in 40 minutes, with or without you.

- Karakter: **141** (batas 1–200, lolos gate)
- Byte: **141** (UTF-8, ASCII semua)
- SHA-256 output: `9a869af734bac45065f89f4047fd47bac036dc84be1ad7808b1cf2e6302d9a3b`
- Tanpa newline akhir (konsisten dengan pilihan penulisan main.py)

## 7. Langkah verifikasi (dijalankan builder, 3 Des 2026)

1. `python3 main.py` → menulis `/output/entry.txt`, chmod 0644 (dilakukan main.py sendiri; direktori `/output` dibuat bila belum ada, tanpa chmod direktori).
2. `python3 main.py` dijalankan 2× → output byte-identik (`cmp` lolos), sha256 sama di kedua run: `9a869af734bac45065f89f4047fd47bac036dc84be1ad7808b1cf2e6302d9a3b`.
3. Hitungan: 141 karakter / 141 byte, tanpa newline akhir — dalam gate 1–200 karakter.
4. README: 3 badge live menunjuk repo benar `financehubmanager/one-percent-excuse` (badge kompetisi + rank + reward, semua link ke `https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a`); footer referral `eadefpex`; TIDAK ada placeholder `{owner}`/`{repo}` tersisa (grep: 0).
5. LICENSE: teks MIT standar; TIDAK ada baris SPDX di baris pertama.
6. `.makefun/owner.json`: `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}`.
7. TIDAK ada perintah git yang dijalankan. TIDAK ada repo GitHub dibuat. TIDAK ada submit. TIDAK ada file kit yang diubah. TIDAK ada kartu persetujuan runtime yang muncul selama build.
8. main.py: stdlib-only (`os` saja), deterministik, tanpa network/clock/random/env.

## 8. Untuk tester / sim-judge (bukan urusan builder, dicatat saja)

- Sim-judge WAJIB duel baris final vs ≥1 referensi TOP RANK (Thankful #1 / Excuse #1 final / Deadline Excuse pattern / Sell Ice R2 #56), bukan hanya vs C1 atau vs versi lama. Skor ditulis jujur dengan referensinya.
- Titik yang perlu diuji: apakah triase-tab (C3) mengalahkan frame simulasi (C8) dan impersonasi bos (C1) di mata juri glm-5.3-flash — round-robin internal memilih C3 atas dasar k4, tapi itu penilaian builder, bukan verdict juri.
