# -*- coding: utf-8 -*-
import re, json, collections, subprocess, sys
sys.path.insert(0,'.')
from bank_data import TTS, BK
MT=sys.argv[1] if len(sys.argv)>1 else "../game/data-mt.js"
mt=json.loads(subprocess.check_output(["node","-e","global.GAME_DATA={mt:{}};require('vm').runInThisContext(require('fs').readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify(GAME_DATA.mt))",MT]))
def norm(s): return re.sub(r"[^a-z]","",s.lower().replace("’","").replace("'",""))
STOP={"bin","binti","abu","ummu","al","an","as","ash","ad","az","ibn","dan","yang","nabi","rasulullah"}
def toks(s): return [t for t in re.findall(r"[a-zA-Z’']+",s) if len(t)>=4 and t.lower() not in STOP]
print("=== 1. Petunjuk TTS/BK: jawaban sendiri muncul di petunjuk (bocor)")
rows=[]
for kind,D in (("TTS",TTS),("BK",BK)):
    for key,sp in D.items():
        for it in sp["items"]:
            ans=it[1]; hint=it[3] if kind=="TTS" else it[2]
            nh=norm(hint)
            if norm(ans) in nh: print(f"  [{kind} W{key[0]} {key[1]}] {it[0]} {ans}: jawaban utuh ada di petunjuk -> {hint}")
            else:
                # token dari jawaban (jawaban gabungan: cek potongan nama)
                pass
# cek token kata ejaan pada petunjuk untuk jawaban majemuk (mis. HASYIM dalam 'Bani Hasyim')
print("\n=== 2. Jawaban satu puzzle muncul di petunjuk puzzle yang sama (bocor silang)")
for kind,D in (("TTS",TTS),("BK",BK)):
    for key,sp in D.items():
        for it in sp["items"]:
            hint=it[3] if kind=="TTS" else it[2]
            for jt in sp["items"]:
                if jt[0]==it[0]: continue
                a=jt[1]
                if len(a)>=4 and norm(a) in norm(hint): print(f"  [{kind} W{key[0]} {key[1]}] petunjuk {it[0]} memuat jawaban {jt[0]} {a}: {hint}")
print("\n=== 3. Jawaban sama di dua mode/profil pada wilayah yang sama")
seen=collections.defaultdict(list)
for kind,D in (("TTS",TTS),("BK",BK)):
    for key,sp in D.items():
        for it in sp["items"]:
            seen[(key[0],it[1])].append(f"{kind}-{key[1]}")
for (w,a),v in seen.items():
    if len(v)>1: print(f"  W{w} {a}: {v}")
print("\n=== 4. Panjang petunjuk (kata) Adik > 22 atau Kakak > 32")
for kind,D in (("TTS",TTS),("BK",BK)):
    for key,sp in D.items():
        for it in sp["items"]:
            hint=it[3] if kind=="TTS" else it[2]; n=len(hint.split())
            lim=22 if key[1]=="adik" else 32
            if n>lim: print(f"  [{kind} W{key[0]} {key[1]}] {it[0]} {it[1]} ({n} kata)")
print("\n=== 5. Ejaan: variasi penulisan nama di seluruh teks (petunjuk, penjelasan, matching)")
corpus=[]
for kind,D in (("TTS",TTS),("BK",BK)):
    for key,sp in D.items():
        for it in sp["items"]:
            for x in it[2:]: corpus.append(f"{kind}-W{key[0]}-{key[1]}:{it[0]}|{x}")
            corpus.append(f"{kind}-W{key[0]}-{key[1]}:{it[0]}|KUNCI {it[1]}")
for k,v in mt.items():
    for i,p in enumerate(v["pairs"]):
        for f in ("n","k","e","s","x"): corpus.append(f"MT-{k}:{i}|{p.get(f,'')}")
variants={
 "Abu Bakr/Abu Bakar/Abubakar":r"abu ?bak(?:a)?r",
 "Utsman/Uthman/Usman":r"ut?h?sman|uthman",
 "Hasyim/Hashim/Hasim":r"ha(?:sy|sh|s)im",
 "Thalib/Talib":r"th?alib",
 "Talhah/Thalhah":r"th?alhah",
 "Ka'bah/Kabah/Kaabah":r"ka'?a?bah",
 "Thaur/Tsur/Tsaur":r"th?s?aur|tsur",
 "Muththalib/Muttalib/Mutthalib":r"mu(?:th|t)+alib|mutthalib",
 "Zainab/Zaynab":r"zay?nab|zain?ab",
 "Ja'far/Jafar/Jaafar":r"ja'?a?far",
 "Hindun/Hind":r"hind(?:un)?\b",
 "Mus'ab/Musab":r"mus'?ab",
 "Sa'd/Sa'ad/Saad":r"sa'?a?d\b",
 "Aisyah/Aishah":r"ai[sy]+h?ah",
 "Khadijah/Khadijah":r"kh?adijah",
 "Muhajirin/Muhajirun":r"muhajir(?:in|un)",
 "Ummu/Umm/Um":r"\bumm?u?\b",
 "Shahabat/Sahabat":r"\bs?h?ahabat",
 "Umratul Qadha/Qadla":r"qadh?l?a",
 "Quraisy/Quraish":r"quraish?y?",
 "Hudzaifah/Hudhaifah/Huzaifah":r"hu[dz]h?aifah",
 "Abu Dzarr/Dharr":r"abu d[zh]+arr",
 "Mu'adz/Mu'adh":r"mu'?a[dz]h?",
}
for name,rx in variants.items():
    c=collections.Counter()
    for line in corpus:
        for m in re.finditer(rx,line.split("|",1)[1],flags=re.I): c[m.group(0).lower()]+=1
    if len(c)>1: print(f"  {name}: {dict(c)}")
print("\n=== 6. Matching: nama tokoh dalam teks kisah (bocor)")
for k,v in mt.items():
    for p in v["pairs"]:
        nm=[t for t in toks(re.sub(r"\(.*?\)","",p["n"])) if t.lower() not in {"muhammad","abdullah","abdul","syaikh"}]
        hit=[t for t in nm if t.lower() in p["k"].lower()]
        if hit: print(f"  [{k}] {p['n']}: {hit} -> {p['k'][:90]}")
print("\n=== 7. Matching: nama ganda/identik antar pasangan dalam satu paket; jumlah")
for k,v in mt.items():
    names=[p["n"] for p in v["pairs"]]
    print(f"  {k}: {len(names)} pasangan", "" if len(set(names))==len(names) else "NAMA GANDA")
