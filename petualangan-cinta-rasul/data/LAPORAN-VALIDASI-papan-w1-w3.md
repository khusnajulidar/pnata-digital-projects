# Papan TTS & Berburu Kata — Wilayah 1–3 (draf generator, 28–29 Nov 2026)

Sumber: bank materi v1.0 di `petualangan-cinta-rasul/materi/`.
Semua keluaran di branch ini adalah draf usulan; belum ditinjau secara visual dan belum diuji di perangkat nyata.

## Isi branch
- `prototipe/tts-w1-w3.html` — TTS dengan pemilih puzzle (Pilot 01, Pilot 02, W2 dan W3 untuk Adik dan Kakak) dan panel PENJELASAN.
- `prototipe/berburu-kata-w1-w3.html` — papan Berburu Kata yang bisa dimainkan (W1, W2, W3 untuk Adik dan Kakak), panel PENJELASAN, dan tombol 💡 Bantuan dua tingkat.
- `data/tts/` — 4 puzzle TTS (W2 dan W3).
- `data/berburu-kata/` — 6 puzzle Berburu Kata (W1, W2, W3).
- `alat/` — generator kisi (`gen_all.py`) dan data bank (`bank_data.py`).
- `tts-pilot-02.html` dan berkas lama lainnya tidak diubah.

## Hasil

| Mode | Wilayah | Profil | Ukuran | Isi | Hasil validasi |
|---|---|---|---|---|---|
| TTS | 2 | Adik | 8×7 | 5 kata, 5 persilangan | lolos |
| TTS | 2 | Kakak | 10×10 | 8 kata, 8 persilangan | lolos |
| TTS | 3 | Adik | 9×5 | 5 kata, 4 persilangan | lolos |
| TTS | 3 | Kakak | 10×8 | 8 kata, 8 persilangan | lolos |
| Berburu Kata | 1 | Adik | 8×8 | 6 kata | lolos |
| Berburu Kata | 1 | Kakak | 12×12 | 10 kata | lolos |
| Berburu Kata | 2 | Adik | 9×9 | 6 kata | lolos |
| Berburu Kata | 2 | Kakak | 14×14 | 10 kata | lolos |
| Berburu Kata | 3 | Adik | 10×10 | 6 kata | lolos |
| Berburu Kata | 3 | Kakak | 18×18 | 10 kata | lolos |

Pemeriksaan TTS: huruf persilangan konsisten, tidak ada kata tak sengaja terbentuk dari huruf bersebelahan, semua sel terhubung, nomor unik, tidak ada dua kata mulai di sel yang sama, panjang jawaban sama dengan kolom "Huruf" di bank.
Pemeriksaan Berburu Kata: tiap target ada di koordinat yang tercatat dan muncul tepat satu kali di seluruh 8 arah.
Uji fungsional di Chromium (emulasi ponsel 390 px dan desktop): semua puzzle di kedua prototipe dapat diselesaikan sampai tuntas; panel penjelasan muncul setelah jawaban benar dan hilang setelah jawaban salah.

## Tombol bantuan Berburu Kata (usulan, menunggu persetujuan)
- Pemain dapat memilih satu petunjuk di daftar, lalu menekan 💡. Tanpa pilihan, bantuan menarget petunjuk pertama yang belum ditemukan.
- Tekan pertama: petunjuk menampilkan huruf awal dan jumlah huruf (label amber).
- Tekan kedua pada petunjuk yang sama: kata ditampilkan (label amber). Tekan ketiga hanya mengingatkan bahwa kata sudah dibuka.
- Setelah ditemukan, petunjuk yang dibantu berwarna hijau dengan tanda 💡; yang ditemukan tanpa bantuan tanpa tanda.
- Bantuan di-reset saat berganti puzzle. Jumlah pemakaian bantuan tidak dibatasi dan belum dikaitkan dengan bintang/nilai.
- Diuji di Chromium: alur dua tingkat, penargetan petunjuk terpilih, penanda 💡, tombol nonaktif setelah semua kata ditemukan, dan reset.

## Asumsi yang diambil (belum diputuskan di repo)
1. Arah kata Berburu Kata: Adik hanya kanan dan bawah; Kakak ditambah diagonal bawah-kanan; tidak ada kata terbalik.
2. Ukuran kisi mengikuti rencana di bank (W1 Adik 8×8, W1 Kakak 12×12, W2 Adik 9×9, W2 Kakak 14×14, W3 Adik 10×10, W3 Kakak 18×18).
3. TTS disusun potret (kolom ≤ baris) agar muat di ponsel; nomor petunjuk memakai urutan baca, satu nomor per kata.
4. Hanya paket reguler. Misi khusus (Ummahatul Mukminin, sepuluh shahabat dijanjikan Surga, ulama bonus) tidak disentuh.

## Hal yang perlu diperhatikan
- Berburu Kata W3 Kakak 18×18: sel menjadi kecil di ponsel; papan harus digeser. Seretan mouse di desktop tidak mencapai sel di luar area tampil; ketuk-ketuk tetap berfungsi. Perlu keputusan zoom/scroll atau ukuran sel minimum.
- Paket TTS W2 Kakak masih berstatus kandidat di bank (K2 HIND, K3 RAMLAH, K4 ZAINAB, K8 RUQAYYAH butuh pemeriksaan rujukan biografi). Penjelasan di JSON mempertahankan catatan kehati-hatian itu.
- Ejaan belum seragam lintas bank: `HASHIM` (Berburu Kata W2) vs `BANIHASYIM` (TTS W1); `UTHMAN` (kunci TTS W3) vs "Utsman" di penjelasan; `HUDZAIFAH`/`ZAYD`/`JAAFAR` memakai gaya berbeda dari penjelasannya. Belum diubah karena pembakuan ejaan ada di daftar audit.
- TTS W3 Adik hanya 9×5 dan TTS Adik hanya punya 2 kata menurun; layout lain bisa dibuat dengan menjalankan ulang generator dengan seed berbeda.
- Nomor hadis dan ayat pada penjelasan disalin dari bank dan belum diverifikasi independen.
- Aset latar dan ikon masih dimuat dari `raw.githubusercontent.com` sehingga belum bisa offline. Latar yang dipakai (*Colourful Desert Oasis Townscape.png*) belum tercatat di Decision Log dan belum diperiksa untuk figur makhluk hidup atau teks.
- Konflik spesifikasi: Mockup 05 menyatakan tidak ada tombol Bantuan dan keyboard 7 kolom, sedangkan prototipe TTS memakai tombol 💡 dan keyboard QWERTY.
- Layout TTS W2 dan W3 Kakak dari generator versi pertama tidak bisa direproduksi persis dari seed (urutan himpunan tidak deterministik). Generator sudah diperbaiki, tetapi file JSON di branch tetap menjadi sumber yang berlaku.
- Pada TTS W1, kunci BANIHASYIM dipakai sesuai prototipe Pilot; Bank TTS W1 masih menulis BANUHASYIM di bagian kunci.

## Keputusan yang menunggu
- Persetujuan skema tombol bantuan Berburu Kata di atas (termasuk apakah pemakaian bantuan perlu memengaruhi bintang/nilai).
- Latar: satu bahasa visual dengan variasi lanskap per wilayah (sesuai Visual Master); belum ada keputusan tertulis per jenis permainan.
- Pemadanan Mockup 05 (tombol Bantuan, layout keyboard) dengan prototipe TTS.
