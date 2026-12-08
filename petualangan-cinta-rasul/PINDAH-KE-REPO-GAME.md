# Game Petualangan Cinta Rasul sudah dipindah

Game yang bisa dimainkan tidak lagi disimpan di repo ini. Sejak 8 Desember 2026 game berada di repo tersendiri:

- **Repo game:** https://github.com/khusnajulidar/cinta-rasul-game
- **Mainkan:** https://khusnajulidar.github.io/cinta-rasul-game/

Folder `game/` di repo ini sudah dihapus (versi lama, tanpa suara dan keyboard fisik, dan masih berisi mode uji). Riwayat lengkapnya tetap ada di commit sebelum penghapusan.

## Yang tetap di repo ini
- Bank materi dan audit: `materi/`
- Desain dan eksplorasi visual: `desain/`
- Generator dan data soal: `alat/` (`bank_data.py`, `gen_all.py`, `audit_bank.py`) dan `data/`
- Aset sumber: `aset/`

## Alur memperbarui soal
1. Ubah `alat/bank_data.py` (bank materi), lalu jalankan `python3 gen_all.py out` di folder `alat/`.
2. Salin `data-tts.js`, `data-bk.js`, `data-bkx.js` hasil generator ke akar repo `cinta-rasul-game` (`data-mt.js` dari bank Matching).
3. Aturan kerja GitHub ada di `pnata-knowledge-base/05_AI_WORKING_RULES.md`.

Game baru berikutnya dibuat di repo tersendiri seperti ini, bukan di repo `pnata-digital-projects`.
