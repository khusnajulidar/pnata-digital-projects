# -*- coding: utf-8 -*-
import json, os, random, sys
from bank_data import TTS, BK, BKX

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SEED = 20261128

# ------------------------------------------------------------ TTS
def valid_place(cells, word, r0, c0, d):
    dr, dc = (0, 1) if d == "across" else (1, 0)
    L = len(word)
    if (r0 - dr, c0 - dc) in cells or (r0 + dr * L, c0 + dc * L) in cells:
        return None
    cross = 0
    for k, ch in enumerate(word):
        r, c = r0 + dr * k, c0 + dc * k
        if (r, c) in cells:
            letter, dirs = cells[(r, c)]
            if letter != ch or d in dirs:
                return None
            cross += 1
        else:
            if (r + dc, c + dr) in cells or (r - dc, c - dr) in cells:
                return None
    return cross

def build_once(words, rng):
    order = sorted(words, key=lambda w: (-len(w[1]), rng.random()))
    cells, placed = {}, []
    first = order[0]
    d0 = rng.choice(["across", "down"])
    placed.append((first[0], first[1], 0, 0, d0))
    for k, ch in enumerate(first[1]):
        cells[(0 + (k if d0 == "down" else 0), 0 + (k if d0 == "across" else 0))] = (ch, {d0})
    pending = order[1:]
    stuck = 0
    while pending:
        w = pending.pop(0)
        cands = []
        for (r, c), (letter, dirs) in list(cells.items()):
            for i, ch in enumerate(w[1]):
                if ch != letter:
                    continue
                for d in ("across", "down"):
                    r0 = r - (i if d == "down" else 0)
                    c0 = c - (i if d == "across" else 0)
                    x = valid_place(cells, w[1], r0, c0, d)
                    if x:
                        cands.append((x, r0, c0, d))
        cands = sorted(set(cands))
        if not cands:
            pending.append(w); stuck += 1
            if stuck > len(pending) + 1:
                return None
            continue
        stuck = 0
        def bbox_growth(cd):
            _, r0, c0, d = cd
            rs = [r for r, _ in cells] ; cs = [c for _, c in cells]
            L = len(w[1])
            r1 = r0 + (L - 1 if d == "down" else 0); c1 = c0 + (L - 1 if d == "across" else 0)
            h = max(max(rs), r1) - min(min(rs), r0) + 1
            wd = max(max(cs), c1) - min(min(cs), c0) + 1
            return max(h, wd) * 10 + h * wd * 0.1
        cands.sort(key=lambda cd: (-cd[0] * 3 + bbox_growth(cd) / 10 + rng.random()))
        x, r0, c0, d = cands[min(len(cands) - 1, int(rng.random() ** 2 * 3))]
        placed.append((w[0], w[1], r0, c0, d))
        dr, dc = (0, 1) if d == "across" else (1, 0)
        for k, ch in enumerate(w[1]):
            key = (r0 + dr * k, c0 + dc * k)
            if key in cells:
                cells[key][1].add(d)
            else:
                cells[key] = (ch, {d})
    return placed

def normalize(placed, transpose_to_portrait=True):
    rmin = min(p[2] for p in placed); cmin = min(p[3] for p in placed)
    pl = [(i, a, r - rmin, c - cmin, d) for i, a, r, c, d in placed]
    def dims(pl):
        R = max(r + (len(a) - 1 if d == "down" else 0) for _, a, r, c, d in pl) + 1
        C = max(c + (len(a) - 1 if d == "across" else 0) for _, a, r, c, d in pl) + 1
        return R, C
    R, C = dims(pl)
    if transpose_to_portrait and C > R:
        pl = [(i, a, c, r, "down" if d == "across" else "across") for i, a, r, c, d in pl]
        R, C = dims(pl)
    return pl, R, C

def active_cells(pl):
    s = set()
    for _, a, r, c, d in pl:
        for k in range(len(a)):
            s.add((r + (k if d == "down" else 0), c + (k if d == "across" else 0)))
    return s

def score(pl, R, C):
    starts = [(r, c) for _, _, r, c, _ in pl]
    if len(set(starts)) != len(starts):
        return None
    ncross = sum(len(a) for _, a, _, _, _ in pl) - len(active_cells(pl))
    nacross = sum(1 for p in pl if p[4] == "across")
    if nacross < 2 or len(pl) - nacross < 2:
        return None
    return (max(R, C), R * C, -ncross)

def solve_layout(words):
    best = None
    rng = random.Random(SEED)
    for _ in range(6000):
        pl = build_once(words, rng)
        if not pl:
            continue
        pl, R, C = normalize(pl)
        sc = score(pl, R, C)
        if sc and (best is None or sc < best[0]):
            best = (sc, pl, R, C)
    return best

def validate_tts(puz):
    """Validator mandiri: hanya memakai data JSON, bukan struktur generator."""
    issues = []
    R, C = puz["grid"]["rows"], puz["grid"]["columns"]
    g = {}
    wordcells = {}
    for cl in puz["clues"]:
        dr, dc = (0, 1) if cl["direction"] == "across" else (1, 0)
        for k, ch in enumerate(cl["answer"]):
            r, c = cl["row"] + dr * k, cl["column"] + dc * k
            if not (0 <= r < R and 0 <= c < C):
                issues.append(f"clue {cl['number']} keluar batas")
                continue
            if (r, c) in g and g[(r, c)] != ch:
                issues.append(f"konflik huruf di {r},{c}")
            g[(r, c)] = ch
            wordcells.setdefault((r, c), []).append(cl["number"])
    declared = {(cl["row"], cl["column"], cl["direction"], cl["answer"]) for cl in puz["clues"]}
    found = set()
    for r in range(R):
        c = 0
        while c < C:
            if (r, c) in g:
                s = c
                while c < C and (r, c) in g: c += 1
                if c - s >= 2:
                    found.add((r, s, "across", "".join(g[(r, k)] for k in range(s, c))))
            else: c += 1
    for c in range(C):
        r = 0
        while r < R:
            if (r, c) in g:
                s = r
                while r < R and (r, c) in g: r += 1
                if r - s >= 2:
                    found.add((s, c, "down", "".join(g[(k, c)] for k in range(s, r))))
            else: r += 1
    if found != declared:
        issues.append(f"kata tak terdeklarasi: {sorted(found - declared)}; hilang: {sorted(declared - found)}")
    cells = set(g); seen = set(); stack = [next(iter(cells))]
    while stack:
        x = stack.pop()
        if x in seen: continue
        seen.add(x)
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            n = (x[0]+dx, x[1]+dy)
            if n in cells and n not in seen: stack.append(n)
    if seen != cells: issues.append("grid tidak terhubung")
    nums = [cl["number"] for cl in puz["clues"]]
    if len(set(nums)) != len(nums): issues.append("nomor ganda")
    for cl in puz["clues"]:
        if len(cl["answer"]) != cl["expectedLength"]:
            issues.append(f"panjang {cl['id']} tak cocok dengan bank")
    crossings = [{"cell": f"{r},{c}", "letter": g[(r, c)], "clues": v} for (r, c), v in sorted(wordcells.items()) if len(v) > 1]
    return dict(activeCells=len(g), crossingCells=crossings, issues=issues,
                allCluePathsWithinBounds=not any("batas" in i for i in issues),
                connected=(seen == cells), noUnintendedWords=(found == declared))

def make_tts(key, spec):
    wil, prof = key
    words = [(i[0], i[1]) for i in spec["items"]]
    for it in spec["items"]:
        assert len(it[1]) == it[2], (it[0], it[1], len(it[1]), it[2])
    best = solve_layout(words)
    assert best, f"gagal menyusun {key}"
    _, pl, R, C = best
    info = {i[0]: i for i in spec["items"]}
    pl.sort(key=lambda p: (p[2], p[3]))
    clues = []
    for n, (cid, ans, r, c, d) in enumerate(pl, 1):
        it = info[cid]
        clues.append(dict(number=n, id=cid, direction=d, row=r, column=c, answer=ans, expectedLength=it[2],
                          text=it[3], explanation=it[4], sourceType=it[5], reference=it[6]))
    grid = [["." for _ in range(C)] for _ in range(R)]
    for cl in clues:
        for k, ch in enumerate(cl["answer"]):
            rr = cl["row"] + (k if cl["direction"] == "down" else 0)
            cc = cl["column"] + (k if cl["direction"] == "across" else 0)
            grid[rr][cc] = ch
    puz = dict(
        schemaVersion="1.0", puzzleId=f"wilayah-{wil}-{prof}-tts", title=spec["title"],
        region=int(wil), profile=prof,
        source=dict(bank=spec["bank"], generator="gen_all.py", seed=SEED,
                    note="Kisi dihasilkan otomatis dari bank materi; redaksi petunjuk disalin dari bank."),
        grid=dict(rows=R, columns=C, indexBase=0), clues=clues,
        solutionGrid=["".join(r) for r in grid],
        answerNormalization=dict(removeSpaces=True, removeHyphens=True, uppercase=True),
        implementationNotes=[
            "Koordinat row dan column menggunakan indeks mulai dari 0.",
            "Sel aktif dibentuk dari lintasan jawaban; '.' pada solutionGrid adalah sel nonaktif.",
            "Huruf pada persilangan adalah satu sel bersama, bukan dua input terpisah.",
            "Nomor petunjuk ditampilkan pada sel awal; tidak ada dua kata yang mulai di sel yang sama.",
        ],
        status="draft-grid-from-bank; pending visual QA and bank audit",
    )
    puz["validation"] = validate_tts(puz)
    return puz

# ------------------------------------------------------------ BERBURU KATA
DIRS_ADIK = {"kanan": (0, 1), "bawah": (1, 0)}
DIRS_KAKAK = {"kanan": (0, 1), "bawah": (1, 0), "diagonal-bawah-kanan": (1, 1)}
ALL8 = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]

def count_occ(grid, N, word):
    n = 0
    for r in range(N):
        for c in range(N):
            for dr, dc in ALL8:
                e_r, e_c = r + dr * (len(word) - 1), c + dc * (len(word) - 1)
                if not (0 <= e_r < N and 0 <= e_c < N): continue
                if all(grid[r + dr * k][c + dc * k] == word[k] for k in range(len(word))):
                    n += 1
    return n

def make_bk(key, spec, seed_off=0, kind="berburu-kata"):
    wil, prof = key
    N = spec["size"]
    dirs = DIRS_ADIK if prof == "adik" else DIRS_KAKAK
    words = [(i[0], i[1]) for i in spec["items"]]
    for _, w in words: assert len(w) <= N, (w, N)
    pool = "".join(w for _, w in words)
    mult = {}
    for _, w in words: mult[w] = mult.get(w, 0) + 1
    for attempt in range(2000):
        rng = random.Random(SEED + seed_off + attempt)
        grid = [[None] * N for _ in range(N)]
        placements = []
        ok = True
        for wid, w in sorted(words, key=lambda x: -len(x[1])):
            done = False
            for _ in range(600):
                dn = rng.choice(list(dirs)); dr, dc = dirs[dn]
                r = rng.randrange(N); c = rng.randrange(N)
                er, ec = r + dr * (len(w) - 1), c + dc * (len(w) - 1)
                if not (0 <= er < N and 0 <= ec < N): continue
                if all(grid[r + dr * k][c + dc * k] in (None, w[k]) for k in range(len(w))):
                    for k in range(len(w)): grid[r + dr * k][c + dc * k] = w[k]
                    placements.append((wid, w, r, c, dn)); done = True; break
            if not done: ok = False; break
        if not ok: continue
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for r in range(N):
            for c in range(N):
                if grid[r][c] is None:
                    grid[r][c] = rng.choice(pool) if rng.random() < 0.4 else rng.choice(letters)
        if all(count_occ(grid, N, w) == mult[w] for _, w in words):
            break
    else:
        raise RuntimeError(f"gagal {key}")
    order = {p[0]: p for p in placements}
    items = []
    for it in spec["items"]:
        _, w, r, c, dn = order[it[0]]
        dr, dc = dirs[dn]
        items.append(dict(id=it[0], answer=w, text=it[2], explanation=it[3], sourceType=it[4], reference=it[5],
                          start=dict(row=r, column=c), direction=dn, length=len(w),
                          end=dict(row=r + dr * (len(w) - 1), column=c + dc * (len(w) - 1))))
    puz = dict(
        schemaVersion="1.0", puzzleId=f"wilayah-{wil}-{prof}-{kind}",
        title=spec["title"], region=int(wil), profile=prof,
        source=dict(bank=spec["bank"], generator="gen_all.py", seed=SEED + seed_off + attempt,
                    note="Kisi dihasilkan otomatis dari bank materi."),
        grid=dict(rows=N, columns=N, indexBase=0),
        letters=["".join(r) for r in grid], allowedDirections=list(dirs), words=items,
        implementationNotes=[
            "Koordinat memakai indeks mulai dari 0; start adalah huruf pertama kata.",
            "Arah kata dibatasi sesuai profil (Adik: kanan/bawah; Kakak: ditambah diagonal bawah-kanan); tidak ada kata terbalik.",
            "Tiap target muncul tepat sejumlah kemunculannya dalam daftar (umumnya satu kali; kata kembar seperti ZAINAB dua kali) pada kisi di seluruh 8 arah (divalidasi).",
        ],
        status="draft-grid-from-bank; pending visual QA and bank audit",
    )
    g = puz["letters"]; issues = []
    for w in items:
        dr, dc = dirs[w["direction"]]
        s = "".join(g[w["start"]["row"] + dr * k][w["start"]["column"] + dc * k] for k in range(w["length"]))
        if s != w["answer"]: issues.append(f"{w['id']} tidak cocok pada koordinat")
        if count_occ([list(x) for x in g], N, w["answer"]) != mult[w["answer"]]: issues.append(f"{w['id']} jumlah kemunculan tidak sesuai")
    density = sum(len(w["answer"]) for w in items) / (N * N)
    if "intro" in spec: puz["intro"] = spec["intro"]
    puz["validation"] = dict(issues=issues, targetCount=len(items), allTargetsAppearExactlyOnce=not issues,
                             targetLetterShare=round(density, 3))
    return puz

# ------------------------------------------------------------ EKSPOR UNTUK GAME (data-tts.js, data-bk.js)
def export_game(tts, bk, out, bkx=None):
    gt = {}
    for (w, p), puz in tts.items():
        gt[f"{w}-{p}"] = dict(rows=puz["grid"]["rows"], cols=puz["grid"]["columns"], clues=[
            dict(n=c["number"], d=("across" if c["direction"] == "across" else "down"), r=c["row"], c=c["column"], a=c["answer"],
                 t=c["text"], e=c["explanation"], s=c["sourceType"], x=c["reference"]) for c in puz["clues"]])
    gb = {}
    for (w, p), puz in bk.items():
        gb[f"{w}-{p}"] = dict(letters=puz["letters"], words=[
            dict(a=x["answer"], t=x["text"], s=[x["start"]["row"], x["start"]["column"]], e=[x["end"]["row"], x["end"]["column"]],
                 ex=x["explanation"], st=x["sourceType"], rf=x["reference"]) for x in puz["words"]])
    gx = {}
    for (w, p), puz in (bkx or {}).items():
        gx[f"{w}-{p}"] = dict(title=puz["title"], intro=puz["intro"], letters=puz["letters"], words=[
            dict(a=x["answer"], t=x["text"], s=[x["start"]["row"], x["start"]["column"]], e=[x["end"]["row"], x["end"]["column"]],
                 ex=x["explanation"], st=x["sourceType"], rf=x["reference"]) for x in puz["words"]])
    open(f"{out}/data-bkx.js", "w", encoding="utf-8").write(
        "/* Data game Petualangan Cinta Rasul (Misi Khusus Berburu Kata). Dihasilkan otomatis oleh alat/gen_all.py dari alat/bank_data.py (BKX). */\nObject.assign(GAME_DATA.bkx," + json.dumps(gx, ensure_ascii=False) + ");\n")
    open(f"{out}/data-tts.js", "w", encoding="utf-8").write(
        "/* Data game Petualangan Cinta Rasul (TTS). Dihasilkan otomatis oleh alat/gen_all.py dari alat/bank_data.py; jangan edit manual kecuali teks petunjuk/penjelasan. */\nObject.assign(GAME_DATA.tts," + json.dumps(gt, ensure_ascii=False) + ");\n")
    open(f"{out}/data-bk.js", "w", encoding="utf-8").write(
        "/* Data game Petualangan Cinta Rasul (Berburu Kata). Dihasilkan otomatis oleh alat/gen_all.py dari alat/bank_data.py; jangan edit manual kecuali teks petunjuk/penjelasan. */\nObject.assign(GAME_DATA.bk," + json.dumps(gb, ensure_ascii=False) + ");\n")

if __name__ == "__main__":
    os.makedirs(f"{OUT}/tts", exist_ok=True); os.makedirs(f"{OUT}/berburu-kata", exist_ok=True)
    T, B = {}, {}
    for key, spec in TTS.items():
        p = make_tts(key, spec); T[key] = p
        json.dump(p, open(f"{OUT}/tts/wilayah-{key[0]}-{key[1]}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"TTS W{key[0]} {key[1]}: {p['grid']['rows']}x{p['grid']['columns']}, silang={len(p['validation']['crossingCells'])}, masalah={p['validation']['issues']}")
        print("\n".join("   " + r.replace(".", "·") for r in p["solutionGrid"]))
    for key, spec in BK.items():
        p = make_bk(key, spec); B[key] = p
        json.dump(p, open(f"{OUT}/berburu-kata/wilayah-{key[0]}-{key[1]}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"BK  W{key[0]} {key[1]}: {p['grid']['rows']}x{p['grid']['columns']}, kata={len(p['words'])}, masalah={p['validation']['issues']}")
    X = {}
    os.makedirs(f"{OUT}/berburu-kata-misi", exist_ok=True)
    for key, spec in BKX.items():
        p = make_bk(key, spec, seed_off=7000, kind="misi-khusus"); X[key] = p
        json.dump(p, open(f"{OUT}/berburu-kata-misi/wilayah-{key[0]}-{key[1]}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"MISI W{key[0]} {key[1]}: {p['grid']['rows']}x{p['grid']['columns']}, kata={len(p['words'])}, masalah={p['validation']['issues']}")
    export_game(T, B, OUT, X)
