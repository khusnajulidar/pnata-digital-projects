(() => {
"use strict";
const ROOT = document.getElementById("app");
const KEY = "pnata-adab-makan-progress-v1";
const IMG = "./assets/images/";
const dua = {
 ar:"الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنِي هَذَا وَرَزَقَنِيهِ مِنْ غَيْرِ حَوْلٍ مِنِّي وَلَا قُوَّةٍ",
 latin:"Alhamdu lillāhil-ladzī ath‘amanī hādzā wa razaqanīhi min ghairi haulin minnī wa lā quwwah.",
 meaning:"Segala puji bagi Allah yang telah memberiku makanan ini dan menganugerahkan rezeki kepadaku tanpa daya dan kekuatan dariku."
};
/* Data aktivitas: [judul, pertanyaan, pilihan, indeks benar, jenis] — tidak diubah dari versi sebelumnya. */
const missions = [
 {title:"Sebelum Makan",items:[
  ["Kenali Bismillah","Mana bacaan Bismillah yang kita baca sebelum makan?",["بِسْمِ اللَّهِ","الْحَمْدُ لِلَّهِ"],0,"choice"],
  ["Dengarkan Bismillah","Pilih bacaan yang sesuai dengan Bismillah.",["بِسْمِ اللَّهِ","الْحَمْدُ لِلَّهِ"],0,"audio-choice"],
  ["Kapan Membaca Bismillah?","Kapan kita membaca Bismillah?",["Sebelum mulai makan","Setelah selesai makan"],0,"choice"],
  ["Urutkan Sebelum Makan","Susun kegiatan sebelum makan dengan urutan yang tepat.",["Cuci tangan","Membaca Bismillah","Mulai makan"],0,"sequence"],
  ["Ayo Mulai Makan!","Pilih Bismillah, dengarkan bacaannya, lalu mulai makan.",["بِسْمِ اللَّهِ"],0,"audio-choice"]]},
 {title:"Makan dengan Tangan Kanan",items:[
  ["Kenali Tangan Kanan","Pilih tangan kanan.",["Tangan kiri","Tangan kanan"],1,"choice"],
  ["Ayo Makan dengan Tangan Kanan","Tangan mana yang digunakan untuk mengambil makanan?",["Tangan kiri","Tangan kanan"],1,"simulation"],
  ["Tangan Kanan Saat Makan","Pilih kebiasaan makan yang tepat.",["Menggunakan tangan kanan","Menggunakan tangan kiri"],0,"choice"],
  ["Ambil Makanan Terdekat","Pilih makanan yang paling dekat dengan tempat dudukmu.",["Makanan dekat anak","Makanan dekat orang tua"],0,"scene-choice"],
  ["Misi Piring Makanan","Pertama pilih tangan kanan, lalu pilih makanan terdekat.",["Tangan kanan","Tangan kiri"],0,"two-step"]]},
 {title:"Menghargai Makanan",items:[
  ["Jangan Mencela Makanan","Apa yang sebaiknya kita ucapkan tentang makanan?",["Alhamdulillah, makanan ini nikmat dari Allah","Makanan ini jelek"],0,"choice"],
  ["Jika Tidak Suka Makanan","Jika tidak suka makanan, bagaimana sikap kita?",["Tidak mencela makanan","Menghina makanan"],0,"choice"],
  ["Ambil Secukupnya","Pilih porsi yang sesuai. Kamu boleh menambah jika masih lapar.",["Porsi secukupnya","Mengambil terlalu banyak"],0,"choice"],
  ["Jangan Menyia-nyiakan Makanan","Apa yang dilakukan pada makanan yang masih aman disimpan?",["Simpan dengan bantuan orang dewasa","Buang begitu saja"],0,"choice"],
  ["Makanan adalah Nikmat Allah","Siapakah yang memberi kita rezeki makanan?",["Allah","Mainan"],0,"choice"]]},
 {title:"Adab Saat Makan dan Minum",items:[
  ["Minum dengan Tangan Kanan","Pilih tangan yang digunakan untuk memegang gelas.",["Tangan kiri","Tangan kanan"],1,"choice"],
  ["Jangan Bernapas ke Dalam Gelas","Pilih kebiasaan yang tepat saat minum.",["Bernapas di luar gelas","Bernapas ke dalam gelas"],0,"choice"],
  ["Minum dengan Beberapa Tegukan","Ikuti urutan: minum, jauhkan gelas, bernapas di luar gelas, lalu lanjutkan.",["Minum","Jauhkan gelas","Bernapas di luar gelas","Lanjutkan"],0,"sequence4"],
  ["Tunggu Sampai Tidak Terlalu Panas","Apa yang kita lakukan jika makanan masih panas?",["Menunggu sampai aman","Langsung dimakan"],0,"choice"],
  ["Tantangan Adab Makan dan Minum","Pilih tindakan yang tepat.",["Gunakan tangan kanan","Bernapas ke dalam gelas"],0,"challenge4"]]},
 {title:"Setelah Makan",items:[
  ["Kenali Alhamdulillah","Dengarkan bacaan, lalu pilih Alhamdulillah.",["بِسْمِ اللَّهِ","الْحَمْدُ لِلَّهِ"],1,"audio-choice"],
  ["Kapan Mengucapkan Alhamdulillah?","Pilih salah satu waktu kita mengucapkan Alhamdulillah.",["Setelah makan","Hanya sebelum tidur"],0,"choice"],
  ["Dengarkan Doa Setelah Makan","Dengarkan doa sambil melihat bacaan Arab, latin, dan artinya.",[],0,"dua-audio"],
  ["Pilih Doa Setelah Makan","Pilih bacaan doa setelah makan yang telah kita dengarkan.",[dua.ar,"بِسْمِ اللَّهِ"],0,"dua-choice"],
  ["Meja Makan Rapi","Letakkan perlengkapan makan pada tempatnya.",["Piring","Gelas","Sendok"],0,"tidy"]]}
];
/* Kode gambar (assets/images/<kode>.webp). Bila berkas belum ada, tampil kartu pengganti bertuliskan nama. */
const CH_ART={2:["a03-sebelum","a03-selesai"],5:["a06-kiri","a06-kanan"],7:["a08-kanan","a08-kiri"],11:["a12-benar","a12-salah"],12:["a13-cukup","a13-banyak"],13:["a14-simpan","a14-buang"],15:["a16-kiri","a16-kanan"],16:["a17-luar","a17-dalam"],18:["a19-tunggu","a19-langsung"],21:["a03-selesai","a22-malam"]};
const SEQ_ART={3:["a04-1","a04-2","a04-3"],24:["a25-piring","a25-gelas","a25-sendok"]};
const CHAL=[["Saat makan, gunakan tangan…","Tangan kanan","Tangan kiri","a08-kanan"],["Saat ingin bernapas ketika minum…","Jauhkan gelas dari mulut terlebih dahulu","Bernapas ke dalam gelas","a17-luar"],["Saat minum, lakukan…","Minum beberapa tegukan dengan jeda","Minum terus tanpa jeda","a18-1"],["Jika makanan masih panas…","Tunggu sampai aman untuk dimakan","Langsung dimakan","a19-tunggu"]];
const CHL=["Tangan kanan","Jauhkan gelas","Beberapa tegukan","Tunggu aman"];
const SIP=[["Minum","Angkat gelas dan minum beberapa teguk."],["Jauhkan gelas","Turunkan dan jauhkan gelas dari mulut."],["Bernapas di luar gelas","Ambil napas saat gelas tidak menempel di mulut."],["Lanjut minum","Angkat gelas kembali untuk tegukan berikutnya."]];
const SIP_WATER=[80,60,60,50];
const AUDIO={bismillah:"./assets/audio/bismillah.mp3",alhamdulillah:"./assets/audio/alhamdulillah.mp3",dua:"./assets/audio/doa-setelah-makan-tirmidzi-3458.mp3"};
const FB_AUDIO={benar:"./assets/audio/feedback/benar.MP3",cobaLagi:"./assets/audio/feedback/coba-lagi.MP3",misiSelesai:"./assets/audio/feedback/misi-selesai.MP3",permainanSelesai:"./assets/audio/feedback/permainan-selesai.MP3"};
const NARRATION_RATE=0.88;
const state={screen:"home",mission:0,activity:0,feedback:"",feedbackGood:false,feedbackBad:false,step:0,sequence:[],sel:null,audioPlaying:false,narrationPlaying:false,audioHeard:false,bismillahSelected:false};
let activeAudio=null,activeNarration=null,activeFeedback=null;
const blank=()=>({completedActivities:[],completedMissions:[],unlockedMissions:[0],finished:false});
const load=()=>{try{return {...blank(),...JSON.parse(localStorage.getItem(KEY)||"{}")}}catch{return blank()}};
let progress=load();
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(progress))}catch{}};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const isAr=v=>/[\u0600-\u06FF]/.test(v);

/* ===== Ikon & komponen ===== */
const I={
 play:'<svg viewBox="0 0 24 24"><path d="M7 4.5v15l13-7.5z" fill="currentColor"/></svg>',
 pause:'<svg viewBox="0 0 24 24"><path d="M6 4h4v16H6zM14 4h4v16h-4z" fill="currentColor"/></svg>',
 replay:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v5h5"/></svg>',
 back:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
 bulb:'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" fill="#FFF3B8" stroke="#fff"/></svg>',
 check:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>',
 star:'<svg class="star %C" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z" stroke-linejoin="round"/></svg>',
 lock:'<svg class="lock" viewBox="0 0 48 56"><path d="M12 24v-7a12 12 0 0 1 24 0v7" fill="none" stroke="#B8B2A4" stroke-width="7" stroke-linecap="round"/><rect x="5" y="22" width="38" height="30" rx="9" fill="#CFC9BB" stroke="#A9A292" stroke-width="2"/><circle cx="24" cy="35" r="4" fill="#8C8472"/><rect x="22" y="36" width="4" height="9" rx="2" fill="#8C8472"/></svg>'
};
const starIcon=on=>I.star.replace("%C",on?"earned":"");
const stars=()=>'<div class="stars" role="img" aria-label="'+progress.completedMissions.length+' dari 5 bintang">'+Array.from({length:5},(_,i)=>starIcon(progress.completedMissions.includes(i))).join("")+'</div>';
function art(code,label,cls="",ph=null,fb="",pcode=""){const im='<img src="'+IMG+code+'.webp" alt="" decoding="async"'+(fb?' data-fb="'+fb+'"':"")+'>';return '<span class="art '+cls+'"><span class="ph">'+(ph??esc(label))+'</span>'+(pcode?'<picture><source media="(orientation:portrait)" srcset="'+IMG+pcode+'.webp">'+im+'</picture>':im)+'</span>'}
ROOT.addEventListener("error",e=>{const t=e.target;if(t&&t.tagName==="IMG"){if(t.dataset.fb&&!t.dataset.tried){t.dataset.tried="1";t.closest(".scene")?.classList.add("fb");t.src=t.dataset.fb}else t.remove()}},true);

/* ===== Audio ===== */
function stopOne(a){if(a){a.pause();a.currentTime=0}}
function stopAll(){stopOne(activeAudio);stopOne(activeNarration);stopOne(activeFeedback);activeAudio=activeNarration=activeFeedback=null;state.audioPlaying=false;state.narrationPlaying=false}
function playFeedback(kind){const f=FB_AUDIO[kind];if(!f)return;stopOne(activeAudio);activeAudio=null;state.audioPlaying=false;stopOne(activeNarration);activeNarration=null;state.narrationPlaying=false;stopOne(activeFeedback);const a=new Audio(f);activeFeedback=a;a.addEventListener("ended",()=>{if(activeFeedback===a)activeFeedback=null});a.addEventListener("error",()=>{if(activeFeedback===a)activeFeedback=null});a.play().catch(()=>{if(activeFeedback===a)activeFeedback=null})}
function playNarration(){
 stopOne(activeFeedback);activeFeedback=null;
 if(activeNarration){if(state.narrationPlaying){activeNarration.pause();state.narrationPlaying=false;paintNarr()}else activeNarration.play().then(()=>{state.narrationPlaying=true;paintNarr()}).catch(()=>say("Audio petunjuk belum dapat dilanjutkan.","bad"));return}
 if(activeAudio){stopOne(activeAudio);activeAudio=null;state.audioPlaying=false}
 const n=String(state.mission*5+state.activity+1).padStart(2,"0");const a=new Audio("./assets/audio/narasi/aktivitas-"+n+".MP3");
 a.playbackRate=NARRATION_RATE;a.preservesPitch=a.mozPreservesPitch=a.webkitPreservesPitch=true;activeNarration=a;state.narrationPlaying=true;
 a.addEventListener("ended",()=>{state.narrationPlaying=false;activeNarration=null;paintNarr()});
 a.addEventListener("error",()=>{state.narrationPlaying=false;activeNarration=null;paintNarr();say("Rekaman petunjuk belum tersedia.","bad")});
 a.play().then(paintNarr).catch(()=>{state.narrationPlaying=false;activeNarration=null;paintNarr();say("Narasi belum dapat diputar.","bad")})}
function audioFile(){const m=state.mission,a=state.activity;if(m===0&&(a===1||a===4))return AUDIO.bismillah;if(m===4&&a===0)return AUDIO.alhamdulillah;if(m===4&&(a===2||a===3))return AUDIO.dua;return null}
function playAudio(){
 stopOne(activeFeedback);activeFeedback=null;
 if(activeNarration){stopOne(activeNarration);activeNarration=null;state.narrationPlaying=false}
 if(activeAudio){if(state.audioPlaying){activeAudio.pause();state.audioPlaying=false;renderActivity()}else activeAudio.play().then(()=>{state.audioPlaying=true;renderActivity()}).catch(()=>say("Audio belum dapat dilanjutkan.","bad"));return}
 const f=audioFile();if(!f){say("Rekaman untuk aktivitas ini belum ditentukan.","bad");return}
 state.audioHeard=false;state.audioPlaying=true;const a=new Audio(f);activeAudio=a;
 a.addEventListener("ended",()=>{state.audioPlaying=false;state.audioHeard=true;activeAudio=null;if(state.mission===4&&state.activity===2)complete();else{renderActivity();say("Alhamdulillah, bacaan selesai didengarkan. Silakan lanjutkan langkah berikutnya.")}});
 a.addEventListener("error",()=>{state.audioPlaying=false;activeAudio=null;renderActivity();say("Rekaman belum tersedia.","bad")});
 a.play().then(renderActivity).catch(()=>{state.audioPlaying=false;activeAudio=null;renderActivity();say("Audio belum dapat diputar. Periksa berkas rekaman.","bad")})}
const audioBtnText=()=>state.audioPlaying?I.pause+"JEDA":state.audioHeard?I.replay+"DENGARKAN LAGI":I.play+"DENGARKAN";
function paintNarr(){const b=document.querySelector(".narr");if(b)b.innerHTML=(state.narrationPlaying?I.pause+"JEDA PETUNJUK":I.play+"DENGARKAN PETUNJUK")}

/* ===== Navigasi ===== */
function resetStep(){state.feedback="";state.feedbackGood=false;state.feedbackBad=false;state.step=0;state.sequence=[];state.sel=null;state.audioHeard=false;state.bismillahSelected=false}
function go(screen){stopAll();state.screen=screen;resetStep();render()}
function render(){({home,instructions,map,activity:renderActivity,"mission-done":missionDone,"game-done":gameDone})[state.screen]()}
const shell=(cls,inner,deco="stars-deco")=>{ROOT.innerHTML='<section class="screen '+cls+'">'+(deco?'<span class="'+deco+'"></span>':"")+inner+'</section>'};
const backBtn=(action,label="Kembali")=>'<button class="round" data-action="'+action+'" aria-label="'+label+'">'+I.back+'</button>';

function home(){shell("bg-g1",'<div class="home"><div class="home-text"><h1 class="logo">P’Nata</h1><p class="sub">Yuk Belajar<br>Adab Makan</p><p class="small">Untuk anak usia 3–4 tahun</p></div><div class="home-cta"><button class="btn" data-action="start">Mulai</button></div></div>')}
function instructions(){shell("bg-g2",'<div class="a-top">'+backBtn("home")+'</div><div class="finish"><h2 class="title teal">Yuk, bermain sambil belajar!</h2><p class="lead">Sentuh dan pilih jawaban yang tepat. Tidak apa-apa jika belum tepat, kamu boleh mencoba lagi.</p><div class="choices c2" style="max-width:560px"><div class="choice txt">Sentuh dan pilih</div><div class="choice txt">Kumpulkan bintang</div></div><button class="btn" data-action="map">Lihat peta misi</button></div>')}
function map(){
 const cards=missions.map((m,i)=>{const done=progress.completedMissions.includes(i),open=progress.unlockedMissions.includes(i);
  return '<button class="mcard '+(done?"done":open?"open":"locked")+'" data-mission="'+i+'" '+(open?"":"disabled")+' aria-label="Misi '+(i+1)+': '+esc(m.title)+(open?"":", terkunci")+'">'+(open?"":I.lock)+'<span class="num">'+(i+1)+'</span>'+art("m"+(i+1),String(i+1),"mission")+'<span class="mtext"><span class="mname">'+esc(m.title)+'</span><span class="mstate">'+(done?"Selesai":open?"Ayo mulai!":"Terkunci")+'</span></span></button>'}).join("");
 shell("bg-g3",'<div class="topbar">'+backBtn("home")+stars()+'</div><div class="map-body"><h2 class="title teal">Peta Misi</h2><div class="map-grid">'+cards+'</div></div>')}
function missionDone(){if(progress.finished){gameDone();return}
 shell("bg-g4",'<div class="finish"><svg class="bigstar" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z" stroke-linejoin="round"/></svg><h1 class="title">Alhamdulillah,<br>misi selesai!</h1><p class="lead">Masya Allah! Kamu berhasil menyelesaikan misi ini!</p>'+stars()+'<button class="btn orange" data-action="map">Lanjutkan petualangan</button></div>','confetti')}
function gameDone(){shell("bg-g4",'<div class="finish"><svg class="bigstar" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z" stroke-linejoin="round"/></svg><h1 class="title">Alhamdulillah,<br>petualangan selesai!</h1><p class="lead">Masya Allah! Kamu hebat! Kamu berhasil menyelesaikan semua misi!</p>'+stars()+'<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center"><button class="btn" data-action="replay">Main lagi</button><button class="btn orange sm" data-action="map">Lihat peta misi</button></div></div>','confetti')}

/* ===== Aktivitas ===== */
const cur=()=>missions[state.mission].items[state.activity];
const aid=()=>state.mission*5+state.activity;
const isDone=()=>progress.completedActivities.includes(aid());
function choiceBtn(d,i,id,extra=""){const v=d[2][i],ar=isAr(v),imgs=CH_ART[id];
 if(imgs)return '<button class="choice" data-choice="'+i+'" '+extra+'>'+art(imgs[i],v)+'<span class="lab">'+esc(v)+'</span></button>';
 return '<button class="choice txt" data-choice="'+i+'" '+extra+'><span class="lab'+(ar?' arabic'+(v.length>20?' long':'')+'" dir="rtl" lang="ar':'')+'">'+v+'</span></button>'}
function choicesUI(d,id,lock=false){const cmp=d[4]==="dua-choice"||d[4]==="audio-choice";const stack=!CH_ART[id]&&d[2].some(v=>v.length>14);return '<div class="choices c'+Math.min(2,d[2].length)+(stack?' stack':'')+(cmp?' compact':'')+'">'+d[2].map((_,i)=>choiceBtn(d,i,id,lock&&!state.audioHeard?"disabled":"")).join("")+'</div>'}
function audioBtn(label){return '<button class="btn orange audio-btn" data-action="audio">'+audioBtnText()+(label?" "+label:"")+'</button>'}
function sceneUI(img,fb,hots,sm,pcode=""){return '<div class="scene'+(sm?' sm':'')+(pcode?' pv':'')+(img==="s3-wadah"?' dish':'')+'">'+art(img,"Meja makan","wide",null,fb,pcode)+hots+'</div>'}
function hotspots(near,far){return '<button class="hot near" '+near+' aria-label="Makanan dekat anak"></button><button class="hot far" '+far+' aria-label="Makanan dekat orang tua"></button>'}
function sequenceUI(d,id){const list=d[2],tidy=d[4]==="tidy",codes=SEQ_ART[id];
 const names=tidy?["Tempat piring","Tempat gelas","Tempat sendok"]:list.map((_,i)=>"Urutan "+(i+1));
 const slots=list.map((_,i)=>{const v=state.sequence[i];return '<button type="button" class="slot '+(tidy?"m"+i+" ":"")+(v!==undefined?"filled":"")+'" data-slot="'+i+'" aria-label="'+names[i]+'">'+(v!==undefined?art(codes[v],list[v])+'<span class="cap">'+esc(list[v])+'</span>':'<span class="n">'+(i+1)+'</span><span class="cap">'+(tidy?names[i]:"")+'</span>')+'</button>'}).join("");
 /* Gambar yang sudah dipasang tetap menempati kotaknya (disembunyikan), jadi gambar lain tidak bergeser. */
 const tray=list.map((v,i)=>{const placed=state.sequence.includes(i);return '<button class="pick '+(placed?"placed":state.sel===i?"sel":"")+'" data-seq="'+i+'" '+(placed?'tabindex="-1" aria-hidden="true" disabled':'aria-label="Seret '+esc(v)+'"')+'>'+art(codes[i],v)+'<span>'+esc(v)+'</span></button>'}).join("");
 return '<div class="board"><div class="slots'+(tidy?" mat":"")+'">'+slots+'</div><p class="instr">'+(tidy?"Seret satu perlengkapan ke tempat yang sesuai.":"Seret satu gambar ke tempat urutannya.")+'</p><div class="tray">'+tray+'</div></div>'}
function preMealUI(){const c=isDone(),b=state.bismillahSelected||c,a=state.audioHeard||c;
 const row=(on,inner)=>'<div class="stepline">'+inner+'<span class="check '+(on?"on":"")+'">'+I.check+'</span></div>';
 return '<div class="steps3"><div class="dcard"><span class="tag">LANGKAH 1</span><p class="arabic" dir="rtl" lang="ar" style="margin:0;font-size:clamp(34px,7vmin,60px)">بِسْمِ اللَّهِ</p></div>'+
 row(b,'<button class="btn sm" data-action="select-bismillah" '+(b?"disabled":"")+'>'+(b?"Bismillah dipilih":"Pilih Bismillah")+'</button>')+
 row(a,'<button class="btn orange sm audio-btn" data-action="audio" '+(b?"":"disabled")+'>'+audioBtnText()+'</button>')+
 row(c,'<button class="btn sm" data-action="start-meal" '+(a?"":"disabled")+'>Mulai makan</button>')+
 '<p class="hint-note">'+(a?"Bacaan selesai. Kamu siap mulai makan!":b?"Dengarkan bacaan sampai selesai.":"Pilih Bismillah terlebih dahulu.")+'</p></div>'}
function duaCards(){return '<div class="dua-cards"><div class="dcard"><p class="arabic" dir="rtl" lang="ar" style="margin:0">'+dua.ar+'</p></div><div class="dcard"><p class="lat">'+dua.latin+'</p><p class="idn">'+dua.meaning+'</p></div></div><p class="dua-src">Doa setelah makan • Jami’ at-Tirmidzi 3458</p>'}
function handChoice(codes){return '<div class="choices c2 compact"><button class="choice" data-stepchoice="0">'+art(codes[0],"Tangan kiri")+'<span class="lab">Tangan kiri</span></button><button class="choice" data-stepchoice="1">'+art(codes[1],"Tangan kanan")+'<span class="lab">Tangan kanan</span></button></div>'}
function playUI(d,id){const t=d[4];
 if(t==="dua-audio")return duaCards()+audioBtn("");
 if(t==="dua-choice")return audioBtn("")+'<p class="hint-note">'+(state.audioHeard?"Sekarang pilih doa yang tadi kamu dengarkan.":"Dengarkan doa terlebih dahulu, ya.")+'</p>'+choicesUI(d,id,true);
 if(t==="audio-choice"&&id===4)return preMealUI();
 if(t==="audio-choice")return audioBtn(state.mission===4?"Alhamdulillah":"Bismillah")+'<p class="hint-note">'+(state.audioHeard?"Bacaan selesai didengarkan. Sekarang pilih teks yang sesuai.":"Dengarkan bacaan terlebih dahulu, lalu pilih teks yang sesuai.")+'</p>'+choicesUI(d,id,true);
 if(id===0)return '<div class="sample"><span class="arabic" dir="rtl" lang="ar">بِسْمِ اللَّهِ</span></div><p class="hint-note">Cari yang sama seperti ini</p>'+choicesUI(d,id);
 if(t==="simulation"){return sceneUI("s1-meja-l","","","sm","s1-meja-p")}
 if(t==="scene-choice")return sceneUI("s3-wadah","../mockups/mockup-11.jfif",hotspots('data-choice="0"','data-choice="1"'))+'<p class="hint-note">Sentuh bagian wadah yang paling dekat denganmu.</p>';
 if(t==="two-step")return state.step===0?'<p class="hint-note">Tantangan 1 dari 2</p>'+handChoice(["a06-kiri","a06-kanan"]):'<p class="hint-note">Tantangan 2 dari 2: pilih makanan terdekat.</p>'+sceneUI("s3-wadah","../mockups/mockup-11.jfif",hotspots('data-stepchoice="1"','data-stepchoice="0"'),"sm");
 if(t==="sequence"||t==="tidy")return sequenceUI(d,id);
 if(t==="sequence4"){const s=Math.min(state.step,3),T=SIP[s];return '<div class="sipbox s'+s+'"><div class="stepbar">'+SIP.map((_,i)=>'<i class="'+(i<s?"done":i===s?"on":"")+'"></i>').join("")+'</div>'+art("a18-"+(s+1),T[0],"",'<span class="glass" style="--w:'+SIP_WATER[s]+'%"></span>')+'<h3>'+T[0]+'</h3><p class="hint-note">'+T[1]+'</p><button class="btn" data-sipstage="next">'+(s===3?"Selesai minum":"Lanjut")+'</button></div>'}
 if(t==="challenge4"){const T=CHAL[Math.min(state.step,3)];return '<div class="ch"><div class="stepbar">'+CHAL.map((_,i)=>'<i class="'+(i<state.step?"done":i===state.step?"on":"")+'"></i>').join("")+'</div>'+art(T[3],CHL[Math.min(state.step,3)])+'<h3>'+T[0]+'</h3><div class="choices c2 compact"><button class="choice txt" data-stepchoice="1"><span class="lab">'+T[1]+'</span></button><button class="choice txt" data-stepchoice="0"><span class="lab">'+T[2]+'</span></button></div></div>'}
 return choicesUI(d,id)}
function simExtra(d){ /* aktivitas 7: pilih tangan lalu ambil makanan */
 return state.step===0?'<p class="hint-note">Pilih tangan yang akan digunakan untuk mengambil makanan.</p>'+handChoice(["a06-kiri","a06-kanan"]):'<p class="hint-note">Bagus! Sekarang ambil makanan dengan tangan kanan.</p><button class="btn" data-action="simulate-pick">Ambil makanan</button>'}
function renderActivity(){
 const d=cur(),id=aid(),num=id+1,canNext=isDone()||state.feedbackGood;
 let play=playUI(d,id);if(d[4]==="simulation")play+=simExtra(d);
 const dots=Array.from({length:5},(_,i)=>'<span class="dot '+(i<state.activity?"done":i===state.activity?"on":"")+'"></span>'+(i<4?'<span class="dline '+(i<state.activity?"on":"")+'"></span>':"")).join("");
 shell("bg-g2",
 '<div class="a-top" style="justify-content:space-between"><span class="pill">MISI '+(state.mission+1)+' • '+(state.activity+1)+'/5</span><div class="dots" aria-hidden="true">'+dots+'</div><span class="pill">'+num+'/25</span></div>'+
 '<div class="a-body"><div class="a-head"><h2 class="title">'+esc(d[0])+'</h2><p class="prompt">'+esc(d[1])+'</p><button class="narr" data-action="narration">'+(state.narrationPlaying?I.pause+"JEDA PETUNJUK":I.play+"DENGARKAN PETUNJUK")+'</button></div><div class="a-play">'+play+'</div></div>'+
 '<div id="feedback" class="feedback '+(state.feedbackGood?"good":state.feedbackBad?"bad":"")+'" role="status" aria-live="polite">'+(state.feedback?(state.feedbackGood?I.check:"")+esc(state.feedback):"Pilih jawabanmu, ya!")+'</div>'+
 '<div class="a-nav">'+backBtn(state.activity>0?"previous":"map","Kembali")+'<div class="mid"><button class="btn orange sm" data-action="hint" aria-label="Petunjuk">'+I.bulb+'<span class="lbl"> Petunjuk</span></button></div><button class="btn" data-action="next" '+(canNext?"":"disabled")+' aria-label="Lanjutkan">Lanjutkan</button></div>')}
function say(msg,kind){state.feedback=msg;state.feedbackGood=kind==="good"||(kind!=="bad"&&isDone()&&false);state.feedbackBad=kind==="bad";
 const el=document.getElementById("feedback");if(el){el.className="feedback "+(kind==="good"?"good":kind==="bad"?"bad":"");el.innerHTML=(kind==="good"?I.check:"")+esc(msg)}
 const n=document.querySelector('[data-action="next"]');if(n)n.disabled=!(state.feedbackGood||isDone())}
function answer(ok,btn){
 if(ok){progress.completedActivities=[...new Set([...progress.completedActivities,aid()])];save();say("Masya Allah! Benar!","good");playFeedback("benar");if(btn)btn.classList.add("right")}
 else{say("Belum tepat. Tidak apa-apa, ayo coba lagi!","bad");playFeedback("cobaLagi");if(btn){btn.classList.remove("wrong");void btn.offsetWidth;btn.classList.add("wrong")}}}
function complete(){progress.completedActivities=[...new Set([...progress.completedActivities,aid()])];save();state.feedbackGood=true;renderActivity();say("Alhamdulillah, aktivitas selesai!","good");playFeedback("benar")}
function finishMission(){if(!progress.completedMissions.includes(state.mission))progress.completedMissions.push(state.mission);if(state.mission<4&&!progress.unlockedMissions.includes(state.mission+1))progress.unlockedMissions.push(state.mission+1);if(progress.completedMissions.length===5)progress.finished=true;save();const f=progress.finished;go("mission-done");playFeedback(f?"permainanSelesai":"misiSelesai")}
function next(){stopAll();if(state.activity<4){state.activity++;resetStep();renderActivity()}else finishMission()}
function placeSeq(src,slot){const d=cur(),n=d[2].length,prev=state.sequence.indexOf(src),disp=state.sequence[slot];
 if(prev>=0)state.sequence[prev]=disp;state.sequence[slot]=src;state.sel=null;
 const filled=Array.from({length:n},(_,i)=>state.sequence[i]!==undefined).every(Boolean),ok=filled&&Array.from({length:n},(_,i)=>state.sequence[i]===i).every(Boolean);
 if(ok)complete();else if(filled){state.sequence=[];renderActivity();say("Belum tepat. Gambar dikembalikan, ayo susun lagi.","bad");playFeedback("cobaLagi")}else renderActivity()}

/* ===== Seret-dan-lepas (mouse dan sentuhan) untuk aktivitas susun/urutan =====
   Seret gambar dari baki atau dari slot ke slot. Dilepas di luar slot: gambar kembali ke baki.
   Ketuk tanpa menyeret tetap berfungsi sebagai cadangan (pilih gambar, lalu ketuk slot). */
let drag=null,suppressClick=false;
const slotAt=(x,y)=>{const el=document.elementFromPoint(x,y);return el&&el.closest?el.closest(".slot"):null};
const clearOver=()=>document.querySelectorAll(".slot.over").forEach(el=>el.classList.remove("over"));
ROOT.addEventListener("dragstart",e=>e.preventDefault());
ROOT.addEventListener("click",e=>{if(suppressClick){e.stopImmediatePropagation();e.preventDefault()}},true);
ROOT.addEventListener("pointerdown",e=>{
 if(e.button>0||state.screen!=="activity")return;
 const t=cur()[4];if(t!=="sequence"&&t!=="tidy")return;
 const pick=e.target.closest(".pick:not(.placed)"),slotEl=e.target.closest(".slot.filled");
 const src=pick?+pick.dataset.seq:slotEl?state.sequence[+slotEl.dataset.slot]:undefined;
 if(src===undefined)return;
 drag={src,from:pick||slotEl,x:e.clientX,y:e.clientY,moved:false,ghost:null,id:e.pointerId}});
document.addEventListener("pointermove",e=>{
 if(!drag||e.pointerId!==drag.id)return;
 if(!drag.moved){
  if(Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<8)return;
  drag.moved=true;const g=document.createElement("div");g.className="ghost";const a=drag.from.querySelector(".art");g.innerHTML=a?a.outerHTML:"";
  document.body.appendChild(g);drag.ghost=g;drag.from.classList.add("drag")}
 drag.ghost.style.left=e.clientX+"px";drag.ghost.style.top=e.clientY+"px";
 clearOver();const s=slotAt(e.clientX,e.clientY);if(s)s.classList.add("over")});
function endDrag(e){
 if(!drag||e.pointerId!==drag.id)return;
 const d=drag;drag=null;clearOver();if(d.ghost)d.ghost.remove();
 if(!d.moved)return;
 suppressClick=true;setTimeout(()=>{suppressClick=false},50);
 if(e.type==="pointercancel"){d.from.classList.remove("drag");return}
 const s=slotAt(e.clientX,e.clientY);
 if(s)placeSeq(d.src,+s.dataset.slot);
 else if(state.sequence.includes(d.src)){state.sequence[state.sequence.indexOf(d.src)]=undefined;state.sel=null;renderActivity()}
 else d.from.classList.remove("drag")}
document.addEventListener("pointerup",endDrag);document.addEventListener("pointercancel",endDrag);

ROOT.addEventListener("click",e=>{const b=e.target.closest("button");if(!b||b.disabled)return;const ds=b.dataset;
 if(ds.action){switch(ds.action){
  case"start":case"instructions":go("instructions");break;case"home":go("home");break;case"map":go("map");break;
  case"previous":state.activity=Math.max(0,state.activity-1);go("activity");break;
  case"hint":case"narration":playNarration();break;case"next":next();break;case"audio":playAudio();break;
  case"select-bismillah":state.bismillahSelected=true;renderActivity();break;
  case"start-meal":if(state.audioHeard)complete();break;
  case"simulate-pick":complete();break;
  case"replay":progress=blank();save();state.mission=0;state.activity=0;go("home");break}
  return}
 if(ds.mission!==undefined){const m=+ds.mission;if(progress.unlockedMissions.includes(m)){state.mission=m;state.activity=0;go("activity")}return}
 if(ds.choice!==undefined){const d=cur();if((d[4]==="audio-choice"||d[4]==="dua-choice")&&!state.audioHeard){say("Dengarkan bacaannya terlebih dahulu, ya.","bad");return}answer(+ds.choice===d[3],b);return}
 if(ds.seq!==undefined){state.sel=+ds.seq;renderActivity();return}
 if(ds.slot!==undefined){const s=+ds.slot;if(state.sel!==null)placeSeq(state.sel,s);else if(state.sequence[s]!==undefined){state.sequence[s]=undefined;renderActivity()}return}
 if(ds.sipstage!==undefined){if(state.step<3){state.step++;renderActivity()}else complete();return}
 if(ds.stepchoice!==undefined){const v=+ds.stepchoice,t=cur()[4];
  if(t==="two-step"){if(state.step===0&&v===1){state.step=1;renderActivity()}else if(state.step===0)say("Coba pilih tangan kanan, ya.","bad");else if(v===1)complete();else say("Pilih makanan yang paling dekat denganmu.","bad")}
  else if(t==="simulation"){if(state.step===0&&v===1){state.step=1;renderActivity()}else if(state.step===0)say("Coba pilih tangan kanan, ya.","bad")}
  else if(t==="challenge4"){if(v===1){state.step++;if(state.step>=4)complete();else renderActivity()}else say("Ayo coba lagi dengan petunjuk yang ada.","bad")}}
});
render();
})();
