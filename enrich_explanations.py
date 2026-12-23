# -*- coding: utf-8 -*-
"""Enrich questions_data.js with:
1. Full Japanese translations, explanations & trap notes from all 24 session explanation*.html files (grammar_all)
2. Official Shinken EXPLANATION text from extracted *_K.txt files (jan_past 2019-2025 & nov_past 2021-2025)
Never fabricates missing text; preserves existing concise explanation as fallback."""

import glob, json, os, re
from pathlib import Path
from collections import defaultdict
from bs4 import BeautifulSoup

APP_DIR = Path(r"G:\マイドライブ\Document\1stEx\english_drill_app")
ROOT_DIR = Path(r"G:\マイドライブ\Document\1stEx")
JS_PATH = APP_DIR / "questions_data.js"
JAN_K_DIR = Path(r"C:\Users\teacher\.gemini\antigravity\brain\0bbb51e4-2fb5-40c7-8ec2-360ea526108d\scratch\shinken_jan")
NOV_K_DIR = ROOT_DIR / "past_exam_analysis"

def clean(s):
    return re.sub(r"\s+", " ", (s or "")).strip()

def norm_key(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())[:38]

# Load current bank
raw = JS_PATH.read_text(encoding="utf-8")
data = json.loads(raw.replace("window.QUESTION_BANK = ", "", 1).rstrip(";\n "))

before_lens = defaultdict(list)
for q in data:
    before_lens[q["track"]].append(len((q.get("explanation") or "").strip()))

# ==================== 1. Build map from all 24 explanation*.html ====================
html_exp_map = {}  # norm_key(en) -> rich explanation text
for d in sorted(ROOT_DIR.glob("2026*")):
    if not d.is_dir(): continue
    exps = sorted([f for f in os.listdir(d) if re.match(r"^explanation(_\d+)?\.html$", f)])
    if not exps: continue
    soup = BeautifulSoup((d / exps[0]).read_text(encoding="utf-8", errors="ignore"), "html.parser")
    blocks = soup.select(".q-card, .q-block, .q-container")
    for b in blocks:
        en_el = b.select_one(".q-en, .q-sentence-box, .q-sentence, .orig-sentence")
        en_txt = clean(en_el.get_text()) if en_el else ""
        if not en_txt:
            m = re.search(r"【問題文】\s*(.*?)(?:【|①|②|③|④|\(ア\)|$)", clean(b.get_text()))
            en_txt = clean(m.group(1)) if m else ""
        if not en_txt:
            continue
        en_txt = re.sub(r"^\(\d+\)\s*", "", en_txt)
        en_txt = re.sub(r"^【問題英文】\s*", "", en_txt)
        k = norm_key(en_txt)
        if not k or len(k) < 10:
            continue

        # Collect rich sub-elements
        parts = []
        ja_el = b.select_one(".q-ja-box, .ja-trans-box, .ja-trans, .q-trans")
        if ja_el:
            jt = clean(ja_el.get_text())
            if jt:
                parts.append(jt if jt.startswith(("【", "訳")) else f"【和訳】{jt}")
        exp_el = b.select_one(".q-exp, .explanation, .exp-box, .q-detail")
        if exp_el:
            et = clean(exp_el.get_text())
            if et:
                parts.append(et)
        trap_el = b.select_one(".q-trap, .trap-box")
        if trap_el:
            tt = clean(trap_el.get_text())
            if tt:
                parts.append(f"【引っかけ注意】{tt}" if not tt.startswith("【") else tt)

        # Fallback: take full block text stripped of choices if specific selectors missed
        if len(" ".join(parts)) < 35:
            full_t = clean(b.get_text())
            # Strip leading question sentence repetition
            for kw in ["【解説】", "【詳細解説】", "【ポイント】", "【和訳】", "訳：", "正解："]:
                if kw in full_t:
                    idx = full_t.find(kw)
                    cand = full_t[idx:idx+420].strip()
                    if len(cand) > len(" ".join(parts)):
                        parts = [cand]
                    break
            else:
                if len(full_t) > 50:
                    parts = [full_t[:420]]

        rich = "\n".join(parts).strip()
        if len(rich) > 520:
            rich = rich[:517] + "…"
        if k not in html_exp_map or len(rich) > len(html_exp_map[k]):
            html_exp_map[k] = rich

print(f"Indexed {len(html_exp_map)} rich HTML explanations from 24 sessions")

# ==================== 2. Parse official Shinken *_K.txt EXPLANATION blocks ====================
def parse_shinken_k_section(k_path: Path):
    """Extract A 問1..6, B (ア)..(エ), B/C 問1..2 explanation snippets from *_K.txt."""
    if not k_path.exists():
        return {}
    txt = k_path.read_text(encoding="utf-8", errors="ignore")
    # Find Q3 section: usually starts before or at '●EXPLANATION' containing 'A 問１' or '３\n'
    out = {}
    # Find A 問1..6
    # Use full-width or half-width digits
    fw = "０１２３４５６７８９"
    def to_fw(n): return str(n).translate(str.maketrans("0123456789", fw))

    # Locate the Q3 block roughly (between pages containing 大問3 EXPLANATION and 大問4)
    pages = re.split(r"--- Page \d+ ---", txt)
    q3_blob = ""
    for pg in pages[1:]:
        if ("●EXPLANATION" in pg or "ＥＸＰＬＡＮＡＴＩＯＮ" in pg) and any(x in pg for x in ["A\u3000問１", "A 問１", "問１\n", "問１　", "B\u3000（ア）", "B　問１", "C　問１"]):
            # Skip listening/conversation pages
            if "Dialogue" in pg and "問５" not in pg and "問２" not in pg:
                continue
            q3_blob += "\n" + pg
    if not q3_blob:
        q3_blob = txt

    # Helper to extract snippet after a label up to next 問 / B / C / ● / 【
    def grab(patterns):
        for pat in patterns:
            m = re.search(pat, q3_blob)
            if m:
                start = m.start()
                tail = q3_blob[start:start+650]
                # cut at next question marker after first 25 chars
                m_end = re.search(r"(?:\n\s*(?:問\s*[１２３４５６1-6]|[ＢＣBC][\s　]*(?:（ア）|問１)|[（(][イウエ][）)]|●EXPLANATION|４\s*[\n　]))", tail[30:])
                if m_end:
                    tail = tail[:30 + m_end.start()]
                t = clean(tail)
                if len(t) >= 25:
                    return t[:420] + ("…" if len(t) > 420 else "")
        return None

    for n in range(1, 7):
        fn = to_fw(n)
        res = grab([
            rf"(?:^|\n)\s*A?\s*問\s*[{fn}{n}][\s　]*[「“]",
            rf"(?:^|\n)\s*問\s*[{fn}{n}][\s　]+(?![１２３４])",
        ])
        if res:
            out[f"A 問{n}"] = res

    for ch in ["ア", "イ", "ウ", "エ"]:
        res = grab([rf"（\s*{ch}\s*）[\s　]*[^→\n]{{0,35}}→"])
        if res:
            out[f"B ({ch})"] = res

    for sec in ["B", "C"]:
        for n in [1, 2]:
            fn = to_fw(n)
            res = grab([rf"(?:^|\n)\s*(?:{sec}[\s　]*)?問\s*[{fn}{n}][\s　]*「"])
            if res and f"{sec} 問{n}" not in out:
                # only assign if label actually exists nearby
                if sec == "B":
                    out[f"B 問{n}"] = res
                elif sec == "C":
                    out[f"C 問{n}"] = res
    return out

jan_k_maps = {str(y): parse_shinken_k_section(JAN_K_DIR / f"{y}_K.txt") for y in range(2019, 2026)}
nov_k_maps = {str(y): parse_shinken_k_section(NOV_K_DIR / f"{y}_K.txt") for y in range(2021, 2026)}
print("Parsed Shinken Jan K snippets:", {y: len(v) for y, v in jan_k_maps.items()})
print("Parsed Shinken Nov K snippets:", {y: len(v) for y, v in nov_k_maps.items()})

# ==================== 3. Apply enrichment ====================
enriched_grammar = 0
enriched_jan = 0
enriched_nov = 0

for q in data:
    tr = q["track"]
    cur_exp = (q.get("explanation") or "").strip()

    if tr == "grammar_all":
        k = norm_key(q.get("prompt", ""))
        cand = html_exp_map.get(k)
        # Try matching prefix if blanked differently
        if not cand and len(k) >= 16:
            k16 = k[:16]
            for hk, hv in html_exp_map.items():
                if hk.startswith(k16):
                    cand = hv
                    break
        if cand and len(cand) > len(cur_exp) + 15:
            q["explanation"] = cand
            enriched_grammar += 1

    elif tr == "jan_past":
        m = re.match(r"(\d{4})年1月\s+(.+)", q.get("source", ""))
        if m:
            yr, qid = m.group(1), m.group(2).strip()
            snip = jan_k_maps.get(yr, {}).get(qid)
            if snip and len(snip) > len(cur_exp) + 10:
                q["explanation"] = f"{cur_exp}\n【公式解説抜粋】{snip}"
                enriched_jan += 1

    elif tr == "nov_past":
        m = re.match(r"(\d{4})年11月\s+(.+)", q.get("source", ""))
        if m:
            yr, qid = m.group(1), m.group(2).strip()
            qid_norm = re.sub(r"^([ABC])問", r"\1 問", re.sub(r"^([ABC])\(([ア-エ])\)", r"\1 (\2)", qid))
            snip = nov_k_maps.get(yr, {}).get(qid_norm) or nov_k_maps.get(yr, {}).get(qid)
            if snip and len(snip) > len(cur_exp) + 10:
                q["explanation"] = f"{cur_exp}\n【公式解説抜粋】{snip}"
                enriched_nov += 1

JS_PATH.write_text("window.QUESTION_BANK = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"\nEnriched: grammar_all={enriched_grammar}, jan_past={enriched_jan}, nov_past={enriched_nov}")
print(f"New file size: {JS_PATH.stat().st_size / 1024:.1f} KB")

# ==================== 4. Before / After Audit ====================
after_lens = defaultdict(list)
for q in data:
    after_lens[q["track"]].append(len((q.get("explanation") or "").strip()))

print(f"\n{'Track':18s} | {'N':>5s} | {'BeforeAvg':>9s} | {'AfterAvg':>8s} | {'<30 Before->After':>17s}")
print("-" * 70)
for tr in ["grammar_all", "jan_past", "nov_past", "insight_4c", "insight_reorder", "reorder_twin", "insight_twin", "supplement", "blindspot"]:
    bl, al = before_lens[tr], after_lens[tr]
    b_avg = sum(bl) / len(bl)
    a_avg = sum(al) / len(al)
    b_s = sum(1 for x in bl if x < 30)
    a_s = sum(1 for x in al if x < 30)
    print(f"{tr:18s} | {len(al):5d} | {b_avg:9.1f} | {a_avg:8.1f} | {b_s:7d} -> {a_s:<7d}")
