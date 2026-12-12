# CHECKPOINT - P'Nata: Yuk Belajar Adab Makan

Tanggal: 2026-12-12. Repo: khusnajulidar/pnata-digital-projects, folder `adab-makan/`. Cabang `main`.

## Status
- Game web (HTML/CSS/JS biasa) untuk anak 3-4 tahun: 5 misi x 5 aktivitas = 25 aktivitas.
- Semua gambar sudah dibuat dan terpasang di `assets/images/`:
  - Latar: g1-pembuka, g2-umum, g3-peta, g4-selesai (versi `-l` landscape dan `-p` potret).
  - Ikon misi: m1 sampai m5.
  - Adegan: s1-meja (l/p), s3-wadah, s6-alas (dipakai di aktivitas 25).
  - Gambar aktivitas: a03, a04, a06, a08, a12, a13, a14, a16, a17, a18, a19, a22, a25.
- Uji otomatis `uji-otomatis-adab-makan.py` (Playwright, 25 aktivitas x 4 ukuran layar) lulus: `aktivitas=25/25 misi=5/5 galat=[] http=[] tata-letak=[]`.
- Terakhir di-push: commit `c7e97d9` (aktivitas 25 memakai alas makan).

## Keputusan penting
- Aktivitas urutan/susun (4 dan 25): seret-dan-lepas; gambar lain tetap di tempatnya saat satu dipasang. Ketuk-pilih tetap jadi cadangan.
- G1 memuat dua tangan anak di tepi bawah meja; dipakai apa adanya.
- Aktivitas 25: alas `s6-alas` sebagai papan, tiga slot transparan (piring, gelas, sendok) di atas lekukannya (CSS `.slots.mat`).
- Alur gambar: prompt Gemini di chat baru, hanya melampirkan gambar acuan gaya; lalu dipotong, dijadikan WebP 512x512, dicek kiri/kanan, dipasang, diuji, dipush.
- Commit memakai identitas `Claude <noreply@anthropic.com>`; push: `git -c push.negotiate=true push origin HEAD`.

## Belum dilakukan / batasan
- Seret-lepas belum diuji di perangkat sentuh sungguhan (baru simulasi mouse).
- Alas makan di aktivitas 25 sengaja kecil agar baki dan tombol Lanjutkan muat tanpa menggulir; di layar besar tampak mungil.
- S3 di HP landscape 360px tinggi mungkin perlu menggulir sedikit.
- Ikon M1-M5 belum ditinjau di layar saat misi terbuka (di peta, misi terkunci menampilkan gembok).
- Belum ada pengujian bersama anak/guru dan belum ada publikasi (mis. GitHub Pages).

## Langkah berikutnya (usulan)
1. Uji di HP/tablet sungguhan (seret-lepas, suara, ukuran sentuh).
2. Tinjau tampilan ikon misi setelah terbuka.
3. Publikasikan lewat GitHub Pages bila siap.
