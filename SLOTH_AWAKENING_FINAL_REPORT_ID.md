# Laporan Akhir: CLASS AWAKENING — SLOTH: THE LONG WATCH

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v460**, belum dipublish (publish hanya oleh
owner). Detail teknis ada di [SLOTH_AWAKENING_HANDOFF.md](SLOTH_AWAKENING_HANDOFF.md). Brief, audit Fase 0 dan catatan
tiap fase ada di [SLOTH_AWAKENING_BRIEF.md](SLOTH_AWAKENING_BRIEF.md). Sistemnya sama dengan Lust, Wrath, Pride, Greed,
Gluttony dan Envy: [ENVY_AWAKENING_FINAL_REPORT_ID.md](ENVY_AWAKENING_FINAL_REPORT_ID.md) dan laporan sebelumnya.

Sloth adalah Sin ketujuh dan terakhir. Sekarang ketujuh Sin punya sinematik awakening.

## 1. Cara sinematik dimulai

- **Syarat:** hasil gacha dari server harus `Kind == "Role"`, `Id == "NightOwl"` dan `New == true`. ID class-nya
  `NightOwl` (kunci config dan model showcase); folder aset dan panggungnya bernama `Sloth`.
- **Urutan:** sama seperti Sin lain. Token mendarat, reveal selesai, UI bergeser keluar, layar hitam, lalu
  `ClassAwakening.Play` mengambil alih kamera.
- **Sifat:** lokal dan visual saja. Server sudah memberi dan menyimpan Sloth sebelum hasil dikirim. Sinematik tidak
  memberi apa pun dan tidak meng-equip.

## 2. Alur adegan (sekitar 16,6 detik)

Waktu dihitung dari saat folder adegan muncul.

| Waktu | Kejadian |
| --- | --- |
| 0,56 | Pad masuk, layar hitam, potong ke kamera `Open`: dekat dan rendah ke Sloth yang tertidur di salju. Kepulan napas dingin |
| setelah potongan | `SlothAwakeningLook`: satu napas lagi, lalu kepalanya terangkat sangat pelan (paling cepat 71°/detik) |
| 4,23 | Kacamata goggle-nya berkilat, masih di shot dekat. Ternyata ia tidak tidur |
| 4,33–6,38 | Kamera mundur pelan ke `Watch`: pemain terlihat berdiri di depannya, dari samping |
| 5,19 | **Hampir bangun:** kedua tangannya bertumpu di salju di samping paha, ia condong ke depan dan terangkat sedikit (salju mengepul di tangan, bunyi salju pelan). Lalu ia tenggelam lagi lebih dalam dari sebelumnya, dengan kepulan napas lelah. Tidak sepadan |
| 7,95 | Tangannya naik ke samping goggle, lalu menunjuk pemain. Pemain menoleh ke belakang bahu, seolah yang dimaksud orang lain. Detak jantung mulai |
| 9,10 | Caption: "Saw you coming." atau "Don't get up." |
| ±9,8 | `SlothDrift`: kepalanya jatuh ke belakang, kembali tidur. Kamera pelan ke `Transfer`, caption hilang 0,6 detik kemudian |
| 10,69 | **Merasuki pemain tanpa berpindah tempat:** kakinya memudar dalam kabut abu-biru |
| 10,79 | **Busur:** esensinya meninggalkan badannya, naik 1,4 stud di atas titik tengah dan turun pelan ke dada pemain (1,2 detik), aliran paling lambat dari semua Sin |
| ±10,9 / 11,2 / 11,4 | Lengan, badan, lalu kepala dengan tudung dan goggle memudar dalam kabut |
| 12,00 | Busur sampai tepat saat denyut di dada. Pemain tersentak, detak jantung berhenti |
| ±12,5 | Kamera pelan ke `Final` (2,0 detik). Pemain berkedip berat (kepala terkulai, lalu tegak lagi) |
| 13,81 | Judul: RARE CLASS ACQUIRED · **SLOTH** (abu-biru 788C96) · THE NIGHT OWL · SAW YOU COMING. Pemain meregangkan kedua tangan ke atas, lalu diam dengan gaya Sloth |
| 17,18 | Fade hitam, cleanup, kembali ke summary `SLOTH / NEW / RARE · CLASS · NEW` |

Tidak ada suara vokal (aturan owner: napas, menguap, mendengkur, mendesah dan bersenandung juga dihitung vokal). Napas
dingin hanya kepulan visual. Tidak ada prop baru dan tidak ada jalan: Sloth satu-satunya Sin yang tidak pernah
meninggalkan tempatnya. Sloth asli tidak disentuh.

## 3. Panggung dan kamera

- Folder baru `Workspace.RoleBoard.Awakening.Sloth`:
  - marker `Stage.SlothStart` (tempatnya, tanpa `ReferenceScale`) dan `Stage.PlayerMark` (tepat di timur, menghadap
    dia, di salju terbuka);
  - `Cameras`: Open, Watch, Transfer, Final;
  - semua marker tak terlihat, tanpa collision.
- Panggung Sin lain tidak diubah.
- **Salinan Sloth tidak diskalakan:** kalau diperbesar ia masuk ke Envy.
- **Kamera tenang sejak awal:**
  - 3 gerakan, total 88°, satu arah saja, paling cepat 48°/detik;
  - semua gerakan 1,6 detik atau lebih;
  - tanpa zoom masuk-keluar dan tanpa ayunan balik;
  - shot berdiri sekitar 55° dari timur. Dari timur laut (45°) pemain berdiri di depan Sloth dan menutupi kepala dan
    goggle-nya. Sapuan sudut menghitung titik yang tertutup: 21 dari 216 di 45°, hanya 6–8 di 55°;
  - dicek dengan avatar owner di `PlayerMark`, di layar 16:9 dan layar HP (844 × 390).

## 4. Klip animasi

12 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips`, dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`: `SlothClipSpec`, `SlothReactionSpec`, `BuildSlothClips`).

- **Sloth:** `SlothAwakeningLook` (3,4 detik), `SlothNotToday` (2,5 detik), `SlothSeeYou` (3,0 detik), `SlothDrift`
  (2,6 detik).
- **Pemain (R15 dan R6):** `PlayerSlothWait` (loop), `PlayerSeenReaction` (menoleh), `PlayerSlothReaction` (tersentak,
  berkedip berat, meregang), `PlayerSlothIdle` (loop di bawah judul).

Keputusan dari hasil pengukuran:

- **Sloth duduk di lantai di antara Envy (2,8 stud di utara) dan ujung bangku tempat Wrath duduk (selatan).** Showcase
  aslinya sudah sedikit tumpang tindih dengan keduanya (tes kotak: −0,32 ke Envy, −0,06 ke Wrath). Bangun sungguhan,
  atau duduk tegak 16°, mendorongnya masuk ke mereka. Jadi:
  - ia duduk tegak hanya 6–8°;
  - "hampir bangun" adalah condong ke depan di atas tangannya dengan angkatan 0,13 stud. Versi pertama (tangan di
    belakang pinggul, dorong lurus ke atas) masuk −0,31 ke Wrath;
  - lengannya diam di tempat sementara badannya naik di antara keduanya.

  Semua klip sama atau lebih baik dari showcase (terburuk −0,28 ke Envy, +0,01 dari Wrath).
- **Kepala terangkat pelan:** versi pertama mencapai 171°/detik. Sekarang satu ease-in, bagian tengah yang rata dan
  satu ease-out: paling cepat 71°/detik.
- **Tunjukannya mengarah ke pemain:** versi pertama meleset 28°. Sekarang 0,5° dari titik di antara dada avatar owner
  dan dada R15 default. Pandangannya 2° dari kepala pemain.
- **Tangan ke goggle:** lengan R6 yang lurus tidak bisa menekuk ke wajah, jadi tangannya naik ke samping goggle. Dari
  kamera `Watch` terlihat seperti tangan menutup mata.
- **Pantatnya tetap di salju:** titik terendah 0,04 di semua frame. Kaki pemain −0,03 sampai 0,04 dari lantai di
  ketiga badan (avatar owner, R15 default, dummy R6).
- **Tolehan pemain terbaca:** wajah pemain berputar dari 112° menjauhi kamera `Watch` ke 29°, jadi kamera melihat
  wajahnya saat menoleh.

## 5. Efek dan suara

- **Efek** (`Sloth.Effects`, salinan template kita sendiri yang diwarnai abu-biru, plus dua emitter baru):
  - `BreathPuff`: kepulan napas dingin dari mulutnya;
  - `SnowPuff`: salju mengepul di tangannya saat hampir bangun;
  - `Glint`: kilat di goggle;
  - `SlothMist`: kabut abu-biru saat ia lenyap;
  - `SlothTrail`: busur esensi ke dada;
  - `ChestPulse`: denyut di dada.
- **Suara** (`Sloth.Audio`):
  - 1 SFX baru dari ProSoundEffects, lolos gate keamanan aset sebagai **STATIC ASSET** (lihat
    ASSET_SECURITY_REPORT.md): `Snow` 9119310193 "Snowball Hit Nylon Jacket 5" (volume 0,3, speed 0,85). Kandidat lain
    (Sand Silt 1, 9118770616) tidak dipakai dan dihapus;
  - salinan dari Sin lain: `Pad` (9125674114), `Glint` (9116223893), `Settle` (9113819837), `Point` (9113837941),
    `Dissolve` (9113842150), `Wisp` (9125647212), `Beat`, `Pulse`, `Title`.

## 6. Perubahan pada sistem bersama

- `ClassAwakeningConfig`: entri baru `CLASSES.NightOwl` (semua timing, suara, kamera, urutan lenyap, efek, tinggi
  busur).
- `LobbyClient.ClassAwakening`:
  - `Sequences.TheLongWatch` dan preview Sloth (`SlothPreviews`, `PreviewSets.TheLongWatch`);
  - helper efek (`oneShot`, `breathPuff`, `snowPress`, `goggleGlint`, `arc`) dan cue (`lookCues`, `notTodayCues`,
    `seeYouCues`, `slothReactionCues`, `driftEvents`).
  - **Tidak ada kode bersama yang diubah.** Kode Sloth hanya menambah; enam Sin lain menjalankan kode yang sama.
- `AwakeningPreviewConfig`: baris panel Sloth, dan baris "tanpa adegan" menjadi banner baru (lihat §9).
- Kode gacha tidak diubah.

## 7. Batch dengan beberapa class baru

- Sloth memakai sistem batch yang sama. Yang paling langka diputar dulu: Wrath, Pride dan Greed (Legendary), lalu Lust
  dan Gluttony (Epic), lalu Envy dan Sloth (Rare). Envy dan Sloth sama-sama Rare, jadi urutannya mengikuti urutan
  hasil.
- Summary tetap mengikuti urutan server.

## 8. Masalah yang ditemukan dan diperbaiki

- **Kamera timur laut menutupi Sloth** dengan badan pemain. Shot dipindah ke sekitar 55° dari timur.
- **Shot `Open` penuh dengan pemain.** Kamera dipindah ke antara pemain dan Sloth, pemain di belakang kamera.
- **Sloth masuk ke Envy dan Wrath** saat duduk tegak dan saat hampir bangun. Diganti dengan duduk 6–8° dan condong ke
  depan di atas tangan (lihat §4).
- **Kepala terangkat terlalu cepat** (171°/detik). Sekarang 71°/detik.
- **Tunjukan meleset 28°.** Sudut dicari ulang, sekarang tepat ke pemain.
- **`SlothDrift` masuk −0,31 ke Envy.** Duduknya diturunkan.
- **Caption "Wake me if it's interesting." tidak terbaca:** hanya terlihat penuh sekitar 0,2 detik sebelum hilang.
  Dibuang. Dua caption yang tersisa muncul dalam 0,5–0,6 detik dan bertahan sekitar 1,3 detik.
- **Adegan pertama 17,7 detik.** Kamera mundur sekarang mulai tepat setelah kilat goggle, dan klip berikutnya mulai
  sedikit lebih awal. Tidak ada bagian yang dibuang.
- **Suara `Snow`** belum punya SoundGroup dan masih membawa tag dari tool insert. Keduanya diperbaiki (v459).
- **Baris panel "NEW SLOTH (NO SCENE)"** sekarang memutar adegan Sloth. Diganti dengan banner baru (lihat §9).

## 9. Panel preview (khusus Studio)

Baris baru di panel "AWAKENING PREVIEW":

- PULL x1 NEW SLOTH;
- PULL x10 NEW SLOTH di #6;
- PULL x1 DUPLICATE SLOTH;
- x10 NEW SLOTH #2 + ENVY #7 (Sloth dulu, lalu Envy);
- x10 NEW SLOTH #2 + LUST #7 (Lust dulu);
- **PULL x1 NEW BANNER (NO SCENE)**, menggantikan baris NEW SLOTH (NO SCENE) lama. Semua role di gacha sekarang Sin
  yang punya adegan, jadi baris ini memakai banner Rust baru untuk mengecek bahwa hanya class baru yang memulai adegan;
- SLOTH CLIPS dan SLOTH PLAYER CLIPS (R15/R6).

Pull Sloth memakai Envy duplikat sebagai pengisi (tidak ada di baris Sloth + Envy).

## 10. Aset animasi dan statusnya

**Status: BELUM DIPUBLISH.**

- Di Studio klip diputar lewat `KeyframeSequenceProvider`.
- Di game live, selama ID masih 0, sinematik Sloth **dilewati** (`CanPlay("NightOwl")`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Sloth.Clips` → Save to Roblox
  (grup Jothem Studio), lalu kirim 12 ID untuk `ClassAwakeningConfig.CLASSES.NightOwl.Animations`.
- Klip Lust, Wrath, Pride, Greed, Gluttony dan Envy juga masih menunggu dipublish.

## 11. Tes yang selesai

- **Hasil palsu dari panel** (lewat reveal gacha yang asli):
  - x1 Sloth baru: adegan mulai 3,0 detik setelah klik, selesai di 20,1 detik;
  - x10 Sloth di #6: adegan Sloth, summary benar;
  - Sloth duplikat: tanpa adegan;
  - Sloth + Envy: Sloth lalu Envy. Sloth + Lust: Lust lalu Sloth;
  - banner baru: tanpa adegan, kartu "RUST · NEW".
- **Semua 12 baris klip** di panel: avatar R15 dan dummy R6. Semua selesai tanpa error.
- **Loop preview:** `Drift` diputar dua kali, semua part terlihat lagi tiap loop, kabut tidak menumpuk.
- **Regresi** (holder tiap adegan): Lust 13,7 detik, Wrath 12,7 detik, Pride 17,3 detik, Greed 16,4 detik, Gluttony
  16,9 detik, Envy 16,1 detik. Semuanya sama seperti sebelumnya (selisih paling banyak 0,1 detik), judul dan warna
  benar.
- **Respawn** di 2,0, 5,2, 9,3, 11,0 dan 14,0 detik adegan Sloth (shot dekat, hampir bangun, caption, badan memudar
  dan busur di udara, judul): semuanya bersih dibanding snapshot lobi sebelum tes.
  - Kamera Custom dan mengikuti karakter baru, walk speed 16, overlay dan judul tersembunyi, ScreenGui sama seperti
    sebelumnya, dua suara ambience tetap 0,100.
  - Tidak ada part papan yang berubah (Sloth asli termasuk), tidak ada efek atau suara Sloth tersisa.
  - Setelah tiap respawn, E di penjaga gacha membuka gacha lagi (perbaikan kamera dari Fase 5 Envy tetap bekerja).
- **LEAVE** setelah adegan penuh: normal, karakter pemain terlihat penuh.
- **Isolasi dari server:** selama adegan, server tidak pernah punya folder adegan atau salinan, dan Sloth di server
  tidak berubah.
- **Teks di HP:** diukur di label asli dengan stylesheet (metodenya menghasilkan angka Envy yang sama persis).
  `SLOTH` 285 dari kotak 464 px desain, `THE NIGHT OWL` 237, `SAW YOU COMING.` 202, `RARE CLASS ACQUIRED` 225.
  Caption 195 dan 151 dari 600, masing-masing satu baris.
- **Console:** tidak ada error dari kode sinematik.

## 12. Tes yang belum selesai

- **Ditonton dan didengar langsung.** Hanya dua momen yang terlihat di layar: kabut di kakinya saat busur berangkat,
  dan frame `Transfer` setelah ia hilang. Sisanya diukur dari data. **Owner perlu menonton satu kali.**
- Apakah kilat goggle dan salju di tangan terbaca di HP, dan apakah tunjukan terbaca dari `Watch` (arahnya hampir
  sejajar dengan pandangan kamera, jadi bisa terlihat seperti "lengannya maju" saja).
- Dua pemain sungguhan di satu server (adegan hanya lokal, jadi pemain lain seharusnya tidak melihat apa pun).
- Pull asli di server yang mendapat Sloth baru (acak; hasil palsu memakai jalur reveal yang sama).
- Pemain R6 asli (baru diuji dengan dummy), HP sungguhan dan Device Simulator.
- Bunyi `Snow` belum didengar.
- ID animasi yang sudah dipublish.

## 13. Hal yang perlu diperhatikan saat menonton

- **Durasi 16,6 detik**, lebih panjang dari target 11–12 detik (Lust 13,7, Wrath 12,6, Pride 17,3, Greed 16,4,
  Gluttony 16,8, Envy 15,5). Kepala yang terangkat pelan, hampir bangun dan tunjukan masing-masing 2,5–3,4 detik.
  Bisa dipersingkat lewat config `CLASSES.NightOwl.Timing`: `WatchAt`, `SeeYouAt`, `DriftAt`, `HoldAfter`. Kepala yang
  lebih cepat butuh klip `SlothAwakeningLook` baru.
- **Tumpang tindih dengan tetangga:** lengan kanannya dengan kaki Envy dan lengan kirinya dengan lengan Wrath, sama
  seperti showcase (tidak pernah lebih buruk).

## 14. Versi dan backup

- **Lobby v460** (Team Create, tersimpan, **belum dipublish**).
- Riwayat:
  - v450: Fase 1 (panggung, kamera, config);
  - v454: Fase 2 (12 klip);
  - v458: Fase 3 (adegan);
  - v459: SoundGroup dan tag suara `Snow`;
  - v460: Fase 4 (baris panel, baris "tanpa adegan" menjadi banner baru).
- Fase 5 dan 6 tidak mengubah apa pun di place.
- Backup di `ServerStorage.ScriptBackups`:
  - `2026-12-15_BeforeSlothAwakening`;
  - `2026-12-15_BeforeSlothClips`;
  - `2026-12-15_BeforeSlothScene`;
  - `2026-12-15_BeforeSlothGacha`.

## 15. Berikutnya

Ketujuh Sin sudah punya awakening. Yang tersisa adalah tugas owner: publish klip ketujuh Sin, tonton tiap adegan satu
kali (dengan mata dan telinga, sebaiknya juga di HP), lalu publish place.
