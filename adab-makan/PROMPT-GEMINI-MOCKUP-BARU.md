# PROMPT GEMINI — Aset Visual Baru "P'Nata – Yuk Belajar Adab Makan"

Dibuat: 8 Des 2026. Menggantikan pendekatan "memaksakan mockup lama" pada aktivitas 3–25. Mockup lama tetap menjadi **acuan gaya** (lampirkan saat membuat gambar), bukan gambar layar yang dipasang utuh.

## Prinsip
1. Semua gambar **tanpa teks, angka, huruf Arab, tombol, bingkai, atau UI**. Teks Arab, judul, tombol, bintang, slot, dan umpan balik dibuat HTML/CSS agar tajam dan bisa berubah.
2. Gaya mengikuti mockup 01 dan 07: Soft 3D Playful, tanah liat/vinyl halus, bulat, krem hangat.
3. Aturan visual GDD: tanpa wajah/mata/mulut/kepala, tanpa sosok manusia utuh, tanpa hewan. Yang boleh tampil: tangan anak dan sedikit lengan; Abi/Umi hanya lengan/torso tanpa kepala.
4. Pasangan/seri gambar dibuat **dalam satu kanvas** (sheet) agar kamera, piring, dan pencahayaan identik. Claude yang memotong tiap panel.
5. Orientasi tangan kanan/kiri **dipastikan Claude** pada setiap hasil; jika tertukar, ulangi prompt (jangan dibalik/mirror).

## Cara memakai
Untuk setiap gambar kirim ke Gemini dengan urutan: **(a)** lampirkan gambar acuan yang disebut, **(b)** tempel BLOK GAYA, **(c)** tempel prompt gambar, **(d)** tempel BLOK LARANGAN. Setelah gambar pertama bagus, lampirkan juga gambar itu sebagai acuan untuk gambar berikutnya agar konsisten. Unggah semua hasil ke chat Claude (nama berkas bebas; sebutkan kodenya, mis. "A06").

### BLOK GAYA (tempel di awal setiap prompt)
```
Soft 3D Playful illustration for a premium children's educational game (ages 3-4). Smooth rounded clay / vinyl-toy forms, matte soft materials, gentle studio lighting from the top-left, very soft contact shadows, clean uncluttered composition, high detail but simple shapes. Palette: warm cream background #F7F0DE, peach wood table #EBC9A0, teal #3DB8B0, soft yellow #F5C94A, soft orange #F2A65A, pastel pink #F4B7B0, light sky blue #9CCBE3. Tableware is pastel with simple stripes or polka dots. Hands are a child's small chubby hands, warm light-brown skin, clay-smooth, exactly five fingers, no fingernail detail, anatomically correct left/right. Match the attached reference images exactly in style, lighting and material.
```

### BLOK LARANGAN (tempel di akhir setiap prompt)
```
Absolutely NO text, letters, numbers, Arabic script, logos, watermarks, buttons, UI elements, frames or borders. NO faces, eyes, mouths, heads, full human bodies or silhouettes. NO animals. Not a photograph, no realistic skin texture. Do not mirror or flip hands.
```

### Kalimat tambahan untuk sheet (pasangan/seri)
```
Create ONE image containing N separate square artworks side by side [or 2x2], each on the same warm cream background, equal size, same camera angle, same lighting, same plate and food style, separated by a wide empty cream gap, no borders or labels.
```

---

## A. Latar global (acuan: mockup 01, 03, 07)

**G1 — Latar pembuka** (buat 2 versi: 16:9 dan 9:16)
```
A cozy child-height peach wood table at the lower center with a striped pastel plate, a polka-dot bowl with two handles, a small plate with broccoli, rice and a chicken piece, a plain pastel cup of milk, a spoon and a fork. Soft cream sky background with fluffy pastel pink clouds and small gold and blue stars at the edges. Keep the upper left area and the bottom center area completely empty and calm (space for a title and a button). Important decoration only near the edges, center 60% calm.
```

**G2 — Latar aktivitas umum** (16:9 dan 9:16)
```
An almost empty cream background with soft fluffy pastel clouds and tiny gold and blue stars only along the edges, gentle warm vignette, a very subtle soft floor glow at the bottom. The center 70% is completely empty and clean for game content.
```

**G3 — Latar peta misi** (16:9 dan 9:16; di 9:16 jalurnya berkelok vertikal)
```
A soft cream map background with a winding dotted path in warm brown connecting five empty spots, small leaves, tiny cutlery doodles in 3D clay style, pastel clouds and stars at the edges. The five spots are plain empty clearings (no cards, no icons, no numbers). In 16:9 the path runs left to right; in 9:16 it winds from bottom to top.
```

**G4 — Latar selesai** (16:9 dan 9:16)
```
A celebration scene on cream background: one large glossy golden 3D star in the center, soft glowing rays, small colorful clay confetti stars and rounded sparkles scattered around the edges, pastel clouds. Lower third left calm and empty for buttons.
```

## B. Ikon misi (5 gambar terpisah, 1:1, latar krem polos, objek di tengah)
Dipakai pada kartu peta; kunci dibuat CSS.
- **M1 Sebelum Makan:** striped pastel plate with a small bowl and a spoon, tidy and ready.
- **M2 Tangan Kanan:** a child's right hand holding a spoon, first-person view, hand entering from bottom right.
- **M3 Menghargai Makanan:** a neat tray with rice, vegetables and a chicken piece, a little green leaf.
- **M4 Makan dan Minum:** a plain pastel cup of milk with a little straw-less rim and a soft water drop beside a spoon.
- **M5 Setelah Makan:** clean empty plate with a neat spoon and fork, a tiny golden star above.
Tempel BLOK GAYA, "centered single icon-like object, square 1:1, generous empty cream margin", lalu BLOK LARANGAN.

## C. Adegan aktivitas (16:9)

**S1 — Meja dengan dua tangan (A5, A7, A10)** acuan: mockup 07
```
First-person view from a child seated at a low peach table: a striped plate in the center, a polka-dot bowl, a small food plate with rice, broccoli and a chicken piece, a plain pastel cup, a spoon lying on the RIGHT side of the plate. The child's two hands rest on the table edge at the bottom: the LEFT hand at bottom left and the RIGHT hand at bottom right, both relaxed, identical size and skin tone, no glow or highlight. Soft cream background with pastel clouds only at the edges. Leave the top 25% empty.
```

**S3 — Wadah makanan bersama (A9, A10)** acuan: mockup 11
```
Shared family meal from the child's point of view: a large round wooden table, one big oval shared dish in the middle containing two clearly separate foods: stir-fried vegetables on the half nearest to the child, and rice with fried chicken on the half farthest from the child, a clear visible gap between the two zones. In front, only the child's two small hands rest at the bottom edge beside a small pastel plate and spoon. Across the table, only the arms and torso of a parent in a soft teal sweater (no head, no face, cropped at the shoulders) eating from the far side. Warm cozy room background, soft blur.
```

**S6 — Alas makan kosong (A25)**
```
Top-down view of a cream and teal placemat on a peach table. On the placemat, three soft recessed dashed-outline target spots: a large round one in the center (for a plate), a medium round one at the upper right (for a cup), a long thin rounded one on the right side (for a spoon). All three spots empty. Clean margins, nothing else on the table.
```

## D. Sheet pasangan/seri (kartu pilihan, 1:1 per panel)

**A03 + A22 — 3 panel**
1. Sebelum makan: striped plate with rice, broccoli, chicken, spoon beside it, cup of milk, untouched and ready, no hands.
2. Selesai makan: same plate and spoon now clean and empty, spoon and fork placed neatly, cup empty.
3. Malam: a plain pillow and soft blanket with a crescent moon and small stars.

**A04 — 3 panel (urutan sebelum makan)**
1. Bersiap: two child hands washing under a teal faucet with soft bubbles.
2. Membaca Bismillah: two child hands holding a **blank** cream rounded card in front of a plate (the card stays empty, Arabic is added later in HTML).
3. Mulai makan: right hand holding a spoon above the plate with rice and broccoli, first-person view.

**A06 — 2 panel (kenali tangan kanan/kiri)**
First-person view of the child's own hand resting palm-down on a cream placemat, fingers pointing away from the viewer. Panel 1: RIGHT hand (thumb on the LEFT side of the hand). Panel 2: LEFT hand (thumb on the RIGHT side). Same size, pose and skin tone.

**A08 — 2 panel (makan tangan kanan)**
Same plate with rice and broccoli, first-person view. Panel 1: RIGHT hand holding a spoon, entering from the bottom right. Panel 2: LEFT hand holding the same spoon, entering from the bottom left.

**A12 — 2 panel (tidak suka makanan)**
Panel 1: a calm tidy plate where the disliked broccoli is neatly moved to the plate edge, spoon rested neatly. Panel 2: a messy plate, food scattered on the table, fork dropped, gentle (not scary) mess.

**A13 — 2 panel (porsi)**
Same plate, same foods, same camera. Panel 1: a moderate portion with space on the plate. Panel 2: an excessive mountain of food piled high, spilling over the rim.

**A14 — 2 panel (makanan sisa)**
Panel 1: a closed teal lunchbox with a tidy small amount of leftover rice stored beside it. Panel 2: an open pastel trash bin with rice and vegetables spilling over the rim.

**A16 — 2 panel (minum tangan kanan)**
First-person view. Panel 1: RIGHT hand holding a plain pastel cup of milk, entering from the bottom right. Panel 2: LEFT hand holding the same cup, entering from the bottom left.

**A17 — 2 panel (jangan bernapas ke gelas)**
Panel 1: a cup held a little away at the top edge of the frame, a soft white-blue breath swirl floating to the side OUTSIDE the cup. Panel 2: the same cup, the breath swirl flowing INTO the cup with small ripples on the milk. Hands and cup identical in both.

**A18 — 4 panel 2x2 (tegukan)**
Same hand, same cup. 1: cup raised at the top edge, milk 80%. 2: cup lowered to table level, milk 60%. 3: cup held away to the right with a breath swirl beside it, milk 60%. 4: cup raised again, milk 50%.

**A19 — 3 panel (menunggu panas)**
1: a bowl of soup with big soft steam clouds and a small teal hourglass beside it, no hands. 2: a spoon of steaming soup lifted toward the top edge with orange heat shimmer lines (gentle, not scary). 3: the same bowl without steam and with tiny sparkles (safe to eat).

**A25 — 3 panel (item meja)**
Three separate objects, each centered in its own square: a striped pastel plate, a plain pastel cup, a pastel spoon. Same style as S6.

---

## E. Yang akan dikerjakan Claude setelah gambar diterima
1. Konversi ke WebP, potong panel, periksa orientasi tangan, tajamkan ringan.
2. Pasang ke `adab-makan/assets/images/` dengan nama baku (G1, M1, A06-kanan, dst.).
3. Bangun ulang UI responsif (landscape + ponsel) memakai gambar ini; Arab/latin/arti tetap HTML.
4. Uji otomatis 25 aktivitas dengan Playwright (landscape dan 390 px).

## F. Urutan pembuatan yang disarankan
1. G1, G2 (menetapkan gaya), lalu S1.
2. A06, A08, A16 (tangan), A03/A22, A04.
3. S3, A12, A13, A14.
4. A17, A18, A19, S6, A25.
5. G3, G4, M1–M5.
