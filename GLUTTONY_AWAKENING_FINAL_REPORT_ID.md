# Laporan Akhir: CLASS AWAKENING — GLUTTONY: ONE MORE POCKET

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v435**, belum dipublish (publish hanya oleh
owner). Detail teknis ada di [GLUTTONY_AWAKENING_HANDOFF.md](GLUTTONY_AWAKENING_HANDOFF.md). Brief, audit Fase 0 dan
catatan tiap fase ada di [GLUTTONY_AWAKENING_BRIEF.md](GLUTTONY_AWAKENING_BRIEF.md). Sistemnya sama dengan Lust,
Wrath, Pride dan Greed: [GREED_AWAKENING_FINAL_REPORT_ID.md](GREED_AWAKENING_FINAL_REPORT_ID.md) dan laporan
sebelumnya.

## 1. Cara sinematik dimulai

- **Syarat:** hasil gacha dari server harus `Kind == "Role"`, `Id == "Gluttony"` dan `New == true`.
- **Urutan:** sama seperti Sin lain. Token mendarat, reveal selesai, UI bergeser keluar, layar hitam, lalu
  `ClassAwakening.Play` mengambil alih kamera.
- **Sifat:** lokal dan visual saja. Server sudah memberi dan menyimpan Gluttony sebelum hasil dikirim. Sinematik tidak
  memberi apa pun dan tidak meng-equip.

## 2. Alur adegan (sekitar 16,8 detik)

| Waktu | Kejadian |
| --- | --- |
| 0 | Pad masuk, layar hitam, potong ke kamera `Open`. Salinan Gluttony duduk di lantai bersandar ke tas besarnya, camilan di tangan |
| 1,8 | Camilan diturunkan (bunyi plastik `Notice`). Ia melihat pemain dari atas ke bawah lalu nyengir |
| 3,2 | Ia melepas tali tas (`Rustle`). Tasnya tetap tertinggal di lantai, lalu ia menepuknya |
| 3,9 | `Push`: kamera pelan ke `Rise` (1,8 detik), Gluttony bangkit ke `StandMark` |
| 5,2 | Jalan pelan bergoyang ke arah pemain. Ukurannya menyesuaikan ukuran pemain di jalan |
| 6,6 | `GluttonyPocket`, kamera pelan ke `Pouch` (1,4 detik) |
| 7,4 | `Unclip`: kantong oranye kecil dilepas dari sabuk perkakasnya sendiri. Pemain menunduk melihat sabuknya |
| 8,2 | `Clip`: kantong dipasang di sabuk pemain (bunyi gesper), detak jantung mulai |
| 8,8 | Satu dari tiga kalimat muncul sebagai caption: "Always room for one more." / "Never leave empty-handed." / "Pack heavy. You'll thank me." |
| ±9,2 dan ±9,5 | Dua tepukan di kantong |
| ±9,8 | `Release`: kamera pelan ke `Transfer` (1,5 detik). Ia mundur setengah langkah dan menepuk perutnya |
| 10,8 | **Merasuki pemain:** lengan dan kaki memudar dengan kepulan oranye, lalu badan, lalu kepala dan topi. Tasnya di lantai ikut mengepul dan hilang (`Pack`) |
| 10,9 | Esensi oranye mengalir dari badannya ke dada pemain (`Wisp`), pemain mulai bereaksi |
| 11,5 | Esensi sampai: denyut oranye di dada, detak jantung berhenti. Gluttony sudah hilang semua di 11,7 |
| 12,0 | Kamera pelan ke `Final` (1,6 detik). Pemain menepuk kantong dua kali lalu berdiri kokoh |
| 12,7 | Kilau oranye di kancing kantong |
| ±13,2 | Judul: EPIC CLASS ACQUIRED · **GLUTTONY** (oranye E8821E) · THE QUARTERMASTER · ALWAYS ROOM FOR ONE MORE. |
| 16,8 | Fade hitam, cleanup, kembali ke summary `GLUTTONY / NEW / EPIC · CLASS · NEW` |

Kantong tetap di sabuk pemain sebagai hadiahnya. Tidak ada suara vokal (aturan owner; paduan suara juga dihitung
vokal).

**Perubahan atas permintaan owner:** di versi pertama (v431) Gluttony mengecil masuk ke dalam kantong. Aturan owner:
**setiap Sin merasuki pemain**. Jadi di v433 akhirnya diganti menjadi lenyap dengan kepulan dan esensi masuk ke dada,
sama seperti Lust, Wrath, Pride dan Greed.

## 3. Panggung dan kamera

- Folder baru `Workspace.RoleBoard.Awakening.Gluttony`:
  - `Stage`: GluttonyStart, PackMark, StandMark, PocketMark, PlayerMark;
  - `Cameras`: Open, Rise, Pouch, Transfer, Final;
  - semua marker tak terlihat, tanpa collision.
- Panggung Sin lain tidak diubah.
- **Tas ditinggal:** dengan tas di punggung, Gluttony menabrak Lust (di selatan) atau bangku Greed (di utara) saat
  berdiri. Jadi ia melepas tas dulu. Tasnya tertinggal di lantai hanya di client ini, lalu ikut hilang saat ia
  merasuki pemain.
- **Posisi kantong dihitung saat adegan berjalan:** mantel pemain mengubah letak sabuk (mantel owner 1,05 di depan
  badan, badan polos 0,5). Jadi adegan melakukan raycast ke sabuk proxy pemain (R15 di `LowerTorso`, R6 di tengah
  torso − 0,75), sejajar kaki kanan. Lalu Gluttony diletakkan supaya tangannya pas di kantong.
- **Kamera tenang sejak awal** (aturan setelah Greed):
  - 4 gerakan, total 100,6°, paling cepat 41°/detik;
  - semua gerakan 1,4 detik atau lebih;
  - tanpa zoom masuk-keluar dan tanpa ayunan balik;
  - kamera diam saat ia bangkit dan saat ia berjalan.

## 4. Klip animasi

12 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips`, dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`: `GluttonyClipSpec`, `GluttonyReactionSpec`, `BuildGluttonyClips`).

- **Gluttony:** `GluttonyAwakeningRise` (3,95 detik), `GluttonyWaddleWalk` (loop 1,1 detik), `GluttonyPocket` (3,7
  detik), `GluttonyPackAway` (2,4 detik).
- **Pemain (R15 dan R6):** `PlayerPocketWait`, `PlayerPocketReaction`, `PlayerGluttonyReaction`,
  `PlayerGluttonyIdle`.

Keputusan dari hasil pengukuran:

- **Bangkit tanpa lutut:** R6 tidak punya lutut, jadi ia condong ke depan dengan dua tangan ke lantai sementara
  `glide` mengangkatnya 1,42. Kakinya berayun ke bawah setelah tubuh terangkat (titik terendah −0,02, di dalam
  lapisan salju seperti kaki semua karakter).
- **Satu tangan:** tangan kirinya kurang 0,8–1,2 untuk sampai ke kantong. Jadi tangan kanan yang memasang dan menepuk,
  dan tangan kiri bertumpu di pinggulnya. Di perutnya, tangan kiri itu menutupi kantong dari kamera.
- **Berdiri tegak:** pose condong pertama membuat topinya menabrak fedora owner. Sekarang ia berdiri tegak dengan
  lengan dihitung tepat.

Kecocokan diukur tiap 0,1 detik:

| Pemain | Tangan ke kantong (pasang / tepuk) | Tumpang tindih terburuk | Jarak kepala (min) |
| --- | --- | --- | --- |
| Avatar R15 owner | 0,04 / 0,05 | 0,18 (kotak topinya dengan kotak fedora owner) | 2,71 |
| R15 default | 0,06 / 0,06 | 0,14 | 2,16 |
| R6 dummy | 0,11 / 0,11 | 0,10 | 2,10 |

Angka tumpang tindih diukur dari kotak mesh, jadi lebih besar dari bentuk aslinya. Kaki pemain 0,01–0,04 di atas
lantai di semua klip.

## 5. Efek, kantong dan suara

- **Efek** (`Gluttony.Effects`):
  - `PackPuff`: kepulan oranye saat ia dan tasnya lenyap;
  - `PackTrail`: jejak esensi oranye ke dada;
  - `ChestPulse`: denyut oranye;
  - `Glint`: kilau di kancing kantong;
  - semuanya salinan template Greed yang diwarnai ulang.
- **Kantong** (`Pouch`): model buatan sendiri, 5 part (badan kulit, tutup, tali oranye, gesper kuningan, sabuk),
  tanpa script. Dibuat lokal, pindah dari tangan Gluttony ke sabuk pemain dalam 0,15 detik, dan dihapus saat cleanup.
- **Suara** (`Gluttony.Audio`, 12):
  - 4 SFX baru dari ProSoundEffects, semuanya lolos gate keamanan aset sebagai **STATIC ASSET** (lihat
    ASSET_SECURITY_REPORT.md):
    - `Notice`: 9117415041 "Plastic Bag Jerk Quick Yank Papery 6";
    - `Pat`: 9113819837 "Cloth Flap 17";
    - `Clip`: 9113243990 "Bag Buckle Clip 2";
    - `Pack`: 9113842150 "Cloth Whooshes Soft Whooshing Pass Bys 1";
  - salinan dari Sin lain: `Pad` (pad Greed diperlambat ke 0,8), `Rustle`, `Step` (pitch rendah), `Wisp`, `Beat`,
    `Pulse`, `Glint`, `Title`.

## 6. Perubahan pada sistem bersama

- `ClassAwakeningConfig`: entri baru `CLASSES.Gluttony` (semua timing, suara, kamera, posisi kantong, urutan
  lenyap).
- `LobbyClient.ClassAwakening`:
  - `Sequences.OneMorePocket` dan preview Gluttony (`PreviewSets`);
  - helper kantong (`pocketAt`, `makePouch`, `pouchOnPlayer`, ...), helper tas (`leavePack`, `packHome`), efek
    (`streak`, `puff`, `fadeAway`, `unfade`, `claspGlint`);
  - `play` dan `holdEnd` (klip reaksi pemain ditahan di frame terakhir, jadi tidak jatuh ke pose diam di antara
    klip);
  - `reset` sekarang juga mengembalikan kantong, tas dan transparansi untuk loop preview.
- `AwakeningPreviewConfig`: baris panel Gluttony.
- Kode gacha tidak berubah.

## 7. Batch dengan beberapa class baru

- Gluttony memakai sistem batch yang sama. Yang paling langka diputar dulu: Wrath, Pride dan Greed (Legendary)
  sebelum Gluttony. Gluttony dan Lust sama-sama Epic, jadi diputar sesuai urutan batch.
- Summary tetap mengikuti urutan server.

## 8. Bug yang ditemukan dan diperbaiki

- **Klip reaksi pemain selesai terlalu cepat**, jadi pemain jatuh ke pose diam sebelum reaksi berikutnya. Sekarang
  ditahan di frame terakhir (`holdEnd`).
- **Kantong "meloncat" dari tangan ke sabuk.** Sekarang meluncur selama 0,15 detik.
- **Tangan kiri Gluttony menutupi kantong** dari kamera `Pouch`. Sekarang di pinggulnya.
- **Adegan versi pertama 18,0 detik.** Kamera `Final` dan kilau dimajukan.
- **Error caption di preview klip** ("attempt to index nil with 'Caption'", 4 kali di console). Preview tidak punya
  overlay caption. Sekarang caption hanya jalan di adegan asli. Diperbaiki di v435.
- **Model showcase Gluttony asli sempat tertinggal dalam pose** setelah animasinya dijalankan di Edit (Fase 1). Sendi
  diganti salinan baru. Posisinya sekarang sama persis dengan sebelumnya. Sejak itu hanya salinan yang dipakai untuk
  pose.

## 9. Panel preview (khusus Studio)

Baris baru di panel "AWAKENING PREVIEW":

- PULL x1 NEW GLUTTONY;
- PULL x10 NEW GLUTTONY di #3;
- PULL x1 DUPLICATE GLUTTONY;
- x10 NEW GLUTTONY #2 + LUST #7;
- x10 NEW GLUTTONY #2 + GREED #8;
- NEW ENVY (tanpa adegan), menggantikan baris NEW GLUTTONY lama;
- GLUTTONY CLIPS dan GLUTTONY PLAYER CLIPS (R15/R6).

## 10. Aset animasi dan statusnya

**Status: BELUM DIPUBLISH.**

- Di Studio klip diputar lewat `KeyframeSequenceProvider`.
- Di game live, selama ID masih 0, sinematik Gluttony **dilewati** (`CanPlay("Gluttony")`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Gluttony.Clips` → Save to
  Roblox (grup Jothem Studio), lalu kirim 12 ID untuk `ClassAwakeningConfig.CLASSES.Gluttony.Animations`.
- Klip Lust, Wrath, Pride dan Greed juga masih menunggu dipublish.

## 11. Tes yang selesai

- **Pull asli lewat server** (koin dari panel admin, x10): batch pertama dapat Greed baru #4, Sloth baru #7 dan
  Gluttony baru #10.
  - Greed lalu Gluttony diputar berurutan (33,3 detik). Sloth belum punya adegan.
  - Server: `ClassOwned_Gluttony` true, `Class` tetap kosong (tidak di-equip).
  - Gluttony showcase asli tidak berubah.
  - Batch kedua hanya Envy, tanpa adegan.
- **Hasil palsu dari panel:**
  - x1 Gluttony baru: 16,7 detik, caption tepat waktu.
  - x10 Gluttony di #3: satu adegan, summary benar.
  - Gluttony duplikat dan Envy baru: tanpa adegan.
  - Gluttony + Lust: Gluttony lalu Lust.
  - Gluttony + Greed: Greed dulu, lalu Gluttony.
- **Semua 12 baris klip** di panel: avatar, dummy R6, Partner OFF, kamera Front. Semua selesai dan bersih.
- **Loop preview:** Gluttony dan tasnya kembali utuh setiap loop, dan kepulan dibersihkan.
- **Regresi:** Lust 13,6 detik, Wrath 12,5 detik, Pride 17,2 detik, Greed 16,3 detik. Semuanya sama seperti
  sebelumnya, warna judul benar.
- **Respawn** saat berjalan, saat caption, di tengah lenyap dan saat judul: semuanya bersih.
  - Kamera normal, gacha tertutup, HUD menyala, ambience 0,100, walk speed 16.
  - Tidak ada yang tersembunyi, tidak ada kantong, kepulan atau jejak tersisa.
  - Tidak ada detak jantung tertinggal.
- **LEAVE** setelah adegan: normal, karakter terlihat.
- **Isolasi dari server:** server tidak pernah punya folder adegan.
- **Teks di HP:** diukur di overlay asli. Seluruh layar ikut mengecil di HP, jadi perbandingannya tetap.
  - `GLUTTONY` 450 dari kotak 464 px desain: muat, tapi paling sempit dari kelima Sin.
  - `THE QUARTERMASTER` 320, baris bawah 343, dan caption terpanjang masih lebih pendek dari punya Pride.
- **Console:** tidak ada error dari kode sinematik.

## 12. Tes yang belum selesai

- **Ditonton dan didengar langsung.** Di sesi ini tampilan 3D Studio selalu hitam di screenshot (hanya UI yang
  terlihat). Jadi akhir yang baru (lenyap dan esensi) baru dicek dari data waktu dan transparansi. **Owner perlu
  menonton satu kali.**
- Server live dengan pemain lain yang menonton (seharusnya mereka tidak melihat apa pun).
- Pemain R6 asli (baru diuji dengan dummy).
- HP sungguhan dan Device Simulator.
- ID animasi yang sudah dipublish.

## 13. Hal yang perlu diperhatikan saat menonton

- **Durasi 16,8 detik**, lebih panjang dari target 13 detik (Lust 13,7, Wrath 12,6, Pride 17,1, Greed 16,4). Bagian
  bangkit dari lantai dan bagian kantong yang paling lama. Bisa dipersingkat lewat config: `Timing.PushAt`, `WalkAt`,
  `PocketHold`.
- **Judul `GLUTTONY`** hanya sisa 14 px desain. Kalau nanti font atau nama Sin lebih panjang, perkecil `TextSize`
  `Title.Stack.ClassName`.
- **Mantel atau rok yang lebar:** kantong menempel di luarnya, tapi tangan pemain bisa sedikit melayang di depan
  kantong.
- **Prompt penjaga gacha:** di akhir Fase 5 prompt E sempat tidak merespons sekali. Dicoba ulang 12 kali (respawn,
  LEAVE, pull palsu, grant admin, dan lain-lain) dan tidak terulang. Tidak ada kode game yang mematikan prompt. Jadi
  kemungkinan besar sisa dari thread tes. Tidak ada perubahan.

## 14. Versi dan backup

- **Lobby v435** (Team Create, tersimpan, **belum dipublish**).
- Riwayat:
  - v423: Fase 1;
  - v427: Fase 2;
  - v431: Fase 3, akhir masuk kantong;
  - v433: akhir diganti menjadi merasuki pemain;
  - v435: Fase 4 dan perbaikan caption preview.
- Fase 5 dan 6 tidak mengubah apa pun di place.
- Backup di `ServerStorage.ScriptBackups`:
  - `2026-12-14_BeforeGluttonyAwakening`;
  - `2026-12-14_BeforeGluttonyClips`;
  - `2026-12-14_BeforeGluttonyScene`;
  - `2026-12-14_BeforeGluttonyPossession`;
  - `2026-12-14_BeforeGluttonyGacha`.

## 16. Hadiah burger menggantikan kantong (v467, 2026-12-15)

Permintaan owner: jangan kasih kantong, kasih makanan dari Toolbox; pemain memegangnya dan menggigitnya.

- **Aset:** `Gluttony.Effects.Burger`, burger Toolbox (Hexacade, 10850988173), lolos gerbang keamanan sebagai STATIC
  ASSET (lihat ASSET_SECURITY_REPORT.md). Kandidat yang ada skripnya ditolak dan dihapus.
- **Adegan:** Gluttony mengambil burger dari pinggulnya (bunyi kertas `Notice`), mengulurkannya dan menekannya ke
  tangan kanan pemain (geser 0,25 dtk, `Rustle`), lalu menepuk perutnya sendiri dua kali. Setelah dirasuki, pemain
  melihat burger, mengangkatnya ke mulut dan menggigit (marker `Bite`, tanpa suara kunyah), lalu berdiri tegap sambil
  memegangnya di bawah judul. Kilau sekarang di roti atas. Caption ketiga: "Eat up. You'll thank me."
- **Kode:** fungsi pouch diganti `makeFood`, `heldIn`, `foodFollow` (burger tetap tegak, mengikuti tangan tiap frame),
  `foodInHand`, `foodToPlayer`, `foodStop`, `foodAway`, `foodGlint`. `pocketAt` sekarang membidik tangan pemain
  (`Pocket.Hand`, `Pocket.RootHeight`), bukan sabuk.
- **Klip:** `GluttonyPocket` dan ke-8 klip pemain dibangun ulang dengan `LiveClip` (lebih luwes). Lengan Gluttony
  terulur 70° supaya tangannya bertemu tangan pemain.
- **Tes di Play (avatar R15 kamu):** jarak tangan saat serah terima 0,33 lalu 0,17; burger 0,65 dari titik mulut saat
  gigitan; baris panel Pocket, PackAway, Reaction R15/R6, Idle R15, PocketReaction R6 jalan dan bersih; respawn saat
  memegang burger bersih; konsol bersih.
- **Belum dites:** pemain R6 asli, ukuran avatar lain, ditonton langsung di kecepatan penuh, HP.
- **Lobby v467**, backup `2026-12-15_BeforeGluttonyBurger`. Klip yang harus dipublish owner adalah versi v467.

## 15. Berikutnya

Envy, lalu Sloth. Pipeline sama, aturan kamera tenang yang sama, dan setiap Sin berakhir dengan merasuki pemain.
