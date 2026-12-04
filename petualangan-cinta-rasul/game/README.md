# Game Petualangan Cinta Rasul (versi web)

Buka `index.html` di peramban (atau lewat GitHub Pages). Progres tersimpan di peramban per perangkat (`pnata_cinta_rasul_v1`).

- `?buka=semua` pada alamat membuka semua wilayah untuk uji. **Hapus fitur ini di versi final.**
- Aset memakai jalur relatif: `../desain/eksplorasi-background/mockup-01-background-kandidat-d.jfif` dan `../../petualangan-huruf-hijaiyah/PNata_*.png`.

## Data
| File | Isi | Cara mengubah |
|---|---|---|
| `data-tts.js`, `data-bk.js` | TTS dan Berburu Kata | Dihasilkan oleh `alat/gen_all.py` dari `alat/bank_data.py`. Teks petunjuk (`t`/`text`) dan penjelasan boleh diedit langsung. **Mengubah jawaban harus lewat generator**, karena kisi ikut berubah. |
| `data-bkx.js` | Misi Khusus Berburu Kata (W2 Adik: 11 Ummahatul Mukminin; W3 Kakak: sepuluh sahabat yang dikabarkan masuk surga) | Dihasilkan generator dari `BKX` di `bank_data.py`. Satu kata boleh kembar (ZAINAB dua kali). |
| `data-mt.js` | Pasangkan Tokoh dan Kisahnya (+ bonus) | Teks biasa, boleh diedit langsung. `n` nama, `k` kisah, `e` penjelasan, `s` jenis sumber, `x` rujukan. |

Hati-hati dengan tanda kutip `"` di dalam teks; satu tanda yang tidak berpasangan merusak seluruh file.

## Aturan permainan yang berlaku (keputusan pengguna)
- Bintang: satu per permainan selesai; bantuan tidak memengaruhi bintang.
- TTS: 💡 membuka 1 huruf terkunci. Berburu Kata: bantuan dua tingkat. Matching: tanpa bantuan.
- Matching: ronde (Adik 3+2, Kakak 4+4; bonus 4+3 atau 3+2), nama pengecoh (Adik 1, Kakak 2 per ronde), kepingan gambar terbuka per pasangan benar, tombol nama salah memerah sebentar lalu kembali.
- Panel PENJELASAN hanya setelah jawaban benar.

## Misi Khusus (draf)
Muncul sebagai kartu tambahan setelah Berburu Kata wilayah itu selesai. Hadiahnya lencana misi, terpisah dari 9 bintang utama dan tidak membuka apa pun. Petunjuk misi disusun dari nasab/gelar yang umum dikenal dan perlu diaudit; nomor hadis daftar sepuluh sahabat (Abu Dawud 4649; Tirmidzi 3747–3748) sudah dicek.

## Papan besar di ponsel
Papan Berburu Kata Kakak (12×12, 15×15, 18×18) digulir; tiap papan besar menampilkan petunjuk "geser papan".
