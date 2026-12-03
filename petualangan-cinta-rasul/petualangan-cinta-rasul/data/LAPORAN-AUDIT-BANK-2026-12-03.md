# Laporan audit bank soal — Petualangan Cinta Rasul
Tanggal: 3 Des 2026. Sumber: bank di `main` sampai commit 2 Des 2026 14:54 UTC.
Cakupan: TTS, Berburu Kata, dan Matching (+ Bonus), Adik dan Kakak, Wilayah 1–3.

## 1. Hasil pembuatan ulang
- Generator dijalankan ulang dari bank terbaru: **12 papan (6 TTS + 6 Berburu Kata), 0 masalah validasi** (tidak ada huruf konflik, kata liar, atau kisi terputus; setiap kata Berburu Kata muncul tepat sekali di 8 arah).
- Ke-12 papan sudah dimainkan sampai selesai di dalam game (Chromium ponsel): semua lolos, tanpa error JS.
- TTS W1 kini ikut dihasilkan dari bank (sebelumnya dari prototipe Pilot 01/02).
- Perubahan jawaban yang terserap: HINDUN, MUHAJIRIN, ABUBAKAR, UTSMAN; MIMBAR, KABAH, HAJARASWAD, ABUTHALIB, ABDULMUTHTHALIB, HASYIM.
- Ukuran kisi BK W2 Kakak dinaikkan ke **15×15** karena ABDULMUTHTHALIB 15 huruf (bank menyarankan 13×13 atau 14×14, tidak muat).

## 2. Temuan yang perlu keputusan Anda
| # | Lokasi | Masalah | Usulan |
|---|---|---|---|
| 1 | BK W2 Kakak, W2-BK-K03 HASYIM | Petunjuk memuat "Bani Hasyim"; jawaban terbaca di petunjuk. | Mis. "Leluhur Rasulullah ﷺ yang namanya dipakai untuk menamai klan beliau." |
| 2 | BK W1 Kakak, W1-BK-K9 FATH | Petunjuk memuat "tahun al-Fath"; jawaban terbaca. | Hapus "al-Fath", mis. "…pada tahun penaklukan itu." |
| 3 | TTS W2 Kakak, W2-K6 SAUDAH | Petunjuk "dinikahi setelah Khadijah" tidak spesifik (semua istri Nabi ﷺ selain Khadijah dinikahi setelahnya) dan bertentangan dengan catatan bank yang menyatakan klaim kronologi sudah dihapus. | Ganti dengan fakta dari Sahih al-Bukhari 5237 (isi hadis perlu Anda cocokkan lebih dulu). |
| 4 | TTS W3 Adik, W3-A5 UHUD | "Nama gunung yang dikenal dalam peristiwa perang" terlalu umum. | Tambah ciri, mis. letak atau waktu perang. |
| 5 | Bonus Adik/Kakak, Syaikh as-Sa'di | Petunjuk menyebut "Tafsir as-Sa'di"; nama terbaca di kisahnya. Petunjuk al-Albani menyebut "Albania". | Rumuskan ulang tanpa nama kitab atau negara yang mirip nama. |
| 6 | BK, kata saling membocorkan (rendah) | ASMA ada di petunjuk SABUK (W1 Adik); KABAH di petunjuk HAJARASWAD (W1 Kakak); ZAYD di petunjuk USAMAH dan ABUTHALIB di petunjuk AQIL (W2 Kakak). | Opsional; boleh dibiarkan bila memang dimaksudkan saling terkait. |
| 7 | TTS W2 Kakak MARIAH | Petunjuk menyebut Ibrahim, yang jadi jawaban TTS W2 Adik. | Opsional. |
| 8 | Kisi besar di ponsel | BK Kakak: W1 12×12, W2 15×15, W3 18×18; sel 30 px sehingga papan harus digulir. | Putuskan zoom atau gulir (butir lama 5.7). |

## 3. Ejaan yang belum seragam (jumlah kemunculan di seluruh teks)
- Abu Bakr (18) / Abu Bakar (3) / kunci ABUBAKAR.
- Thalib (24) / Talib (2); Talhah (3) / Thalhah (2).
- Shahabat (31) / Sahabat (13).
- Ka'bah (8) / kunci KABAH; Thaur (3) / kunci TSUR; Ja'far (4) / kunci JAFAR; Mus'ab (2) / MUSAB.
- Abu Dharr (1) / Abu Dzarr (2) / kunci ABUDHARR; Mu'adh / Mu'adz.
- Zainab (3) / Zaynab (1); Umm / Ummu; "bint" dan "binti" bercampur di bank.
- Sa'ad (tabel bank Matching W3) / Sa'd (penjelasan dan data game).
- Catatan: perbedaan antara kunci (huruf kapital tanpa tanda) dan teks biasa memang wajar; yang perlu disamakan adalah ejaan di dalam teks.

## 4. Matching (Pasangkan Tokoh dan Kisahnya)
- Data game disinkronkan dengan bank terbaru. Kisah yang masih memuat nama tokoh dibersihkan menjadi "Sahabat ini" (Bilal, Abu Bakr, Dihyah, Ali, Jarir, Hafsah, Ukkasyah, Abu Hurairah, Hudzaifah; "bersama saudaranya" pada Husain).
- Pemeriksaan otomatis: tidak ada lagi nama tokoh di dalam kisahnya, kecuali butir 5 di atas. Tidak ada nama ganda dalam satu paket. Jumlah pasangan: 5 / 8 per wilayah; Bonus Adik 5, Bonus Kakak 7.
- Bank Matching W3 (commit 14:54) cocok dengan data game.

## 5. Yang TIDAK saya periksa
- Kebenaran nomor hadis dan ayat, serta isi riwayat di sunnah.com/quran.com. Pemeriksaan di atas hanya konsistensi internal, kebocoran jawaban, panjang, ejaan, dan keunikan. Butir 3 (Bukhari 5237) perlu dicocokkan dengan teks aslinya.
- Penilaian derajat hadis dan keabsahan rujukan sirah (Ibn Hisham, Ibn Hajar, dsb.).
- Kalimat penjelasan yang berisi catatan untuk penyusun (mis. "Jangan menambahkan…", "Penjelasan untuk anak tidak perlu…") tidak ditampilkan ke pemain; sengaja dihapus dari data game, tetap ada di bank.

## 6. Catatan kecil di bank
- Judul draf masih bercampur versi (1.1, 1.2) dan status "dikunci v1.0".
- BK W2 Kakak: bagian E bank menyebut kisi 13×13/14×14 padahal kata terpanjang 15 huruf.

## 7. Pembaruan 3 Des 2026: ejaan diseragamkan (atas permintaan pengguna)
Diterapkan pada data game, `alat/bank_data.py`, dan teks tampilan game: Abu Bakr → **Abu Bakar** (18 tempat), Shahabat/shahabat → **Sahabat/sahabat** (+ Shahabiyah/Sahabiah → Sahabiyah), Talib → **Thalib**, bint → **binti**.
Termasuk nama wilayah di tampilan: "Taman Para Shahabat" kini "Taman Para Sahabat" (desain Canva perlu disesuaikan bila memakai nama lama).
**File bank `.md` di repo belum diubah**; ejaan lama masih ada di sana dan akan menimpa data bila generator kelak disinkronkan ulang dari bank.
Belum diseragamkan (tidak diminta): Talhah/Thalhah (pembeda Abu Talhah dan Thalhah bin Ubaidillah, sebaiknya dipertahankan), Zaynab/Zainab, Umm/Ummu, Abu Dharr/Dzarr, Mu'adh/Mu'adz.

## 8. Pembaruan 3 Des 2026 (sore): tiga redaksi, misi khusus, kisi
**Tiga redaksi bermasalah kini diterapkan di data game** (di `bank_data.py`). File bank `.md` di repo belum berubah; mohon samakan:
- BK W2 Kakak, HASYIM: "Leluhur Rasulullah ﷺ yang namanya dipakai untuk menamai klan beliau."
- BK W1 Kakak, FATH: "Kata yang berarti pembukaan/penaklukan; digunakan untuk menyebut peristiwa masuknya kaum Muslimin ke Makkah pada tahun penaklukan itu."
- TTS W2 Kakak, SAUDAH: "Istri Rasulullah ﷺ yang pada suatu malam keluar rumah untuk keperluannya, lalu dikenali oleh Umar." Isi Bukhari 5237 sudah dicocokkan dengan sunnah.com: Saudah keluar malam hari, dikenali Umar, lalu turun wahyu; Nabi ﷺ bersabda bahwa para istri diizinkan keluar untuk keperluan mereka.

**Misi Khusus Berburu Kata (baru, draf):** W2 Adik 11 Ummahatul Mukminin (kisi 12×12, ZAINAB muncul dua kali karena ada dua istri bernama Zainab); W3 Kakak sepuluh sahabat yang dikabarkan masuk surga (kisi 18×18). Asumsi desain: muncul setelah Berburu Kata wilayah itu selesai; hadiah lencana misi terpisah dari 9 bintang. Nomor hadis daftar sepuluh sahabat sudah dicek (Abu Dawud 4649, sahih menurut al-Albani; Tirmidzi 3747–3748). **Petunjuk nasab dan gelar (putri Khuwailid, al-Faruq, Dzun Nurain, panglima Qadisiyyah, wabah Amwas, dll.) saya tulis dari pengetahuan umum dan belum diverifikasi terhadap sumber; mohon diaudit.**

**Kisi besar:** diputuskan digulir; setiap papan besar kini menampilkan petunjuk "geser papan".
