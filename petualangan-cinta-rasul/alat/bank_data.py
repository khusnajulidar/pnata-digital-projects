# -*- coding: utf-8 -*-
"""Data disalin dari bank materi di repo khusnajulidar/pnata-digital-projects
(petualangan-cinta-rasul/materi/), sinkron dengan commit bank per 2 Des 2026 (14:54 UTC).
Redaksi petunjuk disalin apa adanya dari bank. Penjelasan dan rujukan diringkas tanpa
menambah klaim baru; catatan untuk penyusun (mis. 'jangan menambahkan ...') tidak ditampilkan ke pemain."""

HS, QR, SR = "Hadis sahih", "Al-Qur’an", "Sirah/biografi"

# ---------------------------------------------------------------- TTS
# (id, jawaban, panjang_menurut_bank, petunjuk, penjelasan, jenis_sumber, rujukan)
TTS = {
 ("1", "adik"): dict(
  title="Teka-Teki Silang — Jejak Rasulullah ﷺ", bank="wilayah-1-jejak-rasulullah-bank-tts-v1.0.md (bagian B)",
  items=[
  ("W1-A1","MAKKAH",6,"Di kota inilah Rasulullah ﷺ dilahirkan.",
   "Rasulullah ﷺ berasal dari Makkah. Beliau dilahirkan di kota tersebut.",SR,"Muhammad Mohar Ali, Sīrat al-Nabī and the Orientalists, bagian “Family Background, Birth and Childhood”"),
  ("W1-A2","AMINAH",6,"Nama ibu Rasulullah ﷺ.",
   "Ibu Rasulullah ﷺ bernama Aminah binti Wahb.",SR,"Muhammad Mohar Ali, Sīrat al-Nabī and the Orientalists, bagian “Family Background, Birth and Childhood”"),
  ("W1-A3","ABDULLAH",8,"Nama ayah Rasulullah ﷺ.",
   "Ayah Rasulullah ﷺ bernama Abdullah bin Abdul Muththalib.","Sirah/biografi dan nasab","Muhammad Mohar Ali, Sīrat al-Nabī and the Orientalists, bagian “Family Background, Birth and Childhood”"),
  ("W1-A4","MUHAMMAD",8,"Nama Rasulullah ﷺ yang disebut dalam Surah 47 ayat 2.",
   "Allah menyebut nama Muhammad ﷺ dalam Al-Qur’an. Salah satunya terdapat pada Surah Muhammad ayat 2.",QR,"QS. Muhammad [47]: 2"),
  ("W1-A5","YATIM",5,"Dalam Surah Ad-Duha ayat 6, Allah menyebut Nabi ﷺ pernah berada dalam keadaan … ketika kecil.",
   "Dalam Surah Ad-Duha ayat 6, Allah mengingatkan Nabi ﷺ bahwa Dia mendapatinya sebagai seorang yatim lalu memberikan perlindungan.",QR,"QS. Ad-Duha [93]: 6"),
 ]),
 ("1", "kakak"): dict(
  title="Teka-Teki Silang — Jejak Rasulullah ﷺ", bank="wilayah-1-jejak-rasulullah-bank-tts-v1.0.md (bagian C)",
  items=[
  ("W1-K1","QURAISY",7,"Rasulullah ﷺ berasal dari suku Arab yang disebut dalam hadis Sahih Muslim 2276.",
   "Rasulullah ﷺ berasal dari Quraisy. Dalam hadis sahih, beliau menjelaskan urutan pilihan nasab: Kinanah, Quraisy, Bani Hasyim, kemudian beliau dari Bani Hasyim.",HS,"Sahih Muslim no. 2276"),
  ("W1-K2","BANIHASYIM",10,"Dalam hadis Sahih Muslim 2276, Rasulullah ﷺ disebut berasal dari kabilah ini.",
   "Bani Hasyim adalah kabilah/klan dari Quraisy. Rasulullah ﷺ berasal dari Bani Hasyim.",HS,"Sahih Muslim no. 2276"),
  ("W1-K3","HIRA",4,"Di gua inilah Rasulullah ﷺ menyendiri sebelum wahyu pertama datang.",
   "Rasulullah ﷺ biasa menyendiri di Gua Hira. Di tempat itulah wahyu datang kepada beliau.",HS,"Sahih al-Bukhari no. 3, Kitab Bad’ al-Wahy"),
  ("W1-K4","JIBRIL",6,"Malaikat yang dikenal membawa wahyu Al-Qur’an kepada Nabi Muhammad ﷺ.",
   "Jibril adalah malaikat yang menyampaikan wahyu dengan izin Allah. Al-Qur’an menyebut Jibril dalam QS. Al-Baqarah ayat 97.",QR,"QS. Al-Baqarah [2]: 97"),
  ("W1-K5","KHADIJAH",8,"Istri Rasulullah ﷺ yang beliau datangi setelah menerima wahyu pertama dan yang menenangkan beliau.",
   "Setelah menerima wahyu pertama, Rasulullah ﷺ pulang kepada Khadijah radhiyallahu ‘anha. Beliau menenangkan dan menguatkan Rasulullah ﷺ.",HS,"Sahih al-Bukhari no. 3, Kitab Bad’ al-Wahy"),
  ("W1-K6","ALALAQ",6,"Nama surah yang ayat-ayat awalnya pertama kali diturunkan kepada Rasulullah ﷺ.",
   "Ayat-ayat awal Surah Al-‘Alaq, yaitu ayat 1–5, merupakan bagian dari wahyu pertama yang diterima Rasulullah ﷺ.","Al-Qur’an dan hadis sahih","QS. Al-‘Alaq [96]: 1–5; Sahih al-Bukhari no. 3"),
  ("W1-K7","MADINAH",7,"Ke kota inilah Rasulullah ﷺ berhijrah dari Makkah.",
   "Rasulullah ﷺ berhijrah dari Makkah ke Madinah. Dalam Sahih al-Bukhari, Madinah disebut sebagai tempat hijrah beliau.",HS,"Sahih al-Bukhari no. 3898; lihat juga no. 3902"),
  ("W1-K8","ALFIL",5,"Surah yang menceritakan pasukan bergajah.",
   "Surah Al-Fil mengisahkan Ashab al-Fil, yaitu pasukan bergajah. Kisah ini berkaitan dengan peristiwa yang dikenal dalam sejarah Makkah sebelum kelahiran Rasulullah ﷺ.","Al-Qur’an; konteks peristiwa dalam tafsir dan sirah","QS. Al-Fil [105]: 1–5"),
 ]),
 ("2", "adik"): dict(
  title="Teka-Teki Silang — Keluarga Rasulullah ﷺ", bank="wilayah-2-3-bank-tts-v1.0-draf.md (bagian A)",
  items=[
  ("W2-A1","FATIMAH",7,"Nama putri Rasulullah ﷺ yang disebut dalam hadis bahwa beliau adalah bagian dari diri Rasulullah ﷺ.",
   "Fatimah adalah putri Rasulullah ﷺ. Dalam hadis sahih, Rasulullah ﷺ menyatakan Fatimah bagian dari diri beliau.",HS,"Sahih al-Bukhari 3715–3716 / 3767"),
  ("W2-A2","IBRAHIM",7,"Nama putra Rasulullah ﷺ yang wafat ketika masih kecil.",
   "Ibrahim adalah putra Rasulullah ﷺ yang wafat ketika masih kecil.",HS,"Sahih al-Bukhari 6194–6195"),
  ("W2-A3","HASAN",5,"Cucu Rasulullah ﷺ yang disebut Nabi ﷺ sebagai pemimpin dan diharapkan Allah mendamaikan dua kelompok besar kaum Muslimin melalui dirinya.",
   "Al-Hasan bin Ali adalah cucu Rasulullah ﷺ melalui putri beliau, Fatimah. Rasulullah ﷺ menyebutnya sebagai pemimpin dan mengabarkan bahwa Allah akan mendamaikan dua kelompok besar kaum Muslimin melalui dirinya.",HS,"Sahih al-Bukhari 3746"),
  ("W2-A4","AISYAH",6,"Istri Rasulullah ﷺ yang merupakan putri Abu Bakar.",
   "Aisyah radhiyallahu ‘anha adalah istri Rasulullah ﷺ dan putri Abu Bakar.",HS,"Sahih al-Bukhari 3662–3663 (hubungan ayah-anak); Kitab an-Nikah dan Kitab al-Manaqib"),
  ("W2-A5","HAFSAH",6,"Istri Rasulullah ﷺ yang merupakan putri Umar bin al-Khattab.",
   "Hafsah radhiyallahu ‘anha adalah putri Umar bin al-Khattab dan kemudian menjadi istri Rasulullah ﷺ.",HS,"Sahih al-Bukhari 4005"),
 ]),
 ("2", "kakak"): dict(
  title="Teka-Teki Silang — Keluarga Rasulullah ﷺ", bank="wilayah-2-3-bank-tts-v1.0-draf.md (bagian B)",
  items=[
  ("W2-K1","MAIMUNAH",8,"Istri Rasulullah ﷺ yang dinikahi pada masa Umratul Qadha.",
   "Rasulullah ﷺ menikahi Maimunah; riwayat menyebut pernikahan itu pada masa Umratul Qadha.",HS,"Sahih al-Bukhari 4258–4259"),
  ("W2-K2","HINDUN",6,"Nama asli Ummu Salamah, salah seorang istri Rasulullah ﷺ.",
   "Nama yang masyhur dalam kitab biografi adalah Hindun binti Abi Umayyah, dikenal dengan kunyah Ummu Salamah. Ada variasi penyebutan nasab ayah pada sumber biografi, sehingga HINDUN dicatat sebagai nama yang masyhur, bukan klaim bahwa semua sumber sepakat pada seluruh rangkaian nasab.",SR,"Ibn Hajar, al-Isabah fi Tamyiz ash-Shahabah, entri Ummu Salamah/Hindun binti Abi Umayyah"),
  ("W2-K3","RAMLAH",6,"Nama asli Ummu Habibah, putri Abu Sufyan yang menjadi salah seorang istri Rasulullah ﷺ.",
   "Ramlah binti Abi Sufyan dikenal dengan kunyah Umm Habibah. Nama aslinya Ramlah dikutip dari ahli nasab Mus'ab bin Abdullah az-Zubairi. Riwayat pernikahannya di Habasyah (an-Nasa'i 3350) memiliki perbedaan penilaian derajat hadis, sehingga tidak disebut disepakati sahih atau hasan.","Biografi/nasab; hadis dengan perbedaan penilaian","Mustadrak al-Hakim 6769; Sunan an-Nasa'i 3350"),
  ("W2-K4","ZAINAB",6,"Istri Rasulullah ﷺ yang dinikahi setelah Zayd bin Haritsah menceraikannya, dalam peristiwa yang dijelaskan pada Surah Al-Ahzab ayat 37.",
   "Yang dimaksud adalah Zaynab binti Jahsh. QS. Al-Ahzab 33:37 menjelaskan peristiwa pernikahannya tetapi tidak menyebut nama Zaynab secara eksplisit; nama dan identitasnya ditetapkan melalui sirah/biografi.","Al-Qur’an (peristiwa) dan sirah/biografi (nama)","QS. Al-Ahzab [33]:37; Ibn Hajar, al-Isabah fi Tamyiz ash-Shahabah, entri Zaynab binti Jahsh"),
  ("W2-K5","JUWAYRIYAH",10,"Istri Rasulullah ﷺ yang tetap duduk berzikir di tempat salatnya setelah Subuh, lalu Rasulullah ﷺ mengajarkan kepadanya empat kalimat zikir yang sangat besar keutamaannya.",
   "Setelah salat Subuh, Rasulullah ﷺ meninggalkan Juwayriyah di tempat salatnya. Ketika kembali pada waktu duha, beliau mendapati Juwayriyah masih berzikir dan mengajarkan empat kalimat zikir yang jika ditimbang dengan zikirnya sejak pagi akan lebih berat.",HS,"Sahih Muslim 2726a"),
  ("W2-K6","SAUDAH",6,"Istri Rasulullah ﷺ yang pada suatu malam keluar rumah untuk keperluannya, lalu dikenali oleh Umar.",
   "Sahih al-Bukhari 5237 menyebut Saudah binti Zam'ah, istri Nabi ﷺ, keluar rumah pada malam hari untuk keperluannya dan dikenali oleh Umar.",HS,"Sahih al-Bukhari 5237"),
  ("W2-K7","MARIAH",6,"Nama perempuan yang menjadi ibu putra Rasulullah ﷺ, Ibrahim.",
   "Mariah al-Qibthiyyah adalah ibu Ibrahim. Menurut fatwa Lajnah Da'imah, beliau bukan istri melainkan umm walad; karena itu tidak disebut Ummul Mukminin.","Fatwa ulama","Fatwa no. 5848, Majmu‘ Fatawa al-Lajnah ad-Da’imah, jilid 18, hlm. 10"),
  ("W2-K8","RUQAYYAH",8,"Putri Rasulullah ﷺ yang menikah dengan Utsman bin Affan sebelum hijrah ke Madinah.",
   "Ruqayyah adalah putri Rasulullah ﷺ yang menikah dengan Utsman bin Affan dan berhijrah bersamanya ke Habasyah.","Sirah","Ibn Hisham, as-Sirah an-Nabawiyyah, ed. F. Wüstenfeld, jilid 1, hlm. 322–323"),
 ]),
 ("3", "adik"): dict(
  title="Teka-Teki Silang — Taman Para Sahabat", bank="wilayah-2-3-bank-tts-v1.0-draf.md (bagian C)",
  items=[
  ("W3-A1","ANSAR",5,"Sebutan bagi kaum Muslimin penduduk Madinah yang menolong kaum Muslimin yang berhijrah dari Makkah.",
   "Al-Ansar adalah kaum Muslimin Madinah yang menolong dan menyambut kaum Muhajirin.",QR,"QS. At-Tawbah [9]:100; QS. Al-Hasyr [59]:9"),
  ("W3-A2","MUHAJIRIN",9,"Sebutan bagi kaum Muslimin yang berhijrah dari Makkah ke Madinah.",
   "Al-Muhajirin adalah kaum Muslimin yang berhijrah dari Makkah demi agama mereka.",QR,"QS. Al-Hasyr [59]:8; QS. At-Tawbah [9]:100"),
  ("W3-A3","BILAL",5,"Sahabat yang diperintahkan Rasulullah ﷺ untuk mengumandangkan azan.",
   "Rasulullah ﷺ memerintahkan Bilal untuk mengumandangkan azan.",HS,"Sahih al-Bukhari 604"),
  ("W3-A4","BADR",4,"Nama tempat terjadinya peperangan besar pertama antara kaum Muslimin dan kaum Quraisy.",
   "Perang Badr adalah peristiwa besar pada masa Rasulullah ﷺ; nama Badr disebut dalam Al-Qur’an.",QR,"QS. Ali 'Imran [3]:123"),
  ("W3-A5","UHUD",4,"Nama gunung yang dikenal dalam peristiwa perang.",
   "Uhud adalah nama gunung yang terkait dengan peristiwa Perang Uhud.","Hadis sahih dan sirah","Sahih al-Bukhari 4043; kitab sirah"),
 ]),
 ("3", "kakak"): dict(
  title="Teka-Teki Silang — Taman Para Sahabat", bank="wilayah-2-3-bank-tts-v1.0-draf.md (bagian D)",
  items=[
  ("W3-K1","ABUBAKAR",8,"Sahabat yang menemani Rasulullah ﷺ ketika berada di dalam gua saat hijrah, sebagaimana disebut dalam QS. At-Tawbah ayat 40.",
   "Abu Bakar menemani Rasulullah ﷺ ketika keduanya berada di gua pada peristiwa hijrah.","Al-Qur’an dan hadis sahih","QS. At-Tawbah [9]:40; Sahih al-Bukhari 3653"),
  ("W3-K2","UMAR",4,"Sahabat yang disebut dalam hadis sahih bahwa setan akan mengambil jalan lain ketika melihatnya berjalan di suatu jalan.",
   "Dalam hadis sahih, Rasulullah ﷺ menyampaikan bahwa setan mengambil jalan lain ketika melihat Umar berjalan di suatu jalan.",HS,"Sahih al-Bukhari 3294"),
  ("W3-K3","UTSMAN",6,"Sahabat yang membuat Rasulullah ﷺ merasa malu kepadanya, sampai beliau menyebut bahwa para malaikat pun malu kepadanya.",
   "Ketika Utsman datang menemui Rasulullah ﷺ, beliau merapikan pakaiannya. Beliau menjelaskan bahwa beliau patut malu kepada orang yang para malaikat pun malu kepadanya.",HS,"Sahih Muslim 2401"),
  ("W3-K4","ALI",3,"Sahabat yang menerima panji pada Perang Khaibar dan Allah memberikan kemenangan melalui tangannya.",
   "Ali bin Abi Thalib menerima panji pada Perang Khaibar; Rasulullah ﷺ menyebut keutamaan mencintai Allah dan Rasul-Nya serta dicintai Allah dan Rasul-Nya.",HS,"Sahih al-Bukhari 4210"),
  ("W3-K5","ABUUBAIDAH",10,"Sahabat yang dipilih Rasulullah ﷺ sebagai orang paling tepercaya untuk diutus kepada penduduk Najran.",
   "Rasulullah ﷺ mengutus Abu Ubaidah bin al-Jarrah kepada penduduk Najran dan menyebutnya sebagai orang yang sangat tepercaya.","Hadis","Sunan Ibn Majah 135 (dinilai sahih oleh Darussalam); Jami‘ at-Tirmidhi 3796"),
  ("W3-K6","JARIR",5,"Sahabat yang berbaiat kepada Rasulullah ﷺ untuk menegakkan salat, menunaikan zakat, dan memberi nasihat tulus kepada setiap Muslim.",
   "Jarir bin Abdullah meriwayatkan bahwa ia berbaiat kepada Rasulullah ﷺ untuk menegakkan salat, menunaikan zakat, dan memberi nasihat yang tulus kepada setiap Muslim.",HS,"Sahih al-Bukhari 57"),
  ("W3-K7","JABIR",5,"Sahabat yang untanya sempat kelelahan dalam perjalanan; Rasulullah ﷺ menolong untanya, lalu membeli unta itu dan tetap mengembalikannya kepada pemiliknya.",
   "Dalam perjalanan bersama Rasulullah ﷺ, unta Jabir kelelahan. Rasulullah ﷺ menolongnya, membeli untanya, lalu mengembalikan unta itu kepada Jabir sekaligus membiarkan harga pembeliannya tetap menjadi miliknya.",HS,"Sahih al-Bukhari 2097"),
  ("W3-K8","SULAYK",6,"Sahabat yang datang ke masjid ketika Rasulullah ﷺ sedang berkhutbah Jumat, lalu diperintahkan salat dua rakaat.",
   "Sulayk al-Ghatafani datang ketika Rasulullah ﷺ sedang berkhutbah Jumat. Beliau memerintahkannya berdiri dan salat dua rakaat. Identitas Sulayk disebut dalam redaksi riwayat Muslim.",HS,"Sahih Muslim 875g"),
 ]),
}

# ---------------------------------------------------------------- BERBURU KATA
# (id, target, petunjuk, penjelasan, jenis_sumber, rujukan)
BK = {}
BK[("1", "adik")] = dict(
  title="Berburu Kata — Jejak Rasulullah ﷺ", bank="wilayah-1-bank-berburu-kata-v1.0-draf.md (bagian B)", size=8,
  items=[
  ("W1-BK-A1","ASMA","Putri Abu Bakar yang membantu menyiapkan bekal perjalanan hijrah.",
   "Asma binti Abu Bakar membantu menyiapkan bekal perjalanan.",HS,"Sahih al-Bukhari 3905"),
  ("W1-BK-A2","SABUK","Benda milik Asma yang disobek untuk mengikat kantong bekal perjalanan.",
   "Asma memotong sebagian ikat pinggangnya untuk mengikat mulut kantong bekal; karena peristiwa itu ia dikenal dengan gelar Dhat an-Nitaqayn.",HS,"Sahih al-Bukhari 3905"),
  ("W1-BK-A3","TSUR","Nama gunung tempat terdapat gua yang didatangi Rasulullah ﷺ dan Abu Bakar saat hijrah.",
   "Rasulullah ﷺ dan Abu Bakar tinggal di sebuah gua di gunung Thaur selama tiga malam. Ejaan target bahasa Indonesia: TSUR.",HS,"Sahih al-Bukhari 3905"),
  ("W1-BK-A4","DOMBA","Hewan yang digembalakan oleh Rasulullah ﷺ ketika muda.",
   "Rasulullah ﷺ pernah menggembalakan kambing/domba milik penduduk Makkah. Hadis menyebut ghanam (hewan ternak kambing/domba); kata target “DOMBA” adalah penyederhanaan kosakata anak.",HS,"Sahih al-Bukhari 2262"),
  ("W1-BK-A5","QUBA","Nama masjid yang dibangun Rasulullah ﷺ ketika tinggal bersama Bani Amr bin Auf setelah tiba di Madinah.",
   "Rasulullah ﷺ tinggal bersama Bani Amr bin Auf selama beberapa malam dan mendirikan masjid Quba sebelum melanjutkan perjalanan ke Madinah.",HS,"Sahih al-Bukhari 3906"),
  ("W1-BK-A6","UNTA","Hewan tunggangan yang disiapkan untuk perjalanan hijrah.",
   "Rasulullah ﷺ dan Abu Bakar menyiapkan dua unta untuk perjalanan hijrah.",HS,"Sahih al-Bukhari 3905"),
 ])
BK[("1", "kakak")] = dict(
  title="Berburu Kata — Jejak Rasulullah ﷺ", bank="wilayah-1-bank-berburu-kata-v1.0-draf.md (bagian C)", size=12,
  items=[
  ("W1-BK-K1","AMIR","Nama sahabat yang membantu perjalanan hijrah dengan membawa ternak penghasil susu ke sekitar gua.",
   "Amir bin Fuhairah membawa ternak penghasil susu ke sekitar gua pada malam hari.",HS,"Sahih al-Bukhari 3905"),
  ("W1-BK-K2","BURAQ","Nama hewan tunggangan yang digunakan Rasulullah ﷺ dalam perjalanan Isra dan Mi‘raj.",
   "Dalam hadis tentang Isra dan Mi‘raj, Rasulullah ﷺ dibawa dengan hewan tunggangan yang disebut Buraq.",HS,"Sahih al-Bukhari 3887"),
  ("W1-BK-K3","SAFA","Bukit tempat Rasulullah ﷺ menyeru kaum Quraisy secara terbuka setelah turunnya perintah memperingatkan kerabat terdekat.",
   "Ketika ayat untuk memperingatkan kerabat terdekat turun, Rasulullah ﷺ naik ke bukit Safa dan menyeru berbagai kabilah Quraisy.",HS,"Sahih al-Bukhari 4770"),
  ("W1-BK-K4","ZAMZAM","Air yang digunakan untuk membasuh dada Rasulullah ﷺ dalam peristiwa Isra.",
   "Dalam riwayat Isra, dada Rasulullah ﷺ dibasuh dengan air Zamzam.",HS,"Sahih al-Bukhari 349"),
  ("W1-BK-K5","AQABAH","Nama hari/peristiwa yang disebut Rasulullah ﷺ sebagai pengalaman yang sangat berat ketika beliau menawarkan dakwah kepada Ibn Abd Yalil bin Abd Kulal.",
   "Dalam jawaban kepada Aisyah tentang hari yang paling berat, Rasulullah ﷺ menyebut peristiwa ketika beliau menawarkan dakwah kepada Ibn Abd Yalil bin Abd Kulal dan tidak mendapat sambutan. Hadis menyebut “hari al-'Aqabah”.",HS,"Sahih al-Bukhari 3231"),
  ("W1-BK-K6","MIMBAR","Tempat yang dibuat untuk Rasulullah ﷺ berkhutbah; setelah beliau menggunakannya, batang kurma yang biasa menjadi tempat beliau berdiri menangis.",
   "Ketika Rasulullah ﷺ mulai menggunakan mimbar untuk khutbah Jumat, batang kurma yang sebelumnya beliau gunakan menangis.",HS,"Sahih al-Bukhari 3584"),
  ("W1-BK-K7","KABAH","Bangunan suci di Makkah yang pernah dibangun kembali oleh kaum Quraisy sebelum kenabian.",
   "Rasulullah ﷺ menjelaskan bahwa kaum Quraisy membangun ulang Ka'bah dan tidak mengembalikannya ke seluruh fondasi yang dibangun Nabi Ibrahim.",HS,"Sahih al-Bukhari 1583"),
  ("W1-BK-K8","HAJARASWAD","Benda yang diletakkan kembali pada tempatnya saat kaum Quraisy membangun ulang Ka'bah; Rasulullah ﷺ ikut menyelesaikan perselisihan tentangnya.",
   "Dalam riwayat sirah tentang pembangunan kembali Ka'bah, Rasulullah ﷺ menyelesaikan perselisihan antarkabilah mengenai siapa yang akan meletakkan Hajar Aswad. Ini sumber sirah, bukan hadis sahih.","Sirah","Ibn Hisham, as-Sirah an-Nabawiyyah, bagian pembangunan Ka'bah oleh Quraisy; edisi Guillaume, The Life of Muhammad, hlm. 84–87"),
  ("W1-BK-K9","FATH","Kata yang berarti pembukaan/penaklukan; digunakan untuk menyebut peristiwa masuknya kaum Muslimin ke Makkah pada tahun penaklukan itu.",
   "Hadis Sahih al-Bukhari 4280 menyebut perjalanan Rasulullah ﷺ pada tahun al-Fath, yaitu tahun pembukaan Makkah.",HS,"Sahih al-Bukhari 4280"),
  ("W1-BK-K10","TIGA","Jumlah malam Rasulullah ﷺ dan Abu Bakar tinggal di gua Thaur.",
   "Rasulullah ﷺ dan Abu Bakar tinggal di gua Thaur selama tiga malam.",HS,"Sahih al-Bukhari 3905"),
 ])
BK[("2", "adik")] = dict(
  title="Berburu Kata — Keluarga Rasulullah ﷺ", bank="wilayah-2-bank-berburu-kata-v1.0-draf.md (bagian B)", size=9,
  items=[
  ("W2-BK-A01","QASIM","Putra Rasulullah ﷺ yang menjadi asal kun-yah beliau.",
   "Al-Qasim adalah putra Rasulullah ﷺ. Keterangan nama dan anak-anak beliau termasuk pembahasan sirah/biografi.",SR,
   "Ibn Sa'd, Kitab ath-Thabaqat al-Kabir, jilid 1 bagian 1, “Account of the Children of the Apostle of Allah and Their Names”; Ibn al-Qayyim, Zad al-Ma'ad, bagian anak-anak beliau. Nomor halaman bergantung edisi."),
  ("W2-BK-A02","HAMZAH","Paman Rasulullah ﷺ yang gugur sebagai syahid dalam Perang Uhud.",
   "Hamzah bin Abdul Muththalib adalah paman Rasulullah ﷺ dan dikenal sebagai Asadullah. Kisah kesyahidannya termasuk sirah.",SR,
   "Ibn Hisham, as-Sirah an-Nabawiyyah, jilid 2, bagian Perang Uhud; Ibn Kathir, al-Bidayah wa an-Nihayah, peristiwa tahun 3 H. Nomor halaman mengikuti edisi yang dipakai."),
  ("W2-BK-A03","ABBAS","Paman Rasulullah ﷺ yang meriwayatkan hadis tentang Abu Thalib.",
   "Al-Abbas bin Abdul Muththalib adalah paman Rasulullah ﷺ. Hadis tentang pertanyaannya mengenai Abu Thalib diriwayatkan dalam Sahih al-Bukhari.",HS,"Sahih al-Bukhari 3883"),
  ("W2-BK-A04","HALIMAH","Ibu susuan Rasulullah ﷺ yang berasal dari Bani Sa'd.",
   "Halimah as-Sa'diyyah dikenal dalam kitab sirah sebagai ibu susuan Rasulullah ﷺ. Rincian kisah masa kecil beliau termasuk materi sirah, bukan hadis sahih yang otomatis mengesahkan setiap detail cerita yang beredar.",SR,
   "Ibn Hisham, as-Sirah an-Nabawiyyah, jilid 1, bagian penyusuan dan masa kecil; al-Mubarakfuri, ar-Rahiq al-Makhtum, bagian masa kecil Nabi ﷺ."),
  ("W2-BK-A05","SAFIYYAH","Bibi Rasulullah ﷺ dari jalur ayah; ia adalah putri Abdul Muththalib.",
   "Safiyyah binti Abdul Muththalib adalah bibi Rasulullah ﷺ. Jangan tertukar dengan Safiyyah binti Huyayy, salah seorang istri Rasulullah ﷺ.",SR,
   "Ibn Hajar, al-Isabah fi Tamyiz ash-Shahabah, entri Safiyyah binti Abdul Muththalib; Ibn Sa'd, ath-Thabaqat al-Kubra, biografi Safiyyah binti Abdul Muththalib."),
  ("W2-BK-A06","JAFAR","Putra Abu Thalib dan sepupu Rasulullah ﷺ; ia dikenal dengan julukan Dzul Janahain.",
   "Ja'far bin Abi Thalib adalah sepupu Rasulullah ﷺ. Kisah hijrahnya ke Habasyah termasuk sirah.",SR,
   "Ibn Hisham, as-Sirah an-Nabawiyyah, jilid 1, bagian hijrah ke Habasyah; Ibn Hajar, al-Isabah, entri Ja'far bin Abi Thalib."),
 ])
BK[("2", "kakak")] = dict(
  title="Berburu Kata — Keluarga Rasulullah ﷺ", bank="wilayah-2-bank-berburu-kata-v1.0-draf.md (bagian C)", size=15,
  items=[
  ("W2-BK-K01","ABUTHALIB","Paman yang mengasuh dan melindungi Rasulullah ﷺ setelah kakek beliau wafat.",
   "Abu Thalib adalah paman Rasulullah ﷺ. Sahih al-Bukhari menyebut perlindungannya kepada Rasulullah ﷺ; hadis juga menjelaskan bahwa ia wafat tidak di atas Islam.","Hadis sahih; rincian pengasuhan: sirah","Sahih al-Bukhari 3883–3884; Ibn Hisham, as-Sirah an-Nabawiyyah (rincian pengasuhan)"),
  ("W2-BK-K02","ABDULMUTHTHALIB","Kakek Rasulullah ﷺ yang mengasuh beliau setelah ibunda beliau wafat.",
   "Abdul Muththalib adalah kakek Rasulullah ﷺ. Hubungan nasab ini termasuk fakta sirah dan nasab.","Sirah/nasab",
   "Ibn Hisham, as-Sirah an-Nabawiyyah, jilid 1, bagian nasab dan masa kecil; Sahih al-Bukhari 3884 menyebut Abdul Muththalib dalam riwayat tentang Abu Thalib. Nomor halaman Ibn Hisham perlu dicocokkan dengan edisi yang dipakai."),
  ("W2-BK-K03","HASYIM","Leluhur Rasulullah ﷺ yang namanya dipakai untuk menamai klan beliau.",
   "Rasulullah ﷺ berasal dari Bani Hasyim. Hasyim adalah leluhur dalam silsilah nasab beliau.","Sirah/nasab","Ibn Hisham, as-Sirah an-Nabawiyyah, jilid 1, bagian nasab Rasulullah ﷺ"),
  ("W2-BK-K04","UMMUKULTSUM","Salah satu putri Rasulullah ﷺ yang kemudian menikah dengan Utsman bin Affan.",
   "Ummu Kultsum adalah putri Rasulullah ﷺ. Keterangan keluarga dan pernikahannya dibahas dalam kitab-kitab sirah.",SR,
   "Ibn Sa'd, ath-Thabaqat al-Kubra, entri Ummu Kultsum binti Rasulillah; Ibn Hajar, al-Isabah, entri yang sama. Nomor halaman sesuai edisi yang kelak dipakai."),
  ("W2-BK-K05","ZAYD","Sahabat yang dahulu dipanggil sebagai anak Rasulullah ﷺ sebelum turun perintah agar anak angkat dinisbatkan kepada ayah kandungnya.",
   "Zayd bin Haritsah dikenal sebagai anak angkat Rasulullah ﷺ sebelum ketentuan Al-Qur'an tentang nasab. Al-Qur'an memerintahkan agar anak-anak angkat dipanggil dengan nama ayah kandung mereka.","Al-Qur’an dan hadis sahih","QS. Al-Ahzab 33:4–5 dan 33:37; Sahih al-Bukhari 3730"),
  ("W2-BK-K06","USAMAH","Putra Zayd bin Haritsah yang pernah diangkat Rasulullah ﷺ menjadi pemimpin pasukan.",
   "Usamah bin Zayd adalah putra Zayd. Rasulullah ﷺ pernah menunjuknya sebagai pemimpin pasukan. Ketika sebagian orang mengkritik pengangkatannya, Rasulullah ﷺ menegaskan bahwa Usamah layak memimpin.",HS,"Sahih al-Bukhari 3730"),
  ("W2-BK-K07","NASAB","Garis keturunan atau hubungan seseorang dengan ayah dan leluhurnya.",
   "Islam memerintahkan agar anak dinisbatkan kepada ayah kandungnya. Nasab memiliki kedudukan penting dalam syariat.",QR,"QS. Al-Ahzab 33:5–6"),
  ("W2-BK-K08","THUWAYBAH","Perempuan yang menyusui Rasulullah ﷺ dan Abu Salamah sehingga keduanya menjadi saudara sepersusuan.",
   "Thuwaibah menyusui Rasulullah ﷺ dan Abu Salamah; hubungan sepersusuan itu menjadi sebab larangan menikahi kerabat tertentu.",HS,"Sahih al-Bukhari 5101"),
  ("W2-BK-K09","AQIL","Putra Abu Thalib yang disebut dalam hadis ketika Rasulullah ﷺ ditanya tentang rumah keluarga beliau di Makkah setelah hijrah.",
   "Aqil bin Abi Thalib disebut dalam riwayat tentang rumah keluarga Abu Thalib di Makkah. Riwayat itu juga menyebut bahwa Aqil dan Thalib mewarisi Abu Thalib, sedangkan Ja'far dan Ali tidak mewarisi karena keduanya Muslim.",HS,"Sahih Muslim 1351a; Sahih al-Bukhari 4282–4283"),
  ("W2-BK-K10","AHLULBAIT","Istilah untuk keluarga/rumah tangga Nabi ﷺ yang disebut dalam Al-Qur'an.",
   "QS Al-Ahzab 33:33 berada dalam rangkaian ayat yang berbicara kepada istri-istri Nabi ﷺ. Dalam hadis al-Kisa', Nabi ﷺ juga mengumpulkan Ali, Fatimah, Hasan, dan Husain di bawah selimut dan mendoakan mereka.","Al-Qur’an dan hadis sahih","QS. Al-Ahzab 33:33; Sahih Muslim 2424"),
 ])
BK[("3", "adik")] = dict(
  title="Berburu Kata — Taman Para Sahabat", bank="wilayah-3-bank-berburu-kata-v1.0-draf.md (bagian B)", size=10,
  items=[
  ("W3-BK-A01","ANAS","Anak muda yang pernah melayani Rasulullah ﷺ di rumah dan ketika bepergian.",
   "Anas bin Malik radhiyallahu 'anhu melayani Rasulullah ﷺ setelah dibawa oleh Abu Talhah. Dalam hadis, Anas menceritakan kelembutan Rasulullah ﷺ kepadanya.",HS,"Sahih al-Bukhari 2768"),
  ("W3-BK-A02","AMMAR","Sahabat yang ikut membantu membawa batu saat pembangunan masjid Nabi di Madinah.",
   "Ammar bin Yasir membantu pembangunan masjid Nabi di Madinah.",HS,"Sahih al-Bukhari 2812; keutamaan Ammar juga dibahas no. 3743"),
  ("W3-BK-A03","MUSAB","Sahabat yang gugur sebagai syahid dalam Perang Uhud dan dahulu hidup berkecukupan.",
   "Mus'ab bin Umair gugur pada Perang Uhud. Sahih al-Bukhari menyebut kain yang digunakan untuk mengafaninya tidak cukup menutupi seluruh tubuhnya.",HS,"Sahih al-Bukhari 4047"),
  ("W3-BK-A04","KHABBAB","Sahabat yang menceritakan kepada Rasulullah ﷺ tentang beratnya penyiksaan kaum Muslimin pada masa awal Islam.",
   "Khabbab bin al-Aratt termasuk sahabat yang mengalami gangguan karena beriman. Ia meriwayatkan pertanyaan para sahabat kepada Rasulullah ﷺ tentang pertolongan ketika menghadapi penyiksaan.",HS,"Sahih al-Bukhari 3612"),
  ("W3-BK-A05","JABIR","Sahabat yang ayahnya gugur di Uhud dan meninggalkan utang; Rasulullah ﷺ membantu menyelesaikan utang itu dengan keberkahan hasil kebun kurmanya.",
   "Jabir bin Abdullah menceritakan bagaimana Rasulullah ﷺ mendoakan keberkahan pada hasil kebun kurma sehingga utang ayahnya dapat dibayar.",HS,"Sahih al-Bukhari 2601; juga no. 2389"),
  ("W3-BK-A06","ABUDHARR","Sahabat yang mendapat pujian Rasulullah ﷺ karena kejujuran lisannya.",
   "Abu Dharr al-Ghifari dikenal dalam hadis sebagai sahabat yang sangat jujur. Riwayat pujian ini terdapat dalam Jami' at-Tirmidhi dan dinilai hasan.","Hadis hasan","Jami' at-Tirmidhi 3802 (hasan menurut penilaian Darussalam)"),
 ])
BK[("3", "kakak")] = dict(
  title="Berburu Kata — Taman Para Sahabat", bank="wilayah-3-bank-berburu-kata-v1.0-draf.md (bagian C)", size=18,
  items=[
  ("W3-BK-K01","ABDULLAHBINSALAM","Sahabat yang mengajukan tiga pertanyaan kepada Rasulullah ﷺ, termasuk tentang tanda pertama Kiamat dan makanan pertama penghuni Surga.",
   "Abdullah bin Salam bertanya tentang tiga perkara yang menjadi tanda kenabian. Setelah Rasulullah ﷺ menjawab, ia bersaksi bahwa beliau adalah utusan Allah.",HS,"Sahih al-Bukhari 3329 (penomoran lain: 3938)"),
  ("W3-BK-K02","SAADBINMUADH","Sahabat Anshar yang wafat dan Rasulullah ﷺ mengabarkan bahwa Arsy Ar-Rahman berguncang karena wafatnya.",
   "Sa'd bin Mu'adh radhiyallahu 'anhu memiliki keutamaan besar. Jabir meriwayatkan sabda Rasulullah ﷺ tentang berguncangnya Arsy karena wafat Sa'd.",HS,"Sahih al-Bukhari 3803"),
  ("W3-BK-K03","UMMUHARAM","Sahabiyah yang meminta Rasulullah ﷺ mendoakannya agar termasuk rombongan umat yang berlayar di laut untuk berjihad.",
   "Ummu Haram binti Milhan meminta doa tersebut. Rasulullah ﷺ mengabarkan bahwa ia termasuk golongan yang pertama; hadis menyebut ia kemudian ikut berlayar pada masa Mu'awiyah.",HS,"Sahih al-Bukhari 2788–2789"),
  ("W3-BK-K04","ABUHURAIRAH","Sahabat yang meminta Rasulullah ﷺ mendoakan ibunya agar mendapat hidayah; setelah itu ibunya masuk Islam.",
   "Abu Hurairah radhiyallahu 'anhu pulang setelah mendengar doa Rasulullah ﷺ. Ia mendapati ibunya telah bersyahadat.",HS,"Sahih Muslim 2491"),
  ("W3-BK-K05","HUDZAIFAH","Sahabat yang diberi tahu Rasulullah ﷺ tentang sejumlah orang munafik tertentu.",
   "Hudzaifah bin al-Yaman memiliki pengetahuan khusus tentang sejumlah nama orang munafik yang diberitahukan Rasulullah ﷺ kepadanya.",HS,"Sahih al-Bukhari 3743; konteks tambahan no. 4658"),
  ("W3-BK-K06","SALMAN","Sahabat yang menyebut dirinya berasal dari Ram-Hurmuz, sebuah daerah di Persia.",
   "Salman al-Farisi radhiyallahu 'anhu berasal dari Persia. Dalam Sahih al-Bukhari ia menyebut dirinya berasal dari Ram-Hurmuz.",HS,"Sahih al-Bukhari 3947"),
  ("W3-BK-K07","SUHAIB","Sahabat yang menjelaskan bahwa dirinya pernah diculik ketika masih kecil sehingga tidak mengaku berasal dari ayah yang bukan ayah kandungnya.",
   "Suhaib ar-Rumi menjelaskan bahwa ia tidak mengaku kepada selain ayah kandungnya dan mengatakan bahwa ia pernah diculik ketika kecil.",HS,"Sahih al-Bukhari 2219"),
  ("W3-BK-K08","KHALID","Panglima yang mengambil alih panji dalam Perang Mu'tah setelah tiga pemegang panji sebelumnya gugur.",
   "Khalid bin al-Walid mengambil panji setelah Zayd bin Haritsah, Ja'far bin Abi Thalib, dan Abdullah bin Rawahah gugur. Dalam hadis, Rasulullah ﷺ menyebutnya sebagai salah satu pedang Allah.",HS,"Sahih al-Bukhari 3757"),
  ("W3-BK-K09","ABUAYYUB","Sahabat Anshar yang rumahnya menjadi tempat Rasulullah ﷺ singgah ketika tiba di Madinah.",
   "Abu Ayyub al-Anshari menyambut Rasulullah ﷺ di rumahnya ketika beliau tiba di Madinah.",HS,"Sahih al-Bukhari 3932"),
  ("W3-BK-K10","ANASBINNADR","Sahabat yang tidak mengikuti Perang Badar dan bertekad akan menunjukkan kesungguhannya jika mendapat kesempatan berperang.",
   "Anas bin an-Nadr, paman Anas bin Malik, kemudian ikut dalam Perang Uhud dan gugur di sana. Riwayat menyebut keteguhan tekadnya.",HS,"Sahih al-Bukhari 2805–2806"),
 ])


# ---------------------------------------------------------------- MISI KHUSUS BERBURU KATA (varian tersembunyi, di luar paket reguler)
# Draf disusun 3 Des 2026; belum diaudit pengguna. Satu kata boleh muncul lebih dari sekali (ZAINAB x2).
UM="Al-Qur’an dan sirah/biografi"; UMREF="QS. Al-Ahzab [33]:6; Ibn Hajar, al-Isabah fi Tamyiz ash-Shahabah, entri masing-masing"
_um=lambda n:f"{n} termasuk Ummahatul Mukminin, para istri Rasulullah ﷺ yang digelari ibu bagi orang-orang beriman."
BKX = {}
BKX[("2", "adik")] = dict(
  title="Misi Khusus — Ummahatul Mukminin", bank="Rancangan misi khusus (audit akhir gabungan §6); draf 3 Des 2026", size=12,
  intro="Misi Khusus! Ummahatul Mukminin adalah para istri Rasulullah ﷺ. Temukan 11 nama mereka. Ada dua istri yang bernama Zainab, cari keduanya.",
  items=[
  ("M2-A01","KHADIJAH","Ummul Mukminin, putri Khuwailid.",_um("Khadijah binti Khuwailid"),UM,UMREF),
  ("M2-A02","SAUDAH","Ummul Mukminin, putri Zam'ah.",_um("Saudah binti Zam'ah"),UM,UMREF),
  ("M2-A03","AISYAH","Ummul Mukminin, putri Abu Bakar.",_um("Aisyah binti Abu Bakar"),UM,UMREF),
  ("M2-A04","HAFSAH","Ummul Mukminin, putri Umar bin al-Khattab.",_um("Hafsah binti Umar bin al-Khattab"),UM,UMREF),
  ("M2-A05","ZAINAB","Salah satu dari dua Ummul Mukminin yang bernama Zainab.",
   "Ada dua istri Rasulullah ﷺ bernama Zainab: Zainab binti Khuzaimah dan Zainab binti Jahsy. Keduanya termasuk Ummahatul Mukminin.",UM,UMREF),
  ("M2-A06","ZAINAB","Salah satu dari dua Ummul Mukminin yang bernama Zainab.",
   "Ada dua istri Rasulullah ﷺ bernama Zainab: Zainab binti Khuzaimah dan Zainab binti Jahsy. Keduanya termasuk Ummahatul Mukminin.",UM,UMREF),
  ("M2-A07","UMMUSALAMAH","Ummul Mukminin yang nama aslinya Hindun.",_um("Ummu Salamah (Hindun binti Abi Umayyah)"),UM,UMREF),
  ("M2-A08","JUWAYRIYAH","Ummul Mukminin, putri al-Harits dari Bani al-Mustaliq.",_um("Juwayriyah binti al-Harits"),UM,UMREF),
  ("M2-A09","UMMUHABIBAH","Ummul Mukminin yang nama aslinya Ramlah, putri Abu Sufyan.",_um("Ummu Habibah (Ramlah binti Abi Sufyan)"),UM,UMREF),
  ("M2-A10","SAFIYYAH","Ummul Mukminin, putri Huyayy (bukan bibi Rasulullah ﷺ).",_um("Safiyyah binti Huyayy")+" Jangan tertukar dengan Safiyyah binti Abdul Muththalib, bibi Rasulullah ﷺ.",UM,UMREF),
  ("M2-A11","MAIMUNAH","Ummul Mukminin, putri al-Harits dari Bani Hilal.",_um("Maimunah binti al-Harits"),UM,UMREF),
 ])
_sj=lambda n,x:f"{n} {x} Beliau termasuk sepuluh sahabat yang dikabarkan masuk surga (al-‘Asyrah al-Mubasysyarun bil-Jannah)."
SJ="Hadis sahih dan sirah/biografi"; SJREF="Sunan Abu Dawud 4649; Jami‘ at-Tirmidhi 3747–3748; kitab sirah/biografi untuk gelar dan peran"
BKX[("3", "kakak")] = dict(
  title="Misi Khusus — Sepuluh Sahabat yang Dikabarkan Masuk Surga", bank="Rancangan misi khusus (audit akhir gabungan §6); draf 3 Des 2026", size=18,
  intro="Misi Khusus! Rasulullah ﷺ mengabarkan sepuluh sahabat akan masuk surga. Temukan nama-nama mereka.",
  items=[
  ("M3-K01","ABUBAKAR","Khalifah pertama, digelari ash-Shiddiq.",_sj("Abu Bakar ash-Shiddiq","menjadi khalifah pertama setelah wafatnya Rasulullah ﷺ."),SJ,SJREF),
  ("M3-K02","UMAR","Khalifah kedua, digelari al-Faruq.",_sj("Umar bin al-Khattab","menjadi khalifah kedua dan digelari al-Faruq."),SJ,SJREF),
  ("M3-K03","UTSMAN","Khalifah ketiga, digelari Dzun Nurain.",_sj("Utsman bin Affan","menjadi khalifah ketiga dan digelari Dzun Nurain."),SJ,SJREF),
  ("M3-K04","ALI","Khalifah keempat, sepupu sekaligus menantu Rasulullah ﷺ.",_sj("Ali bin Abi Thalib","menjadi khalifah keempat."),SJ,SJREF),
  ("M3-K05","THALHAH","Sahabat dari Quraisy; namanya mirip Abu Talhah al-Anshari, tetapi keduanya orang berbeda.",_sj("Thalhah bin Ubaidillah","adalah sahabat dari Quraisy dan berbeda dari Abu Talhah al-Anshari."),SJ,SJREF),
  ("M3-K06","ZUBAIR","Putra Safiyyah, bibi Rasulullah ﷺ.",_sj("Zubair bin al-Awwam","adalah putra Safiyyah binti Abdul Muththalib, bibi Rasulullah ﷺ."),SJ,SJREF),
  ("M3-K07","ABDURRAHMANBINAUF","Sahabat pedagang yang terkenal dermawan.",_sj("Abdurrahman bin Auf","dikenal sebagai pedagang yang dermawan."),SJ,SJREF),
  ("M3-K08","SAADBINABIWAQQASH","Panglima pasukan Muslimin pada Perang Qadisiyyah.",_sj("Sa'd bin Abi Waqqash","memimpin pasukan Muslimin pada Perang Qadisiyyah."),SJ,SJREF),
  ("M3-K09","SAIDBINZAID","Sahabat yang menjadi ipar Umar bin al-Khattab.",_sj("Sa'id bin Zaid","adalah ipar Umar bin al-Khattab."),SJ,SJREF),
  ("M3-K10","ABUUBAIDAH","Panglima pasukan Muslimin di Syam yang wafat dalam wabah Amwas.",_sj("Abu Ubaidah bin al-Jarrah","memimpin pasukan Muslimin di Syam dan wafat dalam wabah Amwas."),SJ,SJREF),
 ])
