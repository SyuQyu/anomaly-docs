# Laporan Akhir: CLASS AWAKENING — WRATH: THE WARDEN'S OATH

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v390**, belum dipublish (publish hanya oleh
owner). Detail teknis lengkap ada di [WRATH_AWAKENING_HANDOFF.md](WRATH_AWAKENING_HANDOFF.md), brief dan audit Fase 0
di [WRATH_AWAKENING_BRIEF.md](WRATH_AWAKENING_BRIEF.md). Sistemnya sama dengan Lust:
[LUST_AWAKENING_FINAL_REPORT_ID.md](LUST_AWAKENING_FINAL_REPORT_ID.md).

## 1. Cara sinematik dimulai

- **Syarat:** hasil gacha dari server harus `Kind == "Role"`, `Id == "Wrath"`, dan `New == true`.
- **Urutan:** sama seperti Lust. Token mendarat, reveal selesai, state gacha masuk ke `Awakening`, UI bergeser
  keluar, layar hitam, lalu `ClassAwakening.Play` mengambil alih kamera lewat `GachaCounter`.
- **Sifat:** lokal dan visual saja. Server sudah memberi dan menyimpan Wrath sebelum hasil dikirim. Sinematik tidak
  memberi apa pun dan tidak meng-equip.

## 2. Alur adegan (sekitar 12,5 detik)

| Waktu | Kejadian |
| --- | --- |
| 0 | Rumble masuk (1,4 detik), layar hitam |
| ±1,0 | Fade-in di kamera `Establish`. Salinan Wrath duduk di bangku dengan idle yang sinkron dengan aslinya. Proxy pemain menunggu dengan gelisah (`PlayerFaceWait`) |
| ±1,0 | Wrath bangkit (`WrathAwakeningRise`): kepala tersentak naik, bahu naik menahan amarah, condong ke depan, mendorong lutut, berdiri |
| ±1,7 | Bunyi kayu berderit (`Creak`), Wrath bergeser dari kursi ke `StandMark` dalam 0,6 detik |
| ±2,5 | Jalan berat ke arah pemain (`WrathApproachWalk`), langkah berat dengan pitch rendah, kamera `Advance` |
| ±5,0 | Berhenti dan mencengkeram bahu kiri pemain, wajah berhadapan (`WrathClaimGrab`). Pemain tersentak (`PlayerGrabReaction`), bunyi cengkeraman, detak jantung yang makin cepat |
| ±5,5 | Satu dari tiga kalimat muncul sebagai caption: "Let them come." / "You run. I'll be right behind you." / "Don't you dare stop." |
| ±7,4 | Bara api: percikan keluar dari torso dan lengan, jejak merah mengalir dari bahu ke tangan lalu masuk ke dada pemain. Wrath memudar dari kaki ke atas, lengan yang mencengkeram paling akhir |
| ±7,9 | Denyut di dada pemain, detak jantung berhenti. Pemain melengkung lalu mengepal dan siap bertarung (`PlayerFuryReaction` → `PlayerFuryIdle`) |
| ±8,9 | Judul: LEGENDARY CLASS ACQUIRED · **WRATH** (merah D8392E) · THE WARDEN · YOUR FURY HAS A KEEPER. |
| ±12,5 | Fade hitam, cleanup, kembali ke shot Reveal gacha, lalu summary normal |

Tidak ada suara vokal (sesuai keputusan owner setelah bisikan Lust dihapus).

## 3. Panggung dan kamera

- Folder baru `Workspace.RoleBoard.Awakening.Wrath`: `Stage` (WrathStart, StandMark, GrabMark, PlayerMark) dan
  `Cameras` (Establish, Rise, Advance, Claim, Transfer, Final). Semua marker tak terlihat, tanpa collision.
- Panggung Lust tidak diubah.
- `StandMark` digeser supaya kaki Wrath tidak menembus bibir depan bangku (diukur dengan raycast, karena kotak mesh
  bangku terlalu kasar).
- `GrabMark` digeser 0,58 ke samping supaya lengan kanannya pas ke bahu kiri pemain.

## 4. Klip animasi

12 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips`, dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`: `WrathClipSpec`, `WrathReactionSpec`, `ReactionRig`, `BuildWrathClips`).

- **Wrath:** `WrathAwakeningRise`, `WrathApproachWalk`, `WrathClaimGrab`, `WrathEmberFade`.
- **Pemain (R15 dan R6):** `PlayerFaceWait`, `PlayerGrabReaction`, `PlayerFuryReaction`, `PlayerFuryIdle`.

Kecocokan cengkeraman diukur tiap 0,05 detik dengan klip Wrath dan reaksi pemain diputar bersamaan:

| Pemain | Telapak ke bahu (rata-rata) | Tumpang tindih saat menahan | Wajah ke kepala (min) |
| --- | --- | --- | --- |
| Avatar R15 owner | 0,33 | 0,06 | 1,39 |
| R15 default | 0,44 | 0,21 (satu tarikan napas) | 1,30 |
| R6 default | 0,61 | 0,27 (satu tarikan napas) | 1,22 |

Angka tumpang tindih diukur dari kotak part, jadi lebih besar dari mesh aslinya. Tidak ada T-pose atau lompatan
pose.

## 5. Efek dan suara

- **Efek** (`Wrath.Effects`, salinan template Lust yang diwarnai ulang): `EmberBurst` (asap merah gelap + bara
  oranye-merah), `EmberTrail` (jejak merah + percikan), `ChestPulse` (denyut merah dan cahaya).
- **Suara** (`Wrath.Audio`): 5 SFX baru dari library berlisensi (Rumble, Creak, Grab, Ignite, Surge), semuanya lolos
  gate keamanan aset sebagai **STATIC ASSET** (lihat ASSET_SECURITY_REPORT.md). Step, Beat, Pulse dan Title disalin
  dari Lust.

## 6. Perubahan pada sistem bersama

Sistem awakening sekarang bekerja per class, jadi Sin berikutnya cukup menambah entri config, panggung, klip dan satu
sequence.

- `ClassAwakeningConfig`: `RARITY_ORDER`; Lust mendapat `Color`, `Marks`, `ProxyClips`; entri baru `CLASSES.Wrath`.
- `LobbyClient.ClassAwakening`:
  - panggung per class (`Stage`), marker per class (`Marks`), daftar klip dari config;
  - `scene.Lust` menjadi `scene.Sin`;
  - helper baru `glide`, `standAt`, `chestPulse`, `setEmitters`, `emberTrail`;
  - `Sequences.WardensOath` dan preview Wrath (`PreviewSets`);
  - `FindAll`, `Play` dengan `Hold`, dan `Release` untuk merangkai beberapa adegan.
- `LobbyClient.GachaScreen`: `awaken` menerima daftar class.

## 7. Batch dengan beberapa class baru

- Semua class baru yang punya adegan diputar dalam satu batch, **yang paling langka dulu**, lalu menurut urutan di
  batch.
- Jadi x10 dengan Lust baru dan Wrath baru memutar Wrath, lalu Lust, lalu summary normal. Layar tetap hitam penuh di
  antara keduanya.
- Summary tetap mengikuti urutan server.

## 8. Bug yang ditemukan dan diperbaiki

- **Ambience tertahan pelan (0,063, seharusnya 0,10) setelah dua adegan berturut-turut.** `duck` sekarang mengingat
  volume asli saat restore masih berjalan. Perbaikan ini juga melindungi Lust. Terverifikasi 0,100 → 0,025 selama
  adegan → 0,100 sesudahnya.

## 9. Panel preview (khusus Studio)

Judul panel sekarang "AWAKENING PREVIEW". Baris baru: PULL x1 NEW WRATH, x10 NEW WRATH di #8, DUPLICATE WRATH, x10
NEW LUST #3 + WRATH #7, NEW PRIDE (tanpa adegan), WRATH CLIPS dan WRATH PLAYER CLIPS (R15/R6).

## 10. Aset animasi dan statusnya

**Status: BELUM DIPUBLISH.**
- Di Studio klip diputar lewat `KeyframeSequenceProvider`.
- Di game live, selama ID masih 0, sinematik Wrath **dilewati** (`CanPlay`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Wrath.Clips` → Save to
  Roblox (grup Jothem Studio), lalu kirim 12 ID untuk `ClassAwakeningConfig.CLASSES.Wrath.Animations`.
- 12 klip Lust juga masih menunggu dipublish.

## 11. Tes yang selesai

- **Pull asli lewat server** (koin admin, 10 batch x10): batch dengan Lust baru memutar satu adegan Lust; batch dengan
  Wrath baru #2 dan Wrath duplikat #7 memutar satu adegan Wrath (12,7 detik). Wrath dimiliki, +300 XP dari duplikat,
  tidak di-equip, data server dan klien cocok.
- **Hasil palsu:** x1 Wrath baru (dua kali, semua cue berurutan), x10 Wrath di #8 (satu adegan), Wrath duplikat dan
  Pride baru (tanpa adegan), Lust + Wrath x10 (Wrath lalu Lust).
- **Respawn** saat bangkit, jalan, cengkeraman (caption tampil), bara, judul, dan di tengah rangkaian Lust + Wrath:
  semuanya bersih (kamera, Wrath asli + tag, HUD, ambience, tanpa sisa efek).
- **LEAVE** setelah adegan, buka lagi, lalu pull x1: normal.
- **Isolasi dari server:** tidak ada folder, Wrath asli di tempatnya, karakter pemain tidak tersentuh.
- **HP (simulator iPhone 7):** kalimat terpanjang 13 px dan muat; judul 10–49 px, semua di layar.
- **Semua preview:** klip Wrath, reaksi pemain R15 dan R6 dummy, Partner OFF, kamera Front. Preview Lust masih jalan.
- **Console:** tidak ada error dari kode sinematik.

## 12. Tes yang belum selesai

- Dua klien sungguhan (baru dicek dari sisi server).
- Pemain R6 asli (game memakai avatar R15; R6 baru diuji dengan dummy).
- Gamepad.
- Visual dan suara didengar langsung. **Mohon ditonton di Play: panel preview → "PULL x1 NEW WRATH".**
- ID animasi yang sudah dipublish.
- Guncangan kamera di tiap langkah dari brief: tidak dibuat karena butuh kode kamera baru.

## 13. Hal yang perlu diperhatikan saat menonton

- **Bantalan bahu berduri:** saat lengan terangkat mencengkeram, lengan atas bisa menembus bagian depan bantalan.
- **Avatar kecil (R6 default):** tangan masuk sekitar 0,27 ke lengan pemain pada satu tarikan napas. Kalau terlihat,
  bisa ditambah geseran titik cengkeram per rig.
- **Bangku:** kaki Wrath bergeser keluar dari kursi selama ±0,2 detik saat berdiri, seperti orang berdiri sungguhan.

## 14. Versi dan backup

- **Lobby v390** (Team Create, tersimpan, **belum dipublish**).
- Riwayat: v382 (Fase 1), v386 (Fase 2), v388 (Fase 3), v390 (Fase 4). Fase 5 tidak mengubah apa pun.
- Backup: `ServerStorage.ScriptBackups.2026-12-11_BeforeWrathAwakening` dan `2026-12-11_BeforeWrathGacha`.
