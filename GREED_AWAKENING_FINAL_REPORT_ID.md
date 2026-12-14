# Laporan Akhir: CLASS AWAKENING — GREED: THE DEAL

Lobby "Mechanic [ANOMALY]" (place 111351856377896). Versi tersimpan: **v420**, belum dipublish (publish hanya oleh
owner). Detail teknis lengkap ada di [GREED_AWAKENING_HANDOFF.md](GREED_AWAKENING_HANDOFF.md), brief dan audit Fase 0
di [GREED_AWAKENING_BRIEF.md](GREED_AWAKENING_BRIEF.md). Sistemnya sama dengan Lust, Wrath dan Pride:
[LUST_AWAKENING_FINAL_REPORT_ID.md](LUST_AWAKENING_FINAL_REPORT_ID.md),
[WRATH_AWAKENING_FINAL_REPORT_ID.md](WRATH_AWAKENING_FINAL_REPORT_ID.md),
[PRIDE_AWAKENING_FINAL_REPORT_ID.md](PRIDE_AWAKENING_FINAL_REPORT_ID.md).

## 1. Cara sinematik dimulai

- **Syarat:** hasil gacha dari server harus `Kind == "Role"`, `Id == "Regular"` (Greed), dan `New == true`.
- **Urutan:** sama seperti Sin lain. Token mendarat, reveal selesai, state gacha masuk ke `Awakening`, UI bergeser
  keluar, layar hitam, lalu `ClassAwakening.Play` mengambil alih kamera lewat `GachaCounter`.
- **Sifat:** lokal dan visual saja. Server sudah memberi dan menyimpan Greed sebelum hasil dikirim. Sinematik tidak
  memberi apa pun dan tidak meng-equip.

## 2. Alur adegan (sekitar 16,4 detik)

| Waktu | Kejadian |
| --- | --- |
| 0 | Pad masuk (1,6 detik), layar hitam |
| ±0,6 | Fade-in di kamera `Pitch` (shot dekat Greed di bangku). Salinan Greed duduk dengan idle yang sinkron dengan aslinya. Proxy pemain berdiri waspada (`PlayerDealWait`) |
| ±1,0 | Greed bangkit (`GreedAwakeningRise`): ketukan jari berhenti, kepala naik dengan miring, tangan kiri ke kantong uang. Kamera diam |
| 2,5 | `Flip`: bunyi "ting", koin emas dilempar dari tangan kiri, berputar 3 kali di udara |
| 2,9 | `Catch`: bunyi denting, koin ditangkap tangan kanan |
| 3,4 | Bunyi kain (`Rustle`), kamera pelan ke `Rise` (1,6 detik), Greed bergeser ke `StandMark` |
| ±4,4 | Jalan santai tiga langkah ke arah pemain (`GreedSwaggerWalk`). Kamera tetap diam di `Rise` |
| 5,8 | `GreedDeal`, kamera pelan ke `Deal` (1,4 detik). `Offer`: Greed mengulurkan tangan, proxy ganti ke `PlayerHandshake` |
| 7,4 | `Grip`: bunyi jabat tangan dan detak jantung, dua kali goyang tangan |
| ±8,7 | Satu dari tiga kalimat muncul sebagai caption: "Pleasure doing business." / "Keep the change." / "Don't spend it all in one place." |
| 9,2 | `Release`: Greed melepas tangan, koin tertinggal di tangan kanan pemain, denting pelan, kamera ke `Transfer` |
| 9,6 | `GreedCoinFade`: hormat dua jari dari alis, mundur selangkah, nyengir. Tumpahan emas dari lengan dan kaki, lalu badan, lalu kepala paling akhir. Jejak emas dari koin masuk ke dada pemain |
| ±11,8 | Denyut emas di dada pemain, detak jantung berhenti. Pemain mengepal tangan, lalu berdiri santai (`PlayerGreedReaction` → `PlayerGreedIdle`), kilau emas di kepalan |
| 12,9 | Judul: LEGENDARY CLASS ACQUIRED · **GREED** (emas D9A93A) · THE REGULAR · EVERYTHING HAS A PRICE. |
| 16,4 | Fade hitam, cleanup, kembali ke shot Reveal gacha, lalu summary normal |

Tidak ada suara vokal (sesuai keputusan owner).

## 3. Panggung dan kamera

- Folder baru `Workspace.RoleBoard.Awakening.Greed`:
  - `Stage`: GreedStart, StandMark, DealMark, PlayerMark;
  - `Cameras`: Establish, Pitch, Rise, Approach, Deal, Transfer, Final (Establish dan Approach sekarang tidak dipakai);
  - semua marker tak terlihat, tanpa collision.
- Panggung Lust, Wrath dan Pride tidak diubah.
- `DealMark` punya atribut `ReferenceScale` 1,159, jadi titik jabat tangan ikut membesar dan mengecil sesuai ukuran
  pemain (aturan yang sama dengan Sin lain).
- Bangku: Pride 4 stud di utara Greed, Gluttony 3,4 stud di selatan. `StandMark` digeser 0,52 menjauhi Gluttony.

### Kamera dibuat lebih tenang (setelah masukan owner)

Owner merasa pusing melihat kamera versi pertama. Penyebabnya:

- zoom masuk lalu langsung keluar lagi (FOV 50 → 36 → 48 dalam 2 detik);
- kamera jalan berayun ke sisi seberang (96°), lalu kamera jabat tangan berayun balik (118° dalam 1 detik);
- empat gerakan berturut-turut sementara Greed juga sedang berjalan;
- shot `Pitch` lama juga terhalang avatar pemain sendiri (topi besar menutupi setengah layar).

Perbaikan: adegan dibuka langsung di shot `Pitch` yang baru (Greed di tengah, Pride di kiri, Gluttony di kanan,
pemain di luar frame). Kamera diam saat koin dilempar dan saat Greed berjalan. Gerakan sisanya lebih lambat.

| | Sebelum | Sesudah (diukur di Play) |
| --- | --- | --- |
| Jumlah gerakan kamera | 6 | 4 |
| Total putaran | 377° | 139° |
| Putaran tercepat | 186°/detik | 60°/detik |
| Total perubahan zoom | 41 | 21 |

Owner sudah menonton ulang: **sudah enak**.

## 4. Klip animasi

12 KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Greed.Clips`, dibuat dari tabel pose
(`ServerStorage.ClassAwakeningAuthoring`: `GreedClipSpec`, `GreedReactionSpec`, `ReactionRig`, `BuildGreedClips`).

- **Greed:** `GreedAwakeningRise`, `GreedSwaggerWalk`, `GreedDeal`, `GreedCoinFade`.
- **Pemain (R15 dan R6):** `PlayerDealWait`, `PlayerHandshake`, `PlayerGreedReaction`, `PlayerGreedIdle`.

Keputusan dari hasil pengukuran:

- **Tidak bertumpu di lutut:** saat duduk tangan lurus R6 berhenti ±0,5 di atas paha, jadi ia bangkit dengan tangan
  ke depan untuk keseimbangan.
- **Tidak menarik kalung:** lengan lurus berhenti 0,43 di depan dadanya sendiri. Diganti putaran bahu dan miring
  leher.
- **Tidak jabat dua tangan:** tangan kirinya kurang 0,52. Diganti tunjuk tangan kiri ke pemain ("deal").
- **Lengan pemain saat jabat tangan:** perlu lengan atas diputar ke dalam 66° dengan siku menekuk ±60°.
  `GreedReactionSpec` mengatur lengan kanan secara langsung untuk R15 dan R6.
- **Lengan Greed di bangku:** dua key pertama memakai lengan showcase aslinya supaya lengan kanannya tidak menembus
  lengan Pride.

Kecocokan diukur tiap 0,05 detik dengan klip Greed dan reaksi pemain diputar bersamaan:

| Pemain | Jarak tangan saat jabat (rata-rata) | Lengan Greed di pemain | Bagian lain Greed di pemain | Pemain di Greed | Wajah ke wajah (min) | Tumpang tindih saat lenyap |
| --- | --- | --- | --- | --- | --- | --- |
| Avatar R15 owner | 0,45 | 4 % | 0 % | 2 % | 2,92 | 0 % |
| R15 default | 0,10 | 4 % | 0 % | 1 % | 2,63 | 0 % |
| R6 default | 0,09 | 4 % | 0 % | 0 % | 2,42 | 0 % |

Angka tumpang tindih diukur dari kotak part, jadi lebih besar dari mesh aslinya. Jarak 0,45 di avatar owner ke arah
samping karena proporsi lengan, tapi titik genggamnya masih di dalam kepalan Greed. Frame pertama sama persis dengan
pose bangku. Tidak ada T-pose atau lompatan pose. Kecepatan sendi tertinggi 432°/detik (hormat dua jari, memang
cepat).

## 5. Efek, koin dan suara

- **Efek** (`Greed.Effects`):
  - `GoldSpill`: kabut emas + percikan emas jatuh;
  - `ChestPulse`: denyut emas;
  - `Glint`: kilau emas;
  - `CoinTrail`: jejak putih hangat ke emas;
  - `Coin`: koin buatan sendiri (silinder Metal emas), tanpa collision.
- **Koin:** dibuat lokal di holder, terbang dari tangan kiri ke kanan, ditempel ke tangan kanan Greed, lalu pindah ke
  tangan kanan pemain saat `Release`. Cleanup selalu menghapusnya.
- **Suara** (`Greed.Audio`):
  - 2 SFX baru dari library berlisensi, keduanya lolos gate keamanan aset sebagai **STATIC ASSET** (lihat
    ASSET_SECURITY_REPORT.md):
    - `Shake`: 9114771586 "Handshakes 2 (SFX)";
    - `Spill`: 9113849583 "Coin Throws 2 (SFX)";
  - disalin dari Pride: `Pad` (diperlambat), `Glint`, `Flip` (Glint Pride dengan pitch naik), `Catch` (Crown
    Pride), `Step`, `Rustle`, `Wisp`, `Beat`, `Pulse`, `Title`.

## 6. Perubahan pada sistem bersama

- `ClassAwakeningConfig`: entri baru `CLASSES.Regular` (semua timing, suara, skala, kamera, koin).
- `LobbyClient.ClassAwakening`:
  - `glassBurst` mengambil template dari `Entry.Burst` (Greed memakai `GoldSpill`, Pride tetap `GlassBurst`);
  - helper baru: `gripOf`, `handOf`, `makeCoin`, `coinTo`, `coinFlip`, `coinTrail`, `coinAway`, `fistGlint`;
  - `Sequences.TheDeal` dan preview Greed (`PreviewSets`);
  - shot `Pitch` dan `Approach` hanya dipakai kalau ada di config (Greed sekarang tidak memakai keduanya).
- `AwakeningPreviewConfig`: baris panel Greed.
- `LobbyClient.GachaScreen`: tidak berubah.

## 7. Batch dengan beberapa class baru

- Tidak ada kode gacha yang berubah. Greed memakai sistem batch dari Wrath.
- Semua class baru yang punya adegan diputar, **yang paling langka dulu**, lalu menurut urutan di batch. Greed, Pride
  dan Wrath sama-sama Legendary, jadi diputar sesuai urutan batch. Lust (Epic) diputar setelahnya.
- Layar tetap hitam penuh saat berganti adegan. Summary tetap mengikuti urutan server.
- Batch Lust + Wrath + Greed berjalan ±43 detik sebelum summary. Kalau keempat Sin baru sekaligus, ±60 detik. Ini
  jarang sekali.

## 8. Bug yang ditemukan dan diperbaiki

- **Lengan pemain R15 menembus badan saat jabat tangan.** Ditambah putaran lengan atas khusus dan `DealMark` digeser
  mundur 0,22.
- **Lengan kanan Greed menabrak lengan Pride (11 %).** Dua key pertama memakai lengan showcase; sekarang 0 % setelah
  0,75 detik.
- **Gerak sendi terlalu cepat (sampai 713°/detik).** Key disebar; puncak sekarang 280–432°/detik.
- **Kamera bikin pusing** (lihat bagian 3). Diperbaiki dan sudah dicek owner.
- **Shot pembuka terhalang avatar pemain.** Marker `Pitch` dipindah.

## 9. Panel preview (khusus Studio)

Baris baru di panel "AWAKENING PREVIEW":

- PULL x1 NEW GREED;
- PULL x10 NEW GREED di #6;
- PULL x1 DUPLICATE GREED;
- x10 NEW GREED #2 + PRIDE #7;
- x10 NEW LUST #1 + WRATH #4 + GREED #8;
- NEW GLUTTONY (tanpa adegan), menggantikan baris NEW GREED lama;
- GREED CLIPS dan GREED PLAYER CLIPS (R15/R6).

## 10. Aset animasi dan statusnya

**Status: BELUM DIPUBLISH.**
- Di Studio klip diputar lewat `KeyframeSequenceProvider`.
- Di game live, selama ID masih 0, sinematik Greed **dilewati** (`CanPlay("Regular")`) dan gacha tampil normal.
- Owner harus: klik kanan tiap KeyframeSequence di `ReplicatedStorage.ClassAwakeningAssets.Greed.Clips` → Save to
  Roblox (grup Jothem Studio), lalu kirim 12 ID untuk `ClassAwakeningConfig.CLASSES.Regular.Animations`.
- 13 klip Pride, 12 klip Wrath dan 12 klip Lust juga masih menunggu dipublish.

## 11. Tes yang selesai

- **Pull asli lewat server** (koin admin, x10): batch pertama langsung dapat Greed baru di #2. Adegan asli diputar
  (16,4 detik), lalu summary dengan GREED / NEW. Server: `ClassOwned_Regular` true, `Class` tetap kosong (tidak
  di-equip). Batch tanpa Sin baru dan pull x1 asli: tanpa adegan.
- **Hasil palsu dari panel:** x1 Greed baru (semua cue berurutan), x10 Greed di #6 (satu adegan), Greed duplikat dan
  Gluttony baru (tanpa adegan), Greed + Pride (Greed lalu Pride, ganti adegan di layar hitam penuh, koin sudah hilang
  sebelum Pride mulai), Lust + Wrath + Greed (Wrath → Greed → Lust, summary sesuai urutan batch).
- **Regresi:** Lust 13,7 detik, Wrath 12,7 detik, Pride 17,3 detik, sama seperti sebelumnya.
- **Respawn** sebelum koin dilempar, saat koin di udara, saat berjalan, saat jabat tangan, saat lenyap, saat judul, dan
  di tengah rangkaian batch: semuanya bersih (kamera, HUD, ambience 0,100, Greed asli + tag, 0 koin, tanpa sisa efek,
  tanpa detak jantung tertinggal). Di rangkaian batch, adegan berikutnya tidak dimulai.
- **LEAVE** setelah adegan: normal (karakter terlihat, walk speed 16, HUD menyala).
- **Isolasi dari server:** tidak ada folder adegan di server, Greed asli di tempatnya.
- **Teks di HP:** dibandingkan dengan teks Pride di overlay yang sama (Pride sudah muat di simulator iPhone 7).
  Kalimat terpanjang Greed 203 px vs Pride 210 px, baris judul 160 px vs 184 px. Jadi muat.
- **Semua preview:** klip Greed, reaksi pemain R15 dan R6 dummy, Partner OFF, kamera Front, mode loop (selalu satu
  koin). Preview Lust, Wrath dan Pride masih jalan.
- **Console:** tidak ada error dari kode sinematik.

## 12. Tes yang belum selesai

- Server live dengan pemain lain yang menonton (seharusnya mereka tidak melihat apa pun karena semuanya lokal).
- Pemain R6 asli (baru diuji dengan dummy).
- HP sungguhan dan simulator khusus Greed (baru dibandingkan dengan Pride).
- Suara didengar langsung.
- ID animasi yang sudah dipublish.

## 13. Hal yang perlu diperhatikan saat menonton

- **Durasi 16,4 detik**, lebih panjang dari Lust (13,7) dan Wrath (12,7), sedikit lebih pendek dari Pride (17,3).
  Bisa dipersingkat lewat config: `WalkAt`, `DealHold`, `PushAt`.
- **Koin di tangan:** ditempel di grip attachment, posisi datar. Di beberapa avatar mungkin terlihat dari samping.
- **Hormat dua jari:** lengan lurus R6 berhenti ±0,12 dari alis, jadi terlihat seperti hormat dari samping kepala.
- **Saat koin berpindah:** kamera menghadap pemain, jadi kepala Greed di pinggir frame saat ia mulai lenyap.
- **Panel preview (Studio saja):** setelah satu klip, kamera tetap Scriptable. Klip Pride juga begitu, jadi ini
  sudah ada sebelumnya.

## 14. Versi dan backup

- **Lobby v420** (Team Create, tersimpan, **belum dipublish**).
- Riwayat: v410 (Fase 1), v414 (Fase 2), v416–v417 (Fase 3), v418 (Fase 4), v420 (kamera lebih tenang). Fase 5 tidak
  mengubah apa pun.
- Backup: `ServerStorage.ScriptBackups.2026-12-14_BeforeGreedAwakening`, `2026-12-14_BeforeGreedGacha` dan
  `2026-12-14_BeforeGreedCamera`.
