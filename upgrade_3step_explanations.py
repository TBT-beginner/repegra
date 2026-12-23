# -*- coding: utf-8 -*-
"""Upgrade explanations for insight_twin (1,200), supplement (120), and blindspot (21)
into a clean, structured 3-step format:
  ① 完成文（そのまま音読確認に使える）
  ② 正解の根拠（文法・語法ポイント）
  ③ 誤答チェック（他選択肢／整序の組み立て確認）
Idempotent: skips entries already formatted with '【① 完成文】'."""

import json, re
from pathlib import Path
from collections import defaultdict

JS_PATH = Path(r"G:\マイドライブ\Document\1stEx\english_drill_app\questions_data.js")
data = json.loads(JS_PATH.read_text(encoding="utf-8").replace("window.QUESTION_BANK = ", "", 1).rstrip(";\n "))

TARGETS = {"insight_twin", "supplement", "blindspot"}
SEASON_JA = {"nov": "高1・11月模試まで", "jan": "高1・冬〜1月模試", "adv": "高2・記述/共テ準備"}

UNIT_CHECK_HINTS = {
    "時制・完了形": "時間表現（yesterday / ago / since / for / before過去 / by next）と主節の時制を照合する。",
    "受動態": "主語が動作を「する側（能動）」か「される側（受動）」か、また前置詞・進行/完了の語順を確認する。",
    "助動詞": "直後の形（原形 vs have p.p.）と意味（推量・義務・禁止・不必要・後悔）をセットで判定する。",
    "仮定法": "いつの事実に反するか（現在→過去形/were、過去→had p.p.）と主節の would/could の形を合わせる。",
    "不定詞": "to の後ろが原形か、意味上の主語（for/of）・目的語＋to V・後ろに残る前置詞を確認する。",
    "動名詞": "前置詞の直後や慣用表現（used to / look forward to / feel like / worth / mind 等）かを確認する。",
    "分詞・分詞構文": "修飾する名詞・主節の主語を頭に入れて「する（-ing）」か「される（p.p.）」かを判定する。",
    "関係詞": "①カンマの有無 ②先行詞の有無（なければ what） ③後ろが完全文か不完全文か を順にチェックする。",
    "接続詞": "後ろが「S+V の節（接続詞）」か「名詞句（前置詞）」か、また論理関係（因果・逆接・条件）を見る。",
    "比較": "原級（as ~ as）・比較級（than）・最上級（the -est）と、修飾語（much/far 等）のルールを確認する。",
    "代名詞": "単数か複数か、特定か不特定か、2つ（both/either/neither）か3つ以上（all/none/each）かを区別する。",
    "主語と動詞の一致": "修飾語句を除いた「本当の主語」と単複ルール（a number of / the number of / 相関接続詞）を確認する。",
    "否定": "部分否定（not all/both）か全否定か、準否定語（hardly/seldom/little/few）や文頭倒置に注意する。",
    "省略・倒置・強調": "It is ~ that を除いて文が成立するか（強調構文）、否定語・Only・場所句の文頭倒置かを確認する。",
    "疑問文": "間接疑問の語順（疑問詞＋S＋V）になっているか、付加疑問の肯定/否定・時制が一致しているか確認する。",
    "動詞の語法": "自動詞か他動詞か、後ろにとる前置詞（of / from / with / on / to / for）のセットで暗記する。",
    "名詞・数量・前置詞・形容詞・副詞": "可算/不可算、品詞の働き（形容詞 vs 副詞）、前置詞のコアイメージ（期限・継続・手段・方向）を確認する。",
    "熟語・その他": "前置詞・副詞まで含めた1つの塊（コロケーション・句動詞）として声に出して覚える。",
}

def pick_hint(unit: str) -> str:
    for k, v in UNIT_CHECK_HINTS.items():
        if k in unit:
            return v
    return "文構造（S・V・O・C）と前後の品詞・時制・意味のつながりを声に出して確認しよう。"

def build_completed(q: dict) -> str:
    prompt = q.get("prompt", "")
    ans = q.get("answerText", "")
    if q.get("type") == "mcq" and "(　　)" in prompt and ans:
        return prompt.replace("(　　)", ans, 1).replace("（無冠詞）", "∅")
    if q.get("type") == "input" and ans:
        # Replace first "( scrambled )" with answerText
        m = re.sub(r"\(\s*[^()]+\s*\)", ans, prompt.replace("並べかえ：", "").strip(), count=1)
        return m
    return prompt

upgraded = 0
for q in data:
    if q["track"] not in TARGETS:
        continue
    cur = (q.get("explanation") or "").strip()
    if cur.startswith("【① 完成文】"):
        continue

    completed = build_completed(q)
    base_unit = q.get("unit", "")
    ssn_label = SEASON_JA.get(q.get("season", "jan"), "高1・冬〜1月模試")
    stars_str = "★" * int(q.get("stars", 2)) + "☆" * (3 - int(q.get("stars", 2)))
    hint = pick_hint(base_unit)

    if q.get("type") == "mcq" and q.get("choices"):
        aidx = q.get("answerIdx", -1)
        wrongs = [c for i, c in enumerate(q["choices"]) if i != aidx]
        wrong_line = f"他選択肢（{' / '.join(wrongs)}）は不可。{hint}"
    else:
        wrong_line = f"語順のコツ：S＋Vの骨格を先に決め、熟語・前置詞の塊を連結する。{hint}"

    new_exp = (
        f"【① 完成文】{completed}\n"
        f"【② 正解の根拠】{cur}（単元：{base_unit}｜難易度：{stars_str}｜目安：{ssn_label}）\n"
        f"【③ 誤答チェック】{wrong_line}"
    )
    q["explanation"] = new_exp
    upgraded += 1

JS_PATH.write_text("window.QUESTION_BANK = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"Upgraded {upgraded} questions to 3-step explanations! New size: {JS_PATH.stat().st_size / 1024:.1f} KB")

# Final global explanation audit
by_tr = defaultdict(list)
for q in data:
    by_tr[q["track"]].append(len((q.get("explanation") or "").strip()))

print(f"\n{'Track':18s} | {'N':>5s} | {'AvgLen':>6s} | {'MinLen':>6s} | {'<30chars':>8s}")
print("-" * 58)
for tr in ["insight_4c", "insight_twin", "grammar_all", "insight_reorder", "supplement", "reorder_twin", "jan_past", "nov_past", "blindspot"]:
    ls = by_tr[tr]
    print(f"{tr:18s} | {len(ls):5d} | {sum(ls)/len(ls):6.1f} | {min(ls):6d} | {sum(1 for x in ls if x < 30):8d}")
