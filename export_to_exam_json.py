# -*- coding: utf-8 -*-
"""Convert repegra's 4,001-question bank (questions_data.js) into strict UTF-8 JSON
files following the user's exam-style JSON schema:
  - examId, gradeId, gradeName, gradeOrder, year, session, totalQuestions, sections[]
  - Each section uses type: "single_choice" with questions[]
  - Each question uses 1-based `answer` (for MCQ), `stem`, `isDialogue`, `options`,
    `translation`, `keyPoint`, `explanation`, `optionNotes` (+ repegra metadata:
    `id`, `unit`, `stars`, `season`, `source`, `questionType`, `classRate`, `classDetail`)
  - Also writes data/manifest.json and data/listening_template.json."""

import json, re
from pathlib import Path
from collections import defaultdict

APP_DIR = Path(r"G:\マイドライブ\Document\1stEx\english_drill_app")
DATA_DIR = APP_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

JS_PATH = APP_DIR / "questions_data.js"
raw_bank = json.loads(
    JS_PATH.read_text(encoding="utf-8").replace("window.QUESTION_BANK = ", "", 1).rstrip(";\n ")
)

TRACK_CONFIG = [
    ("blindspot",       "repegra_blindspot_21",     "high1", "高1", 1, "2026年度", "盲点21",     "1月進研模試 盲点つぶしスペシャル回（21問）"),
    ("supplement",      "repegra_supplement_120",   "high1", "高1", 1, "2026年度", "補強120",    "不足分野・複合ミックス追加問題（120問）"),
    ("insight_twin",    "repegra_insight_twins",    "high1", "高1", 1, "2026年度", "類題1200",   "Insight 最重要300項目 類題（1,200問）"),
    ("reorder_twin",    "repegra_reorder_twins",    "high1", "高1", 1, "2026年度", "整序類題120", "語順整序 類題（120問）"),
    ("jan_past",        "shinken_jan_q3_2019_2025", "high1", "高1", 1, "2019-2025", "1月過去問", "進研模試 高1・1月 第3問（2019〜2025年度）"),
    ("nov_past",        "shinken_nov_q3_2020_2025", "high1", "高1", 1, "2020-2025", "11月過去問", "進研模試 高1・11月 第3問（2020〜2025年度）"),
    ("grammar_all",     "repegra_solved_24sessions","high1", "高1", 1, "2026年度", "既習24回",   "基礎力定着演習 全24回（重複整理済 491問）"),
    ("insight_4c",      "insight_4c_full",          "high1", "高1", 1, "Insight",  "4択全問",    "Insight 4択問題 全収録（1,634問）"),
    ("insight_reorder", "insight_reorder_full",     "high1", "高1", 1, "Insight",  "整序全問",   "Insight 整序問題 全収録（303問）"),
]

def normalize_blank(stem: str) -> str:
    return stem.replace("(　　)", "( )").replace("(　)", "( )")

def split_stem_and_ja(prompt: str):
    """Split prompt into English stem and Japanese translation/hint if newline-separated."""
    s = (prompt or "").strip()
    if "\n" in s:
        lines = [ln.strip() for ln in s.splitlines() if ln.strip()]
        # Detect Japanese-first (reorder) vs English-first (insight_4c)
        if lines[0].startswith("並べかえ："):
            ja = lines[0].replace("並べかえ：", "", 1).strip()
            en = "\n".join(lines[1:])
            return normalize_blank(en), ja
        en = lines[0]
        ja = " ".join(lines[1:]).strip("（）()")
        return normalize_blank(en), ja
    return normalize_blank(s), ""

def extract_field(exp: str, label: str):
    m = re.search(rf"【{label}】([^\n]+)", exp or "")
    return m.group(1).strip() if m else ""

def build_option_notes(options, answer_1based, existing_exp, qtype):
    if qtype != "mcq" or not options:
        return []
    notes = []
    for idx, opt in enumerate(options, 1):
        if idx == answer_1based:
            notes.append(f"{idx}: {opt}（正解）")
        else:
            notes.append(f"{idx}: {opt}（不適）")
    return notes

def detect_dialogue(stem: str) -> bool:
    return ("“" in stem and "”" in stem and stem.count("“") >= 2) or bool(re.search(r"^(?:Man|Woman|A|B|[A-Z][a-z]+)\s*[:：]", stem, re.M))

manifest = {
    "schemaVersion": "1.0",
    "app": "repegra",
    "generatedAt": "2026-12-24",
    "totalQuestions": 0,
    "exams": [],
}

by_track = defaultdict(list)
for q in raw_bank:
    by_track[q["track"]].append(q)

for track, exam_id, grade_id, grade_name, grade_order, year, session, title in TRACK_CONFIG:
    qs_raw = by_track[track]
    # Group questions into sections by unit
    by_unit = defaultdict(list)
    for q in qs_raw:
        by_unit[q.get("unit") or "総合"].append(q)

    sections = []
    total_q = 0
    global_qnum = 1
    for s_idx, (unit, uqs) in enumerate(sorted(by_unit.items(), key=lambda kv: -len(kv[1])), 1):
        sec_questions = []
        for q in uqs:
            qtype = q.get("type", "mcq")
            stem, ja_hint = split_stem_and_ja(q.get("prompt", ""))
            exp_full = (q.get("explanation") or "").strip()
            ja_from_exp = extract_field(exp_full, "和訳") or extract_field(exp_full, "① 完成文")
            translation = ja_hint or ja_from_exp
            key_point = extract_field(exp_full, "② 正解の根拠") or f"単元：{unit}"
            options = q.get("choices") or []
            ans_1 = (int(q["answerIdx"]) + 1) if (qtype == "mcq" and q.get("answerIdx", -1) >= 0) else None
            is_dlg = detect_dialogue(stem)

            q_obj = {
                "id": q["id"],
                "qNum": global_qnum,
                "questionType": qtype,  # "mcq" | "input"
                "stem": stem,
                "isDialogue": is_dlg,
                "options": options if qtype == "mcq" else [],
                "answer": ans_1,
                "answerText": q.get("answerText", ""),
                "translation": translation,
                "keyPoint": key_point[:140],
                "explanation": exp_full,
                "optionNotes": build_option_notes(options, ans_1, exp_full, qtype),
                "source": q.get("source", ""),
                "unit": unit,
                "stars": int(q.get("stars", 2)),
                "season": q.get("season", "jan"),
                "classRate": q.get("classRate"),
                "classDetail": q.get("classDetail"),
            }
            sec_questions.append(q_obj)
            global_qnum += 1
            total_q += 1

        sections.append({
            "id": f"sec{s_idx}",
            "number": s_idx,
            "title": f"セクション{s_idx}：{unit}",
            "instruction": "次の各問について、最も適切なものを1〜4の中から一つ選ぶか、語群を正しく並べかえなさい。",
            "type": "single_choice",
            "questions": sec_questions,
        })

    doc = {
        "examId": exam_id,
        "examType": "reading",
        "gradeId": grade_id,
        "gradeName": grade_name,
        "gradeOrder": grade_order,
        "year": year,
        "session": session,
        "title": title,
        "totalQuestions": total_q,
        "sections": sections,
    }
    out_file = DATA_DIR / f"{exam_id}.json"
    out_file.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # Strict self-validation
    loaded = json.loads(out_file.read_text(encoding="utf-8"))
    actual = sum(len(s["questions"]) for s in loaded["sections"])
    assert actual == loaded["totalQuestions"], f"{exam_id}: {actual} != {loaded['totalQuestions']}"
    for s in loaded["sections"]:
        for qq in s["questions"]:
            if qq["questionType"] == "mcq":
                assert len(qq["options"]) == 4 and 1 <= qq["answer"] <= 4
                assert len(qq["optionNotes"]) == 4

    manifest["totalQuestions"] += total_q
    manifest["exams"].append({
        "examId": exam_id,
        "file": f"data/{exam_id}.json",
        "title": title,
        "year": year,
        "session": session,
        "totalQuestions": total_q,
        "sectionsCount": len(sections),
        "sizeKB": round(out_file.stat().st_size / 1024, 1),
    })
    print(f"OK  {exam_id:26s} | {total_q:4d} Qs | {len(sections):2d} secs | {out_file.stat().st_size/1024:6.1f} KB")

# Also write a ready-to-use listening template JSON matching spec #2
listening_template = {
    "examId": "listening_high1_2025_jan",
    "examType": "listening",
    "gradeId": "high1",
    "gradeName": "高1",
    "gradeOrder": 1,
    "year": "2025年度",
    "session": "1月",
    "title": "2025年度 高1・1月 進研模試 リスニング（テンプレート）",
    "parts": [
        {
            "id": "part1",
            "partNum": 1,
            "title": "Part 1（No.1〜No.5）",
            "instruction": "二人の人物による会話を聞いて、質問の答えとして最も適当なものを1〜4から一つ選びなさい。音声は一度だけ読まれます。",
            "audioUrl": "/media/au7k9m2p4x/high1_2025_jan_part1.mp3",
            "questions": [
                {
                    "qNum": 1,
                    "options": ["選択肢1", "選択肢2", "選択肢3", "選択肢4"],
                    "answer": 1,
                    "script": "Woman: ...\nMan: ...\nQuestion: ...",
                    "scriptJa": "女性：...\n男性：...\n質問：...",
                    "keyPoint": "正解の決め手となるキーフレーズ",
                    "explanation": "放送内容のどの部分から正解が導けるか、ひっかけ選択肢の解説を含めて記述。"
                }
            ]
        }
    ]
}
(DATA_DIR / "listening_template.json").write_text(
    json.dumps(listening_template, ensure_ascii=False, indent=2), encoding="utf-8"
)

(DATA_DIR / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(f"\nALL VALIDATED! manifest.json totalQuestions = {manifest['totalQuestions']}")
