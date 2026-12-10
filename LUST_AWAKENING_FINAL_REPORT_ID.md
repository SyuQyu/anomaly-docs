# Laporan Akhir: EXCLUSIVE CLASS AWAKENING — LUST: PLAYFUL POSSESSION

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v380**, belum dipublish (publish hanya oleh
owner). Detail teknis lengkap ada di [LUST_AWAKENING_HANDOFF.md](LUST_AWAKENING_HANDOFF.md).

## 1. Cara sinematik dimulai

- **Syarat (strict):** sinematik hanya jalan kalau hasil gacha dari server memenuhi `Kind == "Role"`,
  `Id == "Medium"`, dan `New == true`.
- **Urutan:**
  1. Token mendarat.
  2. Suara reveal (+ RevealBoom untuk Sin) dan gestur keeper selesai.
  3. Setelah jeda 0,9 detik, state gacha masuk ke `Awakening`. PULL ×1, PULL ×10 dan LEAVE dimatikan.
  4. UI gacha bergeser keluar, layar memudar ke hitam, lalu `ClassAwakening.Play` mengambil alih kamera lewat
     `GachaCounter` yang sudah ada (bukan controller kamera baru).
- **Sifat:** semuanya lokal dan visual saja. Server sudah memberi dan menyimpan Lust sebelum hasil dikirim.
  Sinematik tidak memberi apa pun, tidak meng-equip, dan tidak menambah data baru.

## 2. Transisi dari pose showcase

Di balik layar hitam:
- Lust asli di RoleBoard disembunyikan secara lokal (`LocalTransparencyModifier`).
- Sebuah salinan diletakkan di pivot yang sama dan memutar idle showcase pada `TimePosition` yang sama dengan
  aslinya.
- Klip `LustAwakeningTurn` dimulai tepat dari pose showcase. Selisih frame pertama terukur 0,000 stud.
- Idle lalu di-crossfade 0,6 detik ke turn: hip pop, rambut dikibas, tangan turun, lalu condong ke depan.

## 3. Pendekatan (approach)

- **Rute:** Lust berjalan lewat LustWaypoint01 → 02 → titik hug di belakang pemain, dengan klip
  `LustApproachWalk`. Jalannya mengendap: badan condong, langkah lebar, pinggul dan bahu bergoyang, kepala
  menoleh kiri-kanan.
- **Gerak:** kecepatan 2,7 × skala stud/detik, belokan halus, dan skala tumbuh dari 1,0 ke skala hug.
- **Suara:** langkah salju di tiap kontak kaki, dengan pitch berbeda tiap langkah.
- **Kamera:** bergerak dari Establish ke Approach.
- **Pemain:** menunggu dengan idle baru (bernapas, memindah tumpuan, menoleh) dan tidak membeku lagi.

## 4. Pelukan (hug)

- **Lust:** jongkok antisipasi, lalu meluncur ke sisi kiri pemain (sisi buta). Pipinya di samping wajah pemain,
  lengan kiri melingkar ke dada, tangan kanan di bahu kanan. Selama hold ia nuzzle dan bergoyang, jadi tidak ada
  hold yang diam.
- **Pemain:** pada marker `Hug`, reaksinya: kaget satu badan (lutut turun, bahu naik, lengan terlempar), menoleh
  sekitar 18° ke arahnya sambil sedikit menjauh, tangan gelisah di dada, menelan ludah, gemetar.
- **Suara:** cloth rustle dan detak jantung yang makin cepat.
- **Ukuran:** skala Lust dihitung dari tinggi bahu avatar. Tangan tetap di bahu (jarak 0,62–0,77 stud), jarak
  pusat kepala 1,07–1,29 stud.

## 5. Bisikan (whisper)

- Pada marker `Whisper`, satu dari tiga kalimat ("Did you miss me?" / "Don't look so surprised." / "You weren't
  expecting company?") diketik sebagai caption.
- **Suara bisikan dihapus** atas permintaan owner (kualitasnya buruk). Tidak ada suara vokal sama sekali.

## 6. Efek possession

- **Visual:**
  - Lust melirik dan "wink" ke kamera, pelukan mengendur, punggung melengkung, lalu naik dengan lengan terbuka.
  - Kabut ungu (mist + motes) keluar dari torso dan kepala.
  - Lengan, lalu torso/kepala/aksesori, lalu kaki memudar.
  - Jejak ungu terbang dari kepalanya ke dada pemain dalam 0,55 detik, dan dada berdenyut (partikel + cahaya).
- **Pemain:** melengkung ke belakang dengan lengan terlempar, kejang, membungkuk memegang dada, lalu berdiri.
  Klip baru `PlayerAwakened`: menatap tangan, mengepal, lalu berdiri tegak sambil tersenyum miring di bawah judul.
- **Suara:** shimmer, wisp, boom di dada (detak jantung berhenti), boom judul, dan drone di sepanjang adegan.
- **Judul:** "EPIC CLASS ACQUIRED · LUST · THE MEDIUM · A NEW PRESENCE AWAKENS."

## 7. Proxy

- **Proxy pemain:**
  - Salinan lokal karakter pemain sendiri, jadi avatarnya sendiri (R15 atau R6).
  - Script, tool, suara dan GUI dibuang, collision mati, dan disembunyikan sampai layar hitam.
  - Karakter asli disembunyikan lewat `HideSelf`.
- **Salinan Lust:** dibuat dari model showcase.
- **Lokasi:** keduanya hanya ada di folder lokal `Workspace.ClassAwakening`. Server tidak pernah melihatnya
  (sudah dicek dari sisi server saat sinematik berjalan).

## 8. Pemulihan (restoration)

`cleanup` aman dipanggil dua kali, dan berjalan saat selesai, gagal, `Cancel()`, atau respawn. Isinya:
- menghentikan track, memutus koneksi, dan menghapus folder (termasuk semua suara);
- mengembalikan semua `LocalTransparencyModifier` dan `Enabled` yang disimpan (Lust asli + tag, pemain lain,
  karakter sendiri);
- meng-unduck ambience dan mereset overlay;
- memotong kamera kembali ke shot Reveal gacha, lalu fade-in.

Setelah itu chrome dan menu gacha kembali, baris hasil diketik, summary normal tampil, dan state menjadi `Results`.

## 9. Duplikat

- **Lust duplikat** (`New == false`): tidak ada sinematik, hanya baris normal "Seems you have met this one before."
  dan +300 XP. Teruji dengan hasil server asli.
- **Hasil yang sama datang lagi:** tidak memicu lagi, karena ada penanda sekali per sesi klien (`awakened`).
  Selama `Awakening`, hasil baru tidak diterima.

## 10. x10

- **Waktu:** sinematik menunggu sampai kesepuluh token mendarat, lalu jalan **tepat sekali** per batch.
- **Urutan:** summary mengikuti urutan server.
- **Teruji dengan hasil server asli:** Lust baru di #2 dan Lust duplikat di #6 dalam batch yang sama. Hasilnya 1
  sinematik; #2 `LUST / NEW`, #6 `LUST / +300 XP`.

## 11. Aset animasi dan statusnya

Ada 12 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Lust.Clips`. Semua dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`):
- **Lust:** `LustAwakeningTurn`, `LustApproachWalk`, `LustSurpriseHug`, `LustPossessionDissolve`.
- **Pemain (R15 dan R6):** `PlayerWaitIdle`, `PlayerHugReaction`, `PlayerPossessionReaction`, `PlayerAwakened`.

**Status: BELUM DIPUBLISH.**
- Di Studio klip diputar lewat `KeyframeSequenceProvider` (khusus Studio).
- Di game live, selama ID masih 0, sinematik **dilewati** (`CanPlay`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence → Save to Roblox (grup Jothem Studio), lalu kirim 12 ID untuk
  `ClassAwakeningConfig.CLASSES.Medium.Animations`.

**Suara:** 9 SFX non-vokal dari library berlisensi (Pro Sound Effects / APM) plus boom gacha yang sudah ada.
Semuanya lolos gate keamanan aset sebagai **STATIC ASSET** (lihat ASSET_SECURITY_REPORT.md).

## 12. Script dan instance yang diubah

**Script:**
- `LobbyClient.GachaScreen`:
  - state `Awakening`, `awaken()`, dan guard sekali per sesi;
  - `abort()` memanggil `Cancel`;
  - `GachaScreen.Preview()` khusus Studio.
- `LobbyClient.GachaCounter`: `Frame`, `Cut`, `CutTo`, `HideSelf`, dan parameter `quiet`.
- `LobbyClient.ClassAwakening` (baru): controller sinematik, preview, dan suara.
- `ReplicatedStorage.ClassAwakeningAssets.ClassAwakeningConfig` (baru): semua tunable.
- Panel preview khusus Studio: `StarterGui.AwakeningPreview`, `StarterPlayerScripts.AwakeningPreview`,
  `AwakeningPreviewConfig`, `PreviewRigs`.

**Instance:**
- `ClassAwakeningAssets.Lust`: `Clips`, `Effects` (PurpleMist, ChestPulse, SoftTrail), `Audio`.
- `StarterGui.GachaScreen`: `AwakeningFade` dan `Content.Awakening` (Caption, CaptionShade, Title + `TouchScale`).
- `Workspace.RoleBoard.Awakening`: marker `Stage` dan `Cameras`.

**Backup:** `ServerStorage.ScriptBackups.2026-12-10_BeforeLustAwakening`, `_BeforeAwakeningGacha`,
`_BeforeLivelierClips`, `_RemovedLustWhisper`.

## 13. Tes yang selesai

- Trigger asli lewat server: x10 berisi Lust baru dan duplikat menghasilkan 1 sinematik. Lust dimiliki tapi
  tidak di-equip, koin terpotong sekali.
- Pull berikutnya dengan Lust duplikat dan Gluttony: tanpa sinematik.
- Hasil palsu: duplikat Lust dan Wrath baru tanpa sinematik; x10 sekali.
- Respawn saat jalan, hug, dan possession: bersih. Satu sisa frame hitam tak terlihat ditemukan dan sudah
  diperbaiki.
- LEAVE setelah sinematik, buka lagi, lalu pull: normal.
- Isolasi dari sisi server: tidak ada folder, Lust asli utuh, karakter tidak tersembunyi.
- HP (simulator iPhone 7): tidak ada yang keluar layar. Teks awalnya terlalu kecil (6–8 px), sudah diperbaiki
  menjadi 11–13 px.
- Semua tombol preview: klip, R6 dummy, loop, speed, kamera, stop.
- Timing semua suara.
- Kecocokan hug diukur dengan angka.
- Tidak ada error di console.

## 14. Tes yang belum selesai

- Dua klien sungguhan (pemain B melihat lobby normal). Baru dicek dari sisi server; uji multi-klien tidak bisa
  dijalankan lewat MCP.
- Input gamepad (baru dicek di kode).
- Visual lewat screenshot: viewport 3D Studio terekam hitam, jadi tampilan adegan belum pernah dilihat. Mohon
  ditonton di Play dengan panel preview.
- Suara didengarkan langsung.
- ID animasi yang sudah dipublish, dan sinematik di server live.
- Avatar R6 asli dan avatar berukuran ekstrem. R6 baru diuji dengan dummy.

## 15. Versi yang disimpan

- **Lobby v380** (Team Create, tersimpan, **belum dipublish**).
- Riwayat: v365 (Fase 1), v368 (Fase 2), v372 (Fase 3), v373 (bisikan dihapus), v376 (Fase 4 + panel preview),
  v378 (klip lebih hidup), v379 (efek suara), v380 (Fase 5: perbaikan fade + skala HP).
