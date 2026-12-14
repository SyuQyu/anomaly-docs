# Laporan Akhir: CLASS AWAKENING — PRIDE: THE APPRAISAL

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v401**, belum dipublish (publish hanya oleh
owner). Detail teknis lengkap ada di [PRIDE_AWAKENING_HANDOFF.md](PRIDE_AWAKENING_HANDOFF.md), brief dan audit Fase 0
di [PRIDE_AWAKENING_BRIEF.md](PRIDE_AWAKENING_BRIEF.md). Sistemnya sama dengan Lust dan Wrath:
[LUST_AWAKENING_FINAL_REPORT_ID.md](LUST_AWAKENING_FINAL_REPORT_ID.md),
[WRATH_AWAKENING_FINAL_REPORT_ID.md](WRATH_AWAKENING_FINAL_REPORT_ID.md).

## 1. Cara sinematik dimulai

- **Syarat:** hasil gacha dari server harus `Kind == "Role"`, `Id == "Inspector"` (Pride), dan `New == true`.
- **Urutan:** sama seperti Lust dan Wrath. Token mendarat, reveal selesai, state gacha masuk ke `Awakening`, UI
  bergeser keluar, layar hitam, lalu `ClassAwakening.Play` mengambil alih kamera lewat `GachaCounter`.
- **Sifat:** lokal dan visual saja. Server sudah memberi dan menyimpan Pride sebelum hasil dikirim. Sinematik tidak
  memberi apa pun dan tidak meng-equip.

## 2. Alur adegan (sekitar 17 detik)

| Waktu | Kejadian |
| --- | --- |
| 0 | Pad masuk (1,6 detik), layar hitam |
| ±1,0 | Fade-in di kamera `Establish`. Salinan Pride duduk di singgasana dengan idle yang sinkron dengan aslinya. Proxy pemain berdiri kaku dan gugup (`PlayerScrutinyWait`) |
| ±1,0 | Pride bangkit (`PrideAwakeningRise`), kamera `Appraise`: menyadari pemain, condong dan mengamati, kilau di monokel (bunyi `Glint`), lalu berdiri dengan tenang, merapikan jas, tangan di belakang punggung |
| ±2,4 | Bunyi kain (`Rustle`), kamera `Rise`, Pride bergeser ke `StandMark` dalam 0,6 detik |
| ±3,5 | Jalan terukur ke arah pemain (`PrideInspectWalk`), kamera `Circle` |
| | Di waypoint 1 ia berganti ke langkah samping (`PrideSideStep`) dan mengitari pemain sambil terus menatapnya, sampai `VerdictMark` |
| ±7,6 | Putusan (`PrideVerdict`), kamera `Verdict`: Pride berhenti di depan kanan pemain |
| ±8,4 | Tangan kanan mengangkat dagu pemain (`PlayerChinReaction`), detak jantung |
| ±8,8 | Satu dari tiga kalimat muncul sebagai caption: "You'll do." / "Chin up. You represent me now." / "Don't disappoint me." |
| ±9,4 | Ia mengambil mahkota dari kepalanya sendiri (bunyi denting) |
| ±10,2 | Kamera `Transfer`, mahkota dipasang di kepala pemain dan menyesuaikan ukuran kepalanya |
| ±10,7 | Pecah kaca (`PrideGlassFade`): Pride mundur, lengan turun ke samping, mengangguk puas. Kepingan kaca cyan dari lengan dan kaki, lalu torso, lalu kepala dan monokel paling akhir. Jejak emas-ke-cyan mengalir dari mahkota ke dada pemain |
| ±12,3 | Denyut cyan di dada pemain, detak jantung berhenti. Pemain berdiri tegak, dada dan dagu naik (`PlayerPrideReaction` → `PlayerPrideIdle`), kilau di mata kanan |
| ±14,0 | Judul: LEGENDARY CLASS ACQUIRED · **PRIDE** (cyan 3FC8E8) · THE INSPECTOR · NOTHING ESCAPES YOUR EYE. |
| ±17,1 | Fade hitam, cleanup, kembali ke shot Reveal gacha, lalu summary normal |

Tidak ada suara vokal (sesuai keputusan owner).

## 3. Panggung dan kamera

- Folder baru `Workspace.RoleBoard.Awakening.Pride`:
  - `Stage`: PrideStart, StandMark, PrideWaypoint01–06, VerdictMark, PlayerMark.
  - `Cameras`: Establish, Appraise, Rise, Circle, Verdict, Transfer, Final.
  - Semua marker tak terlihat, tanpa collision.
- Panggung Lust dan Wrath tidak diubah.
- Waypoint dan `VerdictMark` punya atribut `ReferenceScale` 1,276, jadi lingkaran membesar dan mengecil mengikuti
  ukuran pemain (aturan yang sama dengan titik pelukan Lust dan titik cengkeram Wrath).
- `PrideWaypoint01` membuat jalan dari bangku menyentuh lingkaran dari luar, tidak memotong ke dalam.
- Semua kamera dicek dengan viewport asli dan raycast: tidak ada dinding di antara kamera dan targetnya.

## 4. Klip animasi

13 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Pride.Clips`, dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`: `PrideClipSpec`, `PrideReactionSpec`, `ReactionRig`, `BuildPrideClips`).

- **Pride:** `PrideAwakeningRise`, `PrideInspectWalk`, `PrideSideStep`, `PrideVerdict`, `PrideGlassFade`.
- **Pemain (R15 dan R6):** `PlayerScrutinyWait`, `PlayerChinReaction`, `PlayerPrideReaction`, `PlayerPrideIdle`.

Tiga keputusan dari hasil pengukuran:

- **Pride 10 % lebih tinggi dari pemain.** Lengan R6 lurus dan jangkauannya terbatas. Pada tinggi yang sama ia tidak
  bisa menaruh mahkota di kepala pemain. Pada 1,1× tangannya sampai sekitar 0,45 dari kepala, dan ia menatap ke
  bawah, yang cocok untuk Pride.
- **Monokel:** lengan lurus tidak bisa menyentuh wajahnya sendiri, jadi ia condong dan mengamati, lalu monokelnya
  berkilau.
- **Langkah samping:** berjalan maju mengitari pemain membuat lengannya menembus pemain. Menghadap pemain dan
  melangkah ke samping hanya butuh kedalaman tubuhnya (±0,6).

Kecocokan diukur tiap 0,05 detik dengan klip Pride dan reaksi pemain diputar bersamaan:

| Pemain | Tumpang tindih saat mengitari | Tangan ke dagu (rata-rata) | Jarak mahkota | Wajah ke wajah (min) |
| --- | --- | --- | --- | --- |
| Avatar R15 owner | 0 % | 0,42 | 0,46 | 2,07 |
| R15 default | 4 % | 0,36 | 0,45 | 1,89 |
| R6 default | 10 % (satu langkah, menyentuh lengan kiri) | 0,26 | 0,51 | 1,70 |

Angka tumpang tindih diukur dari kotak part, jadi lebih besar dari mesh aslinya. Saat pecah kaca tidak ada
tumpang tindih. Frame pertama sama persis dengan pose singgasana. Tidak ada T-pose atau lompatan pose. Kecepatan
sendi tertinggi 357°/detik (lengan dari dagu ke mahkota).

## 5. Efek dan suara

- **Efek** (`Pride.Effects`, salinan template Wrath yang diwarnai ulang):
  - `GlassBurst`: kabut cyan pucat + kepingan kaca cyan;
  - `ChestPulse`: denyut cyan;
  - `Glint`: kilatan + cahaya kecil (monokel dan mata pemain);
  - `CrownTrail`: jejak emas ke cyan.
- **Suara** (`Pride.Audio`):
  - 3 SFX baru dari library berlisensi (Pad, Glint, Crown), semuanya lolos gate keamanan aset sebagai
    **STATIC ASSET** (lihat ASSET_SECURITY_REPORT.md);
  - Step, Rustle, Shimmer, Wisp, Beat, Pulse dan Title disalin dari Lust.
- **Mahkota:** mahkota asli tetap di Pride di bangku. Yang dipakai adalah salinan di dalam holder lokal, jadi cleanup
  selalu menghapusnya. Topi pemain sendiri hanya disembunyikan di proxy.

## 6. Perubahan pada sistem bersama

Sistem per class dari Wrath dipakai ulang. Perubahan kecil:

- `ClassAwakeningConfig`: entri baru `CLASSES.Inspector` (semua timing, suara, skala, kamera).
- `LobbyClient.ClassAwakening`:
  - `prepare` menyimpan `scene.PlayerFloor`;
  - `route`: waypoint dengan atribut `ReferenceScale` diskalakan mengikuti pemain. Waypoint tanpa atribut tetap
    seperti sebelumnya, jadi Lust tidak berubah;
  - `walk` mendapat dua argumen opsional (`face`, `track`). Lust dan Wrath tidak memakainya;
  - helper baru: `circleWalk`, `glint`, `eyeOffset`, mahkota (`crownOf`, `holdCrown`, `crownOn`, `crownHome`),
    `crownTrail`, `glassBurst`;
  - `Sequences.TheAppraisal` dan preview Pride (`PreviewSets`).
- `LobbyClient.GachaScreen`: tidak berubah.

## 7. Batch dengan beberapa class baru

- Semua class baru yang punya adegan diputar dalam satu batch, **yang paling langka dulu**, lalu menurut urutan di
  batch.
- Pride dan Wrath sama-sama Legendary, jadi yang muncul lebih dulu di batch diputar lebih dulu. Lust (Epic) diputar
  setelah keduanya.
- Layar tetap hitam penuh di antara adegan. Summary tetap mengikuti urutan server.
- Batch dengan ketiga class baru sekaligus berjalan ±48 detik sebelum summary. Ini jarang sekali, tapi kalau terasa
  terlalu lama, adegan kedua dan ketiga bisa melewati shot pembukanya.

## 8. Bug yang ditemukan dan diperbaiki

- **Proxy tanpa animasi selama 0,8 detik** antara reaksi dagu dan reaksi bangga. `PlayerChinReaction` diperpanjang ke
  4,0 detik. Terukur: 0,00 detik tanpa klip.
- **Tangan di dagu masuk ke dada pemain (32 %)** dan **lengan menyapu dada pemain di detik 3,0.** Pose dihitung ulang;
  lengan sekarang naik lalu turun ke samping saat pecah kaca.
- **Lingkaran menembus rig default di sisi (12–19 %).** Lingkaran dilebarkan ke 3,0 di sisi dan diagonal.
- **Gerak pecah kaca terlalu cepat (429°/detik).** Diperlambat ke 310°/detik supaya Pride tidak terlihat terburu-buru.

## 9. Panel preview (khusus Studio)

Baris baru di panel "AWAKENING PREVIEW":

- PULL x1 NEW PRIDE;
- PULL x10 NEW PRIDE di #4;
- PULL x1 DUPLICATE PRIDE;
- x10 NEW WRATH #2 + PRIDE #6;
- x10 NEW PRIDE #3 + WRATH #8;
- x10 NEW LUST #1 + PRIDE #5 + WRATH #9;
- NEW GREED (tanpa adegan), menggantikan baris NEW PRIDE lama;
- PRIDE CLIPS dan PRIDE PLAYER CLIPS (R15/R6).

## 10. Aset animasi dan statusnya

**Status: BELUM DIPUBLISH.**
- Di Studio klip diputar lewat `KeyframeSequenceProvider`.
- Di game live, selama ID masih 0, sinematik Pride **dilewati** (`CanPlay("Inspector")`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Pride.Clips` → Save to
  Roblox (grup Jothem Studio), lalu kirim 13 ID untuk `ClassAwakeningConfig.CLASSES.Inspector.Animations`.
- 12 klip Wrath dan 12 klip Lust juga masih menunggu dipublish.

## 11. Tes yang selesai

- **Pull asli lewat server** (koin admin, batch x10): batch 3 mendapat Pride baru dan Lust baru. Rangkaian asli
  memutar Pride (17,3 detik), lalu Lust, lalu summary dengan PRIDE / NEW. Server: `ClassOwned_Inspector` true,
  `Class` tetap kosong (tidak di-equip). Batch tanpa class baru: tanpa adegan.
- **Hasil palsu dari panel:** x1 Pride baru (tiga kali, semua cue berurutan), x10 Pride di #4 (satu adegan), Pride
  duplikat dan Greed baru (tanpa adegan), Wrath + Pride dan Pride + Wrath (pergantian dalam frame yang sama di layar
  hitam penuh), Lust + Pride + Wrath (Pride → Wrath → Lust, summary sesuai urutan batch).
- **Regresi:** adegan Lust 13,7 detik dan Wrath 12,6 detik, sama seperti sebelumnya.
- **Mahkota:** 0,13 dari `HatAttachment` pemain, ukuran 0,86 untuk kepala 1,06. Hanya ada satu mahkota di dunia
  setelah adegan.
- **Respawn** saat bangkit, mengitari, dagu, mahkota terpasang, pecah kaca, judul, dan di tengah rangkaian: semuanya
  bersih (kamera, Pride asli + mahkota + tag, HUD, ambience 0,100, tanpa sisa efek, tanpa detak jantung tertinggal).
- **LEAVE** setelah adegan, buka lagi, lalu pull x1 asli: normal (150 koin, tanpa adegan).
- **Isolasi dari server:** tidak ada folder, Pride asli di tempatnya dengan mahkota, karakter pemain tidak tersentuh.
- **HP (simulator iPhone 7):** caption 13 px, kalimat terpanjang memakai 202 dari 302 px; judul 10–49 px, semua muat
  di layar. Simulator dikembalikan ke default.
- **Semua preview:** klip Pride, reaksi pemain R15 dan R6 dummy, Partner OFF, kamera Front, mode loop (mahkota
  kembali tiap putaran). Preview Lust dan Wrath masih jalan.
- **Console:** tidak ada error dari kode sinematik.

## 12. Tes yang belum selesai

- Dua klien sungguhan (baru dicek dari sisi server).
- Pemain R6 asli (game memakai avatar R15; R6 baru diuji dengan dummy).
- Gamepad.
- Visual dan suara didengar langsung. **Mohon ditonton di Play: panel preview → "PULL x1 NEW PRIDE".**
- ID animasi yang sudah dipublish.

## 13. Hal yang perlu diperhatikan saat menonton

- **Durasi 17 detik**, lebih panjang dari Lust (13,7) dan Wrath (12,5), terutama karena 4 detik mengitari dan 3 detik
  putusan. Mudah dipersingkat lewat config: `WalkSpeed`, `WalkAt`, `VerdictHold`.
- **Mahkota meluncur:** mahkota bergeser ±0,45 dari tangan ke kepala dalam 0,3 detik.
- **Langkah samping:** kaki mungkin terlihat sedikit meluncur.
- **Dagu:** di avatar kotak, tangan juga menyentuh bagian atas dada.
- **R6 default:** lingkaran menyentuh lengan kiri pada satu langkah (10 % kotak).

## 14. Versi dan backup

- **Lobby v401** (Team Create, tersimpan, **belum dipublish**).
- Riwayat: v393 (Fase 1), v396 (Fase 2), v400 (Fase 3), v401 (Fase 4). Fase 5 tidak mengubah apa pun.
- Backup: `ServerStorage.ScriptBackups.2026-12-11_BeforePrideAwakening`, `2026-12-11_BeforePrideScene` dan
  `2026-12-11_BeforePrideGacha`.
