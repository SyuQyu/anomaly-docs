# Laporan Akhir: CLASS AWAKENING — ENVY: THE ECHO

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v448**, belum dipublish (publish hanya oleh
owner). Detail teknis ada di [ENVY_AWAKENING_HANDOFF.md](ENVY_AWAKENING_HANDOFF.md). Brief, audit Fase 0 dan catatan
tiap fase ada di [ENVY_AWAKENING_BRIEF.md](ENVY_AWAKENING_BRIEF.md). Sistemnya sama dengan Lust, Wrath, Pride, Greed
dan Gluttony: [GLUTTONY_AWAKENING_FINAL_REPORT_ID.md](GLUTTONY_AWAKENING_FINAL_REPORT_ID.md) dan laporan sebelumnya.

## 1. Cara sinematik dimulai

- **Syarat:** hasil gacha dari server harus `Kind == "Role"`, `Id == "Envy"` dan `New == true`.
- **Urutan:** sama seperti Sin lain. Token mendarat, reveal selesai, UI bergeser keluar, layar hitam, lalu
  `ClassAwakening.Play` mengambil alih kamera.
- **Sifat:** lokal dan visual saja. Server sudah memberi dan menyimpan Envy sebelum hasil dikirim. Sinematik tidak
  memberi apa pun dan tidak meng-equip.

## 2. Alur adegan (sekitar 15,5 detik)

Waktu dihitung dari saat folder adegan muncul.

| Waktu | Kejadian |
| --- | --- |
| 0,6 | Pad masuk, layar hitam, potong ke kamera `Open`. Salinan Envy berdiri dengan tangan terlipat, kakinya mengetuk-ngetuk |
| ±1,0 | `Stop`: ketukan kaki berhenti (satu langkah di salju dan bunyi kain), lipatan tangannya mengencang |
| ±2,0 | `Look`: topeng retaknya menoleh pelan ke pemain. Kamera mundur pelan ke `Approach` (2,2 detik) |
| 2,9 | Ia keluar dari samping Sloth dan berjalan ke pemain dengan tangan tetap terlipat, mata terus ke pemain (1,5 detik) |
| 4,4 | Ia berhenti 3,5 stud di depan pemain (sesuai ukuran pemain). Kamera pelan ke `Echo` (1,6 detik). **Gema** dimulai |
| ±5,1 / ±5,6 | Pemain condong ke belakang dan mengangkat dagu / Envy menirunya setengah ketukan kemudian (0,5 detik) |
| ±6,3 / ±6,6 | Pemain mengangkat tangan kiri, telapak ke depan / Envy mengangkat tangan kanannya 0,25 detik kemudian. Dua tangan saling berhadapan seperti cermin |
| ±7,4 | Tangan turun dan kepala dimiringkan, **keduanya bersamaan**. Ia sudah "belajar". Detak jantung mulai |
| 8,0 | Satu dari tiga kalimat muncul sebagai caption: "Nice trick. Mine now." / "Do that again." / "I've seen enough." |
| ±8,8 | `EnvyFade`, kamera pelan ke `Transfer` (1,5 detik) |
| 9,8 | **Merasuki pemain:** lengan dan kaki memudar dengan kepulan hijau tua (`Dissolve`), aliran hijau pertama menuju dada pemain |
| 10,2 | **Topeng dilepas dan melayang di udara** di tempat wajahnya. Kepala dan rambut memudar di sekitarnya |
| ±10,6 | Topeng hancur menjadi debu pucat (`MaskDust`, bunyi `Mask`), lalu mengalir ke dada pemain |
| 11,1 | Aliran topeng sampai tepat saat denyut di dada. Detak jantung berhenti |
| ±11,3 | Kamera pelan ke `Final` (1,6 detik). Pemain mengangkat tangan yang tadi diangkat, menggerakkan jarinya, melihatnya |
| ±12,1 | Pemain melipat tangan, berat di satu kaki, kepala sedikit miring: **pose Envy** |
| 12,5 | Judul: RARE CLASS ACQUIRED · **ENVY** (hijau 2E8A4C) · THE COPYCAT · NICE TRICK. MINE NOW. |
| 16,1 | Fade hitam, cleanup, kembali ke summary `ENVY / NEW / RARE · CLASS · NEW` |

Tidak ada suara vokal (aturan owner; paduan suara juga dihitung vokal). Tidak ada prop baru: topeng yang melayang
adalah aksesori topengnya sendiri di salinan lokal. Envy asli tidak disentuh.

## 3. Panggung dan kamera

- Folder baru `Workspace.RoleBoard.Awakening.Envy`:
  - marker EnvyStart, SideMark, EchoMark (`ReferenceScale` 1,159), PlayerMark;
  - `Cameras`: Open, Approach, Echo, Transfer, Final;
  - semua marker tak terlihat, tanpa collision.
- Panggung Sin lain tidak diubah.
- **Sloth tidur di lantai 2,8 stud di selatan Envy.** Showcase asli sudah tumpang tindih 0,26 dengan Sloth (tes kotak).
  Kalau tangannya menggantung, atau badannya langsung menghadap pemain di tempat, lengan kirinya masuk 0,49 ke lengan
  Sloth. Jadi:
  - badannya tetap di sudut showcase selama menoleh;
  - tangannya tetap terlipat setinggi dada;
  - ia baru menghadap pemain saat berjalan, sejak langkah pertama.

  Tumpang tindih terburuk di seluruh adegan 0,25, saat menoleh di tempat (sama seperti showcase).
- **Kamera tenang sejak awal:**
  - 4 gerakan, total 102°, paling cepat 43°/detik;
  - semua gerakan 1,4 detik atau lebih;
  - tanpa zoom masuk-keluar dan tanpa ayunan balik;
  - semua shot dari timur laut (jalan bersalju yang terbuka), dicek dengan avatar owner di `PlayerMark`, di layar 16:9
    dan layar HP (844 × 390).
  - Kamera mundur dimulai saat ia menoleh, supaya tidak terpotong oleh jalan yang pendek.

## 4. Klip animasi

12 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips`, dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`: `EnvyClipSpec`, `EnvyReactionSpec`, `BuildEnvyClips`).

- **Envy:** `EnvyAwakeningTurn` (1,9 detik), `EnvyStalkWalk` (loop 1,0 detik, tangan terlipat), `EnvyEcho` (4,2 detik),
  `EnvyFade` (2,4 detik).
- **Pemain (R15 dan R6):** `PlayerEnvyWait`, `PlayerEchoLead`, `PlayerEnvyReaction`, `PlayerEnvyIdle`.

`PlayerEchoLead` dan `EnvyEcho` mulai di frame yang sama. Jeda gemanya ada di dalam keyframe, bukan di kode.

Keputusan dari hasil pengukuran:

- **Gerakan diganti di Fase 2** supaya terbaca dari kamera samping `Echo` dengan lengan R6: versi pertama (geser berat
  badan ke samping, tangan dibalik untuk dilihat, kepala miring biasa) bergerak ke arah kedalaman dan hampir tidak
  terlihat. Sekarang semua gerakan maju-mundur atau naik-turun.
- **Semua gerakan di sisi yang dekat kamera (utara):** tangan kiri pemain berhadapan dengan tangan kanan Envy.
- **`EchoMark` dipindah dari 3,0 ke 3,5 stud:** di 3,0 tangan dummy R6 akan bersentuhan.

Hasil pengukuran (pose dibekukan tiap 0,1 detik):

| Gerakan | Pemain | Envy | Jeda |
| --- | --- | --- | --- |
| Condong ke belakang, dagu naik | 0,8–1,0 detik (dagu 19°, condong 7°) | 1,3–1,5 detik (dagu 18°, condong 6°) | 0,5 detik |
| Tangan diangkat | 2,0–2,3 detik, tangan kiri | 2,3–2,5 detik, tangan kanan | 0,25–0,3 detik |
| Tangan turun, kepala miring | 3,1–3,3 detik, miring 14° | 3,1–3,3 detik, miring 14° | tidak ada |

| Pemain | Jarak terdekat badan Envy ke pemain (gema / akhir) | Jarak kepala (min) |
| --- | --- | --- |
| Avatar R15 owner | 0,57 / 0,69 | 3,28 |
| R15 default | 0,33 / 0,48 | 2,95 |
| R6 dummy | 0,24 / 0,24 | 2,68 |

Tidak ada yang bersentuhan. Kaki pemain −0,01 sampai 0,04 dari lantai di semua klip.

## 5. Efek, topeng dan suara

- **Efek** (`Envy.Effects`, semuanya salinan template kita sendiri yang diwarnai ulang):
  - `EnvyPuff`: kepulan hijau saat ia lenyap;
  - `EnvyTrail`: aliran esensi hijau ke dada;
  - `MaskDust`: debu pucat saat topeng hancur;
  - `ChestPulse`: denyut hijau di dada.
- **Topeng:** saat lenyap, topeng di salinan lokal dilepas las-nya dan dibuat diam di udara (`maskHang`). Lalu hancur,
  memudar 0,5 detik, dan alirannya sampai ke dada tepat di denyut (`maskAway`). Di loop preview topeng dipasang
  kembali (`maskHome`).
- **Suara** (`Envy.Audio`):
  - 1 SFX baru dari ProSoundEffects, lolos gate keamanan aset sebagai **STATIC ASSET** (lihat
    ASSET_SECURITY_REPORT.md): `Mask` 9118760378 "Rust Crumbles 2" (speed 1,1, volume 0,35, dipotong setelah 0,9
    detik);
  - salinan dari Sin lain: `Pad` (9125674114, speed 1,08), `Rustle`, `Step` (pitch lebih tinggi), `Wisp`, `Beat`,
    `Pulse`, `Title`, `Dissolve` (9113842150).

## 6. Perubahan pada sistem bersama

- `ClassAwakeningConfig`: entri baru `CLASSES.Envy` (semua timing, suara, kamera, urutan lenyap, topeng).
- `LobbyClient.ClassAwakening`:
  - `Sequences.TheEcho` dan preview Envy (`PreviewSets.TheEcho`);
  - helper topeng (`maskHang`, `maskAway`, `maskHome`) dan cue (`turnCues`, `echoCues`, `envyReactionCues`,
    `echoEvents`);
  - `setVisible` / `fadeAway` bisa melewatkan satu aksesori (topeng);
  - `streak` memakai `Entry.Trail` (Gluttony tetap `PackTrail`);
  - `reset` sekarang juga memasang kembali topeng.
- `AwakeningPreviewConfig`: baris panel Envy, dan baris "tanpa adegan" pindah ke Sloth.
- **Perbaikan bug di kode gacha dan supply counter** (lihat §8).

## 7. Batch dengan beberapa class baru

- Envy memakai sistem batch yang sama. Yang paling langka diputar dulu: Wrath, Pride dan Greed (Legendary), lalu Lust
  dan Gluttony (Epic), baru Envy (Rare).
- Summary tetap mengikuti urutan server.

## 8. Bug yang ditemukan dan diperbaiki

- **Kamera menempel ke karakter yang sudah mati setelah respawn** (bug lama, ditemukan di Fase 5). Kalau pemain
  respawn saat layar gacha (atau supply counter) terbuka, kamera tetap mengikuti Humanoid karakter lama. Akibatnya
  kamera diam dan **tidak ada prompt yang muncul lagi**, termasuk prompt penjaga gacha.
  - Penyebab: `GachaCounter.Finish` mengembalikan `CameraSubject` yang disimpan saat masuk kalau masih "punya parent".
    Saat respawn itu Humanoid lama, dan modelnya masih punya parent sesaat. `SupplyCounter` punya baris yang sama.
  - Perbaikan: keduanya hanya mengembalikan subject lama kalau masih ada di `Workspace`, kalau tidak memakai Humanoid
    karakter baru. Backup `ScriptBackups.2026-12-14_BeforeRespawnCameraFix`.
  - Dicek setelah diperbaiki: dua kali respawn di tengah adegan, lalu E di penjaga gacha membuka gacha; dan respawn
    saat kamera supply counter aktif.
  - Ini juga penyebab masalah "prompt penjaga tidak merespons" di Fase 5 Gluttony, yang dulu tidak bisa diulang
    karena tergantung timing.
- **Lengan Envy masuk ke Sloth** saat menoleh di tempat. Sekarang tangannya terlipat lebih tinggi dan badannya baru
  menghadap pemain saat berjalan.
- **Tangan dummy R6 bersentuhan** dengan `EchoMark` di 3,0 stud. Dipindah ke 3,5.
- **Gerakan gema tidak terbaca dari samping.** Diganti dengan gerakan maju-mundur dan naik-turun.
- **Kamera mundur terpotong** oleh gerakan ke `Echo` karena jalannya hanya 1,5 detik. Sekarang dimulai saat ia menoleh.
- **Adegan pertama 16,1 detik.** Kecepatan jalan (2,2 → 2,5) dan jeda melipat tangan (3,65 → 3,3) dipersingkat.

## 9. Panel preview (khusus Studio)

Baris baru di panel "AWAKENING PREVIEW":

- PULL x1 NEW ENVY;
- PULL x10 NEW ENVY di #5;
- PULL x1 DUPLICATE ENVY;
- x10 NEW ENVY #2 + GLUTTONY #7 (Gluttony dulu);
- x10 NEW ENVY #3 + WRATH #8 (Wrath dulu);
- NEW SLOTH (tanpa adegan), menggantikan baris NEW ENVY lama;
- ENVY CLIPS dan ENVY PLAYER CLIPS (R15/R6).

Pull Envy memakai Sloth duplikat sebagai pengisi, jadi Envy duplikat tidak muncul bersama Envy baru.

## 10. Aset animasi dan statusnya

**Status: BELUM DIPUBLISH.**

- Di Studio klip diputar lewat `KeyframeSequenceProvider`.
- Di game live, selama ID masih 0, sinematik Envy **dilewati** (`CanPlay("Envy")`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Envy.Clips` → Save to Roblox
  (grup Jothem Studio), lalu kirim 12 ID untuk `ClassAwakeningConfig.CLASSES.Envy.Animations`.
- Klip Lust, Wrath, Pride, Greed dan Gluttony juga masih menunggu dipublish.

## 11. Tes yang selesai

- **Pull asli lewat server** (koin dari panel admin, x10):
  - batch 1: Gluttony baru #7, adegannya diputar;
  - batch 2: Sloth baru, tanpa adegan;
  - batch 3: **Lust baru #5, Envy baru #6, Pride baru #7**. Pride, lalu Lust, lalu Envy diputar berurutan.
  - Server: `ClassOwned_Envy` true, `Class` tetap kosong (tidak di-equip). Server tidak punya objek adegan.
- **Hasil palsu dari panel:**
  - x1 Envy baru dan x10 Envy di #5: adegan Envy, summary benar.
  - Envy duplikat: tanpa adegan, kartu "+300 XP".
  - Envy + Gluttony: Gluttony lalu Envy. Envy + Wrath: Wrath lalu Envy.
  - Sloth baru: tanpa adegan.
- **Semua 16 baris klip** di panel: avatar R15 dan dummy R6. Semua selesai dan bersih.
- **Loop preview:** topeng terpasang kembali tiap loop, semua part terlihat lagi, tidak ada sisa.
- **Regresi:** Lust 13,7 detik, Wrath 12,6 detik, Pride 17,3 detik, Greed 16,4 detik, Gluttony 16,8 detik. Semuanya sama
  seperti sebelumnya, warna judul benar.
- **Respawn** saat berjalan, saat caption, saat topeng melayang, saat topeng hancur dan saat judul: semuanya bersih.
  - Kamera normal, gacha tertutup, HUD menyala, ambience 0,100, walk speed 16.
  - Tidak ada yang tersembunyi, tidak ada debu, kepulan atau aliran tersisa, tidak ada suara tertinggal.
  - Topeng Envy asli tetap menempel di wajahnya.
- **LEAVE** setelah adegan penuh: normal, karakter terlihat.
- **Isolasi dari server:** server tidak pernah punya folder adegan, salinan atau efek.
- **Teks di HP:** diukur di label asli. `ENVY` 227 dari kotak 464 px desain, `THE COPYCAT` 199, baris bawah 253, caption
  terlebar 244 dari 600 (satu baris). Paling lega dari semua Sin.
- **Console:** tidak ada error dari kode sinematik.

## 12. Tes yang belum selesai

- **Ditonton dan didengar langsung.** Di sesi ini tampilan 3D Studio hampir selalu hitam di screenshot. Hanya satu
  frame asli yang terlihat: dua tangan saling berhadapan di shot `Echo`, dan terbaca seperti cermin. Sisanya diukur
  dari data. **Owner perlu menonton satu kali.**
- Apakah condong 7° dan miring kepala 14° cukup terlihat, terutama di HP.
- Bunyi `Mask` belum didengar.
- Server live dengan pemain lain yang menonton (seharusnya mereka tidak melihat apa pun).
- Pemain R6 asli (baru diuji dengan dummy).
- HP sungguhan dan Device Simulator.
- ID animasi yang sudah dipublish.

## 13. Hal yang perlu diperhatikan saat menonton

- **Durasi 15,5 detik**, lebih panjang dari target 12–13 detik (Lust 13,7, Wrath 12,6, Pride 17,3, Greed 16,4, Gluttony
  16,8). Sebagian besar adalah gemanya sendiri (4,3 detik). Bisa dipersingkat lewat config: `Timing.WalkAt`,
  `EchoHold`, `HoldAfter`. Atau buang gerakan pertama (perlu klip baru).
- **Sloth:** tumpang tindih kotak sampai 0,25 stud saat Envy menoleh di tempat, sama seperti showcase asli (0,26).
- **Topeng melayang** diam di posisi frame saat dilepas. Kalau kepalanya sedang bergerak saat itu, posisinya bisa
  sedikit bergeser dari wajah.

## 14. Versi dan backup

- **Lobby v448** (Team Create, tersimpan, **belum dipublish**).
- Riwayat:
  - v437: Fase 1;
  - v440: Fase 2;
  - v443: Fase 3;
  - v444: atribut suara topeng;
  - v445: Fase 4;
  - v448: Fase 5, perbaikan kamera setelah respawn di `GachaCounter` dan `SupplyCounter`.
- Fase 6 tidak mengubah apa pun di place.
- Backup di `ServerStorage.ScriptBackups`:
  - `2026-12-14_BeforeEnvyAwakening`;
  - `2026-12-14_BeforeEnvyClips`;
  - `2026-12-14_BeforeEnvyScene`;
  - `2026-12-14_BeforeEnvyGacha`;
  - `2026-12-14_BeforeRespawnCameraFix`.

## 16. Klip dibuat lebih luwes (v463, 2026-12-15)

Owner bilang animasi Envy terlalu kaku. Ke-4 klip Envy dan ke-8 klip pemain dibangun ulang. Panjang, nama marker dan
waktunya sama, jadi kode adegan tidak berubah.

- Modul baru `ServerStorage.ClassAwakeningAuthoring.LiveClip`: bake 24 fps, `Lag` per bagian (kepala dan lengan bawah
  sedikit terlambat), easing per key, overlay `Live(t)` untuk napas supaya pose diam tetap hidup, dan `Sample(t)` untuk
  loop prosedural (jalan Envy).
- Cek dibanding klip lama: tumpang tindih dengan Sloth tetap −0,31; jarak ke pemain saat echo 0,69 (R6) dan 0,56
  (R15), tidak bersentuhan; kaki selisih ≤ 0,02. Kecepatan puncak kepala turun (Turn 130 → 98°/s, Echo 133 → 116°/s,
  reaksi pemain 299 → 266°/s). Satu run x1 di Play: 16,1 dtk, tanpa error. Belum ditonton langsung di kecepatan penuh.
- Backup `2026-12-15_BeforeEnvyLoosen`. Klip yang harus dipublish owner adalah versi v463 ini.

## 15. Berikutnya

Sloth, Sin terakhir. Pipeline sama, aturan kamera tenang yang sama, dan setiap Sin berakhir dengan merasuki pemain.
Sloth tidur di lantai, jadi bagian bangkitnya perlu perhatian seperti Gluttony. Setelah Sloth punya adegan, baris
"tanpa adegan" di panel tidak punya Sin lagi: arahkan ke class non-Sin atau hapus.
