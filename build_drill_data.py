# -*- coding: utf-8 -*-
import os, json, re, sys
from pathlib import Path
from collections import Counter

APP_DIR = Path(r"G:\マイドライブ\Document\1stEx\english_drill_app")
APP_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, r"G:\マイドライブ\Document\1stEx\winter_course_2026")
import build_jan_package as bjp
import build_master_lists as bml

questions = []
qid_counter = 1

def norm_key(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())[:45]

def estimate_stars(unit, qtype, prompt, ans, exp, track):
    """Carefully rate difficulty 1 (基礎) to 3 (応用) based on structure, length, and trap level."""
    text = f"{unit} {prompt} {ans} {exp}".lower()
    # Explicit high-difficulty markers (★★★)
    if any(k in text for k in [
        "倒置", "連鎖関係", "仮定法過去完了", "without being", "複合関係", "強調構文",
        "had been waiting", "was kept waiting", "found it difficult", "as well as",
        "cannot help", "need -ing", "taken care of", "much more work", "二重否定",
        "否定繰り上げ", "wouldn’t be", "don’t think she will", "make a for b",
        "with which", "whose", "should have", "needn't have", "cannot have", "must have",
        "分詞構文", "非制限用法", ", which", ", who", "not both", "not all", "部分否定",
        "無生物主語", "the + 比較級", "no more than", "but for", "if it had not"
    ]):
        return 3
    # Explicit basic markers (★☆☆)
    if any(k in text for k in [
        "had better not", "ago", "for +", "homework は不可算", "belong to",
        "hold a party", "do 人 a favor", "heavy traffic", "out of order",
        "as far as i know", "feel like", "remember to", "keep -ing", "tell o not to",
        "if it snows", "until the bus", "exciting", "a number of", "so much",
        "say(s)", "another", "in + 時間", "命令文, or", "spend 時間", "used to + 原形"
    ]):
        return 1
    # Ordering / error correction tend to be slightly harder
    if qtype == "input" and len((ans or "").split()) >= 5:
        return 3
    if qtype == "input":
        return 2
    # Default standard (★★☆)
    if track in ("blindspot", "supplement") and any(k in unit for k in ["仮定法", "比較", "否定"]):
        return 2
    return 2

# Load real class accuracy rates from cohort_*_master.json (never fabricate!)
COHORT_RATES = {}
for p in sorted(Path(r"G:\マイドライブ\Document\1stEx").glob("2026*/cohort_*_master.json")):
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        folder = p.parent.name
        qs = d.get("q_stats") or d.get("q_stats_24") or {}
        if isinstance(qs, dict):
            for qk, qv in qs.items():
                if isinstance(qv, dict) and "rate" in qv:
                    tot = qv.get("total", qv.get("n", None))
                    cor = qv.get("correct", None)
                    COHORT_RATES[(folder, str(qk).strip())] = (round(float(qv["rate"]), 1), cor, tot)
    except Exception:
        pass
print(f"Loaded {len(COHORT_RATES)} real question accuracy entries from cohort JSONs")

def estimate_season(track, unit, stars, source=""):
    """Classify target exam season: 'nov' (高1・11月まで) | 'jan' (高1・冬〜1月模試) | 'adv' (高2・記述/共テ)."""
    if track == "nov_past":
        return "nov"
    if track == "blindspot" or track == "jan_past":
        return "jan" if stars <= 2 or "仮定法" not in unit else "adv"
    if stars == 1:
        return "nov"
    if stars == 3 or any(k in unit for k in ["仮定法", "倒置", "省略", "複合"]):
        return "adv"
    return "jan"

def add_q(track, unit, source, prompt, choices, answer_idx, answer_text, explanation, qtype="mcq", stars=None, class_rate=None, class_detail=None, season=None):
    global qid_counter
    if stars is None:
        stars = estimate_stars(unit, qtype, prompt, answer_text, explanation, track)
    if season is None:
        season = estimate_season(track, unit, stars, source)
    questions.append({
        "id": f"q{qid_counter:04d}",
        "track": track,          # blindspot | supplement | insight_twin | jan_past | nov_past | grammar_all | insight_4c | insight_reorder
        "unit": unit,
        "source": source,
        "type": qtype,           # mcq | input
        "stars": int(stars),     # 1 | 2 | 3
        "season": season,        # nov | jan | adv
        "classRate": class_rate, # float % or None (never fabricated)
        "classDetail": class_detail, # e.g. "8/21" or None
        "prompt": prompt,
        "choices": choices,
        "answerIdx": answer_idx,
        "answerText": answer_text,
        "explanation": explanation,
    })
    qid_counter += 1

def parse_choices(ch_str):
    parts = [p.strip() for p in re.split(r"\s*/\s*", ch_str) if p.strip()]
    return [re.sub(r"^[1-4①-④]\s*", "", p).strip() for p in parts]

# ==================== 1. 盲点つぶしスペシャル 21問 ====================
blindspots = [
    ("動名詞（慣用）", "盲点問11 / 19年1月問4", "When I heard the sad news, I could not (　　) for a while.", ["but crying", "but to cry", "help crying", "help to cry"], 2, "cannot help -ing「〜せざるを得ない」。cannot but + 原形 と混同しない。", 3),
    ("否定（部分否定）", "盲点問12 / 23年1月問4", "“Are both of your sisters going to the concert?” “No, not (　　) of them; only the older one.”", ["all", "both", "either", "none"], 1, "2人に対して not both「両方ではない（片方だけ）」。3人以上は not all。", 2),
    ("動詞の語法", "盲点問13 / 21年1月問3", "There is a sign near the entrance. It (　　) “No Photos Allowed.”", ["looks at", "says", "sees", "writes"], 1, "看板・手紙・新聞に「〜と書いてある」は無生物主語 + say(s)。", 1),
    ("代名詞・数量", "盲点問14 / 22年1月問4", "The bus is delayed, so we have to wait (　　) twenty minutes.", ["another", "any", "more", "other"], 0, "another + 数詞 + 複数名詞「さらに〜（あと20分）」。", 1),
    ("時制（副詞節）", "盲点問15 / 19年1月問2", "Let’s stay at the station until the rain (　　).", ["stopped", "stops", "was stopping", "will stop"], 1, "時を表す副詞節（until/when/before）の中は未来のことでも現在形。", 1),
    ("形式目的語 it", "盲点問16 / 19年1月C2", "並べかえ：I found ( difficult / for / it / to / us / agree on ) one plan.", [], -1, "find it difficult for us to agree on ~（形式目的語it＋for O to V）。", "input", "it difficult for us to agree on", 3),
    ("動名詞（慣用）", "盲点問17 / 25年1月B2", "並べかえ：I had ( difficulty / great / in / writing ) the report before Friday.", [], -1, "have (great) difficulty (in) -ing「〜するのに苦労する」。", "input", "great difficulty in writing", 2),
    ("動名詞（受動）", "盲点問21 / 19年1月問5", "My bicycle is broken. It needs (　　) before Monday.", ["being repaired", "repaired", "to repair", "repairing"], 3, "need -ing＝need to be p.p.「〜される必要がある」。", 3),
    ("動名詞（慣用）", "盲点問22 / 24年1月問4", "I’m really tired tonight, so I don’t (　　) cooking dinner.", ["feel like", "hope to", "want to", "would like"], 0, "後ろが -ing なので feel like -ing「〜したい気がする」。", 1),
    ("熟語・接続詞", "盲点問23 / 20年1月問5", "As far as I (　　), the library is open until eight o’clock on weekdays.", ["hear", "know", "see", "think"], 1, "as far as I know「私の知る限り」。", 1),
    ("動詞の語法（状態）", "盲点問24 / 24年1月問3", "This smartphone (　　) to my older brother, not to me.", ["belongs", "is belong", "is belonging", "was belonged"], 0, "belong to ~ は状態動詞。進行形・受動態は不可！", 1),
    ("前置詞", "盲点問25 / 24年1月問5", "Hurry up! The train is leaving (　　) ten minutes.", ["before", "by", "in", "until"], 2, "in + 時間「今から〜後に（経過後）」。", 1),
    ("動名詞（spend）", "盲点問26 / 20年1月Bエ", "並べかえ：We spent ( talking / the evening / about / our trip ).", [], -1, "spend 時間 -ing「〜して時間を過ごす」。", "input", "the evening talking about our trip", 2),
    ("比較（倍数）", "盲点問27 / 比較・倍数", "並べかえ：Ken’s new car uses ( as / gas / as / twice / much ) my old one.", [], -1, "twice as much gas as ~（倍数詞は as の直前）。", "input", "twice as much gas as", 2),
    ("接続詞（命令文）", "盲点問31 / 24年1月問1", "Take an umbrella with you, (　　) you will get wet on the way home.", ["and", "or", "so", "until"], 1, "命令文, or ~「さもないと〜」。", 1),
    ("分詞（知覚動詞）", "盲点問32 / 25年1月問4", "Suddenly, I heard my name (　　) from across the street.", ["call", "called", "calling", "to call"], 1, "名前は「呼ばれる」側 → 過去分詞 called。", 2),
    ("仮定法", "盲点問33 / 仮定法過去", "If I (　　) a bird, I could fly straight to Okinawa today.", ["am", "have been", "were", "will be"], 2, "現在の事実に反する仮定法過去。be動詞は原則 were。", 1),
    ("疑問文（間接疑問）", "盲点問34 / 21年1月問4", "Once you try this game, you’ll see (　　) it is!", ["how fun", "so fun", "such fun", "what fun"], 0, "how + 形容詞 + S + V「それがどんなに楽しいか」。", 2),
    ("時制（条件節）", "盲点問35 / 23年1月問5", "If it (　　) heavily tomorrow morning, the soccer match will be canceled.", ["rain", "rains", "will have rained", "will rain"], 1, "条件の副詞節（if節）は未来のことでも現在形。", 1),
    ("疑問文（間接疑問）", "盲点問36 / 23年1月B1", "並べかえ：Could you tell me ( cost / it / how / will / much ) to fix my watch?", [], -1, "疑問詞 + S + V の語順：how much it will cost。", "input", "how much it will cost", 2),
    ("仮定法", "盲点問37 / 仮定法I wish", "並べかえ：I wish ( could / I / speak ) English more fluently.", [], -1, "I wish S + 助動詞過去形 + 原形。", "input", "I could speak", 1),
]
for item in blindspots:
    if len(item) == 7:
        unit, src, pr, ch, ai, ex, st = item
        add_q("blindspot", unit, src, pr, ch, ai, ch[ai], ex, "mcq", st)
    else:
        unit, src, pr, ch, ai, ex, qt, at, st = item
        add_q("blindspot", unit, src, pr, ch, ai, at, ex, qt, st)

# ==================== 2. 不足分野のオリジナル追加問題（40問） ====================
supplements = [
    # 仮定法 (8問)
    ("仮定法", "追加問題・仮定法1", "If I had more free time, I (　　) learn to play the guitar.", ["can", "will", "would", "would have"], 2, "仮定法過去：If S 過去形, S would + 原形。", 1),
    ("仮定法", "追加問題・仮定法2", "I wish I (　　) harder for the final exam last month.", ["had studied", "have studied", "studied", "would study"], 0, "過去の事実に反する願望：I wish S + had + p.p.。", 2),
    ("仮定法", "追加問題・仮定法3", "If he (　　) the earlier train, he would have arrived on time.", ["caught", "had caught", "has caught", "would catch"], 1, "仮定法過去完了：If S had p.p., S would have p.p.。", 2),
    ("仮定法", "追加問題・仮定法4", "She talks as if she (　　) everything about the accident.", ["knew", "knows", "will know", "has known"], 0, "as if + 仮定法過去「まるで〜知っているかのように」。", 2),
    ("仮定法", "追加問題・仮定法5", "(　　) your help, we could not have finished the project.", ["Because of", "If", "Unless", "Without"], 3, "Without ~＝もし〜がなかったら（仮定法過去完了と呼応）。", 2),
    ("仮定法", "追加問題・仮定法6", "It is high time you (　　) to bed. It’s already past midnight.", ["go", "gone", "went", "will go"], 2, "It is (high) time S + 過去形「そろそろ〜する時間だ」。", 3),
    ("仮定法", "追加問題・仮定法7", "(　　) it not for the Internet, communication would be much slower.", ["Be", "Had", "If", "Were"], 3, "If it were not for ~ の倒置：Were it not for ~。", 3),
    ("仮定法", "追加問題・仮定法8", "If I had not missed the bus, I (　　) late for school yesterday.", ["am not", "was not", "would not be", "would not have been"], 3, "仮定法過去完了の帰結節：would not have been。", 3),
    # 比較 (8問)
    ("比較", "追加問題・比較1", "This bag is (　　) heavier than the one I bought last year.", ["many", "more", "much", "very"], 2, "比較級を強調するのは much / far / even / a lot（very は不可）。", 1),
    ("比較", "追加問題・比較2", "Ken runs (　　) as fast as his older brother.", ["three times", "times three", "as three times", "three time"], 0, "倍数表現：three times as + 原級 + as。", 1),
    ("比較", "追加問題・比較3", "The (　　) you practice, the better you will speak English.", ["more", "most", "much", "very"], 0, "the + 比較級, the + 比較級「〜すればするほど、ますます〜」。", 2),
    ("比較", "追加問題・比較4", "He is (　　) than I am at swimming.", ["good", "better", "best", "well"], 1, "be good at の比較級は better。", 1),
    ("比較", "追加問題・比較5", "This movie is not (　　) interesting as the book.", ["as", "more", "most", "very"], 0, "not as/so + 原級 + as「〜ほど…ではない」。", 1),
    ("比較", "追加問題・比較6", "Tokyo is larger than (　　) city in Japan.", ["all", "any", "any other", "other"], 2, "比較級 + than any other + 単数名詞（最上級相当）。", 2),
    ("比較", "追加問題・比較7", "The weather in Osaka is warmer than (　　) in Sapporo.", ["it", "one", "that", "those"], 2, "比較対象の繰り返しを避ける単数名詞の代用＝that。", 3),
    ("比較", "追加問題・比較8", "She has (　　) ten dollars in her wallet, so she can’t buy the jacket.", ["no less than", "no more than", "not less than", "not more than"], 1, "no more than ~「たった〜しか」（少ない強調）。", 3),
    # 否定 (6問)
    ("否定", "追加問題・否定1", "Not (　　) of the students agreed with the new rule.", ["all", "any", "either", "none"], 0, "3人以上に対する部分否定：Not all of ~（全員が〜なわけではない）。", 2),
    ("否定", "追加問題・否定2", "I can (　　) hear what the speaker is saying because of the noise.", ["almost", "hardly", "nearly", "usually"], 1, "準否定語 hardly「ほとんど〜ない」。", 1),
    ("否定", "追加問題・否定3", "We had (　　) rain last month, so the river is very low.", ["a few", "a little", "few", "little"], 3, "不可算名詞 rain＋否定「ほとんどない」→ little。", 2),
    ("否定", "追加問題・否定4", "He (　　) ever watches TV on weekdays.", ["always", "nearly", "seldom", "very"], 2, "seldom（ほとんど〜ない）。rarely/hardly ever と仲間。", 2),
    ("否定", "追加問題・否定5", "Never (　　) seen such a beautiful sunset in my life.", ["I had", "I have", "had I", "have I"], 3, "否定語が文頭に出ると疑問文の語順（倒置）：Never have I ~。", 3),
    ("否定", "追加問題・否定6", "You should tell him (　　) to be late again.", ["don't", "no", "not", "without"], 2, "不定詞の否定は to の直前に not。", 1),
    # 代名詞・数量 (6問)
    ("代名詞", "追加問題・代名詞1", "I have two pens. One is blue, and (　　) is red.", ["another", "other", "others", "the other"], 3, "2つのうち「残り1つ」＝the other。", 1),
    ("代名詞", "追加問題・代名詞2", "Some people like summer, and (　　) prefer winter.", ["another", "other", "others", "the other"], 2, "不特定の「ほかの人々」＝others（some ~, others ...）。", 2),
    ("代名詞", "追加問題・代名詞3", "(　　) of the three books is very useful for beginners.", ["All", "Both", "Each", "Every"], 2, "of の後ろを取れて単数動詞 is と呼応するのは Each。", 2),
    ("代名詞", "追加問題・代名詞4", "(　　) students in our school take the bus every morning.", ["Almost", "Almost of", "Most", "Most of"], 2, "無冠詞の名詞を直接修飾するのは Most（Almost は不可）。", 1),
    ("代名詞", "追加問題・代名詞5", "Could you show me (　　) pair of shoes? These are too small.", ["another", "other", "others", "the others"], 0, "不特定の「別のもう1つ」＝another。", 1),
    ("代名詞", "追加問題・代名詞6", "There are five students here. Two are boys, and (　　) are girls.", ["another", "other", "others", "the others"], 3, "特定された「残りの全員」＝the others。", 2),
    # 疑問文・時条件の副詞節 (6問)
    ("疑問文", "追加問題・疑問1", "Do you know (　　) to the nearest station?", ["how can I get", "how I can get", "how do I get", "what I can get"], 1, "間接疑問文の語順：疑問詞 + S + V。", 1),
    ("疑問文", "追加問題・疑問2", "Could you tell me (　　) yesterday?", ["what happened", "what did happen", "did what happen", "happened what"], 0, "what が主語のときは語順がそのまま：what happened。", 3),
    ("疑問文", "追加問題・疑問3", "Please call me as soon as you (　　) at the airport.", ["arrive", "arrived", "will arrive", "are arriving"], 0, "as soon as 節（時の副詞節）は現在形で未来を表す。", 1),
    ("疑問文", "追加問題・疑問4", "You can’t play video games until you (　　) your homework.", ["finish", "finished", "have finish", "will finish"], 0, "until 節（時の副詞節）は現在形。", 1),
    ("疑問文", "追加問題・疑問5", "I’m not sure if it (　　) tomorrow.", ["rain", "rains", "will rain", "rained"], 2, "名詞節の if「〜かどうか」は未来なら will を使う！（超重要引っかけ）", 3),
    ("疑問文", "追加問題・疑問6", "(　　) is your new apartment like?", ["How", "What", "Where", "Which"], 1, "What is A like?「Aはどんな様子ですか」。How と混同注意！", 2),
    # 動詞語法・状態動詞・動名詞慣用 (6問)
    ("動詞の語法", "追加問題・語法1", "Ken strongly (　　) his father in both looks and personality.", ["resembles", "resembles to", "is resembling", "resembled to"], 0, "resemble は他動詞・状態動詞（to 不要・進行形不可）。", 2),
    ("動詞の語法", "追加問題・語法2", "Water (　　) of hydrogen and oxygen.", ["consists", "is consisted", "is consisting", "consist"], 0, "consist of ~「〜から成る」は自動詞・状態動詞（受動態・進行形不可）。", 2),
    ("動詞の語法", "追加問題・語法3", "I look forward to (　　) from you soon.", ["hear", "heard", "hearing", "be heard"], 2, "look forward to の to は前置詞 → 後ろは -ing。", 1),
    ("動詞の語法", "追加問題・語法4", "My father suggested (　　) by train instead of driving.", ["go", "going", "to go", "went"], 1, "suggest は動名詞のみ目的語にとる（suggest to V 不可）。", 2),
    ("動詞の語法", "追加問題・語法5", "It is worth (　　) that museum at least once.", ["to visit", "visit", "visited", "visiting"], 3, "be worth -ing「〜する価値がある」。", 2),
    ("動詞の語法", "追加問題・語法6", "The bad weather prevented us from (　　) soccer.", ["play", "played", "playing", "to play"], 2, "prevent O from -ing「Oが〜するのを妨げる」。", 2),
]
for unit, src, pr, ch, ai, ex, st in supplements:
    add_q("supplement", unit, src, pr, ch, ai, ch[ai], ex, "mcq", st)

# Add 80 extra mixed-difficulty supplement questions (total supplement = 120!)
sys.path.insert(0, str(APP_DIR))
from supplement_extra_80 import EXTRA_SUPPLEMENTS_80
for item in EXTRA_SUPPLEMENTS_80:
    unit, src, pr, ch, ai, ex, qt, *rest = item
    if qt == "mcq":
        st = rest[0]
        add_q("supplement", unit, src, pr, ch, ai, ch[ai], ex, "mcq", st)
    else:
        at, st = rest
        add_q("supplement", unit, src, pr, ch, ai, at, ex, "input", st)

# ==================== 3. 高1・1月 進研模試 第3問（2019〜2025・62問） ====================
for yr, pts, qs in bjp.shinken_jan_q3:
    for qid, cat, st, ch, an, pt in qs:
        st_clean = re.sub(r"<[^>]+>", "", st)
        unit = cat.split("/")[0].replace("誤文訂正", "").replace("整序", "").strip() or cat
        if ch.startswith("1 "):
            clist = parse_choices(ch)
            m = re.match(r"^([1-4])\s*", an)
            aidx = int(m.group(1)) - 1 if m else 0
            add_q("jan_past", unit, f"{yr}年1月 {qid}", st_clean, clist, aidx, an, pt, "mcq")
        else:
            ans_clean = an.split("→")[-1].strip() if "→" in an else an
            add_q("jan_past", unit, f"{yr}年1月 {qid}", st_clean, [], -1, ans_clean, f"正解：{an} ｜ {pt}", "input")

# ==================== 4. 高1・11月 進研模試 第3問（2020〜2025・全50小問） ====================
nov_all = [
    # 2020 (11)
    ("動名詞", "2020年11月 A問1", "In a few months, you’ll get used (　　) alone.", ["lived", "living", "to live", "to living"], 3, "get used to -ing「〜に慣れる」。", 2),
    ("受動態", "2020年11月 A問2", "We will go shopping in Lucy’s car tomorrow because our car (　　) yet.", ["hasn’t been repaired", "hasn’t been repairing", "hasn’t repaired", "wasn’t repairing"], 0, "現在完了の受動態＋yet。", 2),
    ("助動詞", "2020年11月 A問3", "“Is that Mike over there?” “That (　　) be Mike. He is still in New York.”", ["can’t", "may", "must", "should"], 0, "can’t be ~「〜のはずがない」。", 1),
    ("動名詞", "2020年11月 A問4", "The bus was delayed 15 minutes this morning. I kept (　　) until it came.", ["to wait", "wait", "waited", "waiting"], 3, "keep -ing「〜し続ける」。", 1),
    ("関係詞", "2020年11月 A問5", "I visited an old man (　　) house was very large.", ["that", "who", "whom", "whose"], 3, "所有格の関係代名詞 whose。", 2),
    ("時制・接続詞", "2020年11月 B(ア)", "誤文訂正：I have taken piano lessons in Japan from I was 3 years old.", [], -1, "from → since（完了形＋節）。", "input", "since", 1),
    ("時制・完了形", "2020年11月 B(イ)", "誤文訂正：I play the piano almost every day before I came here.", [], -1, "play → played（before過去）。", "input", "played", 1),
    ("動名詞", "2020年11月 B(ウ)", "誤文訂正：I don’t want to stop to practice the piano.", [], -1, "to practice → practicing（stop -ing）。", "input", "practicing", 2),
    ("接続詞", "2020年11月 B(エ)", "誤文訂正：I wonder that you offer lessons even for only six months or not.", [], -1, "that → whether（or if）。", "input", "whether", 2),
    ("不定詞・疑問文", "2020年11月 C問1", "並べかえ：I want ( know / let / to / what time / me / will be / you ) fine for you.", [], -1, "want O to V＋let O 原形＋間接疑問。", "input", "you to let me know what time will be", 3),
    ("代名詞・数量", "2020年11月 C問2", "並べかえ：there ( before / are / days / of / only a few / the end / the year )!", [], -1, "there are only a few days before the end of the year", "input", "are only a few days before the end of the year", 2),
    # 2021 (11)
    ("動詞の語法", "2021年11月 A問1", "Friday is usually the best time to (　　) a party.", ["bring", "hold", "open", "take"], 1, "hold a party（パーティーを開く）。", 1),
    ("分詞・分詞構文", "2021年11月 A問2", "In recent years, the number of people (　　) to the countryside is increasing.", ["are moved", "are moving", "moves", "moving"], 3, "名詞を後ろから修飾する現在分詞。", 2),
    ("関係詞", "2021年11月 A問3", "The woman (　　) I had thought was a clerk turned out to be a customer.", ["what", "which", "who", "whom"], 2, "連鎖関係代名詞（挿入 I had thought を除く）。", 3),
    ("形容詞・語法", "2021年11月 A問4", "The price of the old furniture was so (　　) that I could afford to buy it.", ["expensive", "high", "low", "short"], 2, "price は low / high で表す。", 2),
    ("助動詞", "2021年11月 A問5", "You (　　) drink coffee this late at night.", ["had better not", "had better not to", "had not better", "had not better to"], 0, "had better not + 原形。", 1),
    ("動詞の語法", "2021年11月 B(ア)", "誤文訂正：I am belonging to the baseball team at my high school.", [], -1, "am belonging → belong（状態動詞）。", "input", "belong", 1),
    ("時制・完了形", "2021年11月 B(イ)", "誤文訂正：I played baseball since I was 5 years old.", [], -1, "played → have played（since節）。", "input", "have played", 1),
    ("前置詞", "2021年11月 B(ウ)", "誤文訂正：Takamatsu is also famous by udon noodles.", [], -1, "famous by → famous for。", "input", "famous for", 1),
    ("接続詞", "2021年11月 B(エ)", "誤文訂正：I like ramen, so I like udon better than ramen.", [], -1, "so → but（逆接）。", "input", "but", 1),
    ("関係詞", "2021年11月 C問1", "並べかえ：I was impressed ( the / talked / with / the speaker / way / to ) the audience.", [], -1, "be impressed with＋the way S+V。", "input", "with the way the speaker talked to", 3),
    ("動詞の語法", "2021年11月 C問2", "並べかえ：( becoming / are / from / high costs / wind power / preventing ) a more commonly used energy source.", [], -1, "prevent O from -ing。", "input", "High costs are preventing wind power from becoming", 3),
    # 2022 (7)
    ("時制・完了形", "2022年11月 A問1", "When I found out Ken could not come, I (　　) for him for over an hour.", ["had been waiting", "have been waiting", "waited", "was waiting"], 0, "過去のある時点までの継続＝過去完了進行形。", 3),
    ("分詞・受動態", "2022年11月 A問2", "We (　　) his violin performance that day.", ["satisfied", "satisfied with", "were satisfied", "were satisfied with"], 3, "be satisfied with ~。", 2),
    ("疑問文・副詞", "2022年11月 A問3", "“Hurry up! We’ll be late for the movie.” “All right, how (　　) will it start?”", ["fast", "long", "quickly", "soon"], 3, "how soon「あとどのくらいで」。", 2),
    ("動詞の語法", "2022年11月 A問4", "This new computer will (　　) you to check the data more easily.", ["enable", "let", "manage", "take"], 0, "enable O to V。", 2),
    ("主語と動詞の一致", "2022年11月 A問5", "(　　) of the three participants in the speech contest from this school is likely to win a medal.", ["All", "Both", "Each", "Every"], 2, "単数動詞 is ＋ of の後ろに置ける Each。", 2),
    ("受動態", "2022年11月 B問1", "並べかえ：Nara ( for / many tourists / is / to / known ) its historical buildings.", [], -1, "be known to 人 for 理由。", "input", "is known to many tourists for", 2),
    ("疑問文", "2022年11月 B問2", "並べかえ：“Could you tell me ( was / in / her performance / like / what ) the musical?”", [], -1, "what ~ is like の間接疑問語順。", "input", "what her performance was like in", 3),
    # 2023 (7)
    ("時制・副詞", "2023年11月 A問1", "That car accident happened two hours (　　).", ["ago", "by", "long", "past"], 0, "過去形 + 時間 + ago。", 1),
    ("分詞・動詞語法", "2023年11月 A問2", "I’m really sorry to keep you (　　) so long.", ["to wait", "wait", "waited", "waiting"], 3, "keep + O + -ing。", 1),
    ("熟語・前置詞", "2023年11月 A問3", "One of the copy machines on the second floor is out of (　　).", ["danger", "job", "order", "touch"], 2, "out of order（故障して）。", 1),
    ("不定詞", "2023年11月 A問4", "I am (　　) have access to the library.", ["enough fortunate to", "enough to fortunate", "fortunate enough to", "fortunate to enough"], 2, "形容詞 + enough to V。", 1),
    ("動詞の語法", "2023年11月 A問5", "He asked me if I could (　　) him a favor.", ["catch", "do", "make", "take"], 1, "do 人 a favor。", 1),
    ("名詞・数量", "2023年11月 B問1", "並べかえ：There ( absent / children / from / lots / were / of ) class today.", [], -1, "were lots of children absent from", "input", "were lots of children absent from", 2),
    ("関係詞", "2023年11月 B問2", "並べかえ：Just ( you’re / pay / doing / to / what / attention ).", [], -1, "pay attention to what you’re doing", "input", "pay attention to what you’re doing", 2),
    # 2024 (7)
    ("関係詞", "2024年11月 A問1", "These are the tools (　　) he made the doghouse.", ["that", "which", "with that", "with which"], 3, "make A with tools → with which。", 3),
    ("不定詞・動名詞", "2024年11月 A問2", "Please remember (　　) out the garbage tomorrow morning.", ["take", "taken", "taking", "to take"], 3, "remember to V。", 1),
    ("受動態", "2024年11月 A問3", "As usual, the camping class (　　) over two days and one night.", ["will be held", "will be holding", "will have held", "will hold"], 0, "未来の受動態。", 2),
    ("代名詞・数量", "2024年11月 A問4", "(　　) teachers agree that teaching a small group of students is easier.", ["Almost", "Almost of", "Most", "Most of"], 2, "無冠詞名詞の前＝Most。", 1),
    ("動詞の語法", "2024年11月 A問5", "I cannot (　　) the noise from the busy street.", ["deal", "pay", "see", "stand"], 3, "cannot stand ~（我慢できない）。", 2),
    ("疑問文・動名詞", "2024年11月 B問1", "並べかえ：I don’t know ( being / got into / how / the boy / the room / without ) noticed by anyone.", [], -1, "間接疑問＋without being p.p.。", "input", "how the boy got into the room without being", 3),
    ("比較・不定詞", "2024年11月 B問2", "並べかえ：The professor advised the college students ( as / as / books / many / possible / read / to ).", [], -1, "advise O to V＋as many ~ as possible。", "input", "to read as many books as possible", 2),
    # 2025 (7)
    ("時制・完了形", "2025年11月 A問1", "It is 2025. It (　　) a quarter of a century since the 21st century began.", ["has been", "has passed", "passed", "was"], 0, "It has been + 期間 + since S+V過去。", 2),
    ("比較", "2025年11月 A問2", "My old car uses (　　) that new model.", ["as much gas as twice", "as much twice gas as", "as twice much gas as", "twice as much gas as"], 3, "倍数詞 twice は as の直前。", 2),
    ("前置詞", "2025年11月 A問3", "Please boil the eggs (　　) ten minutes.", ["by", "during", "for", "until"], 2, "for + 具体的な時間。", 1),
    ("名詞・数量", "2025年11月 A問4", "I have (　　) homework to do today.", ["so many", "so much", "such a", "such as"], 1, "homework は不可算名詞。", 1),
    ("形容詞・語法", "2025年11月 A問5", "The traffic was very (　　). The cars were lined up bumper to bumper.", ["crowded", "full", "heavy", "strong"], 2, "heavy traffic。", 1),
    ("不定詞", "2025年11月 B問1", "並べかえ：Music ( enjoyable / our life / helps / make / to ).", [], -1, "helps to make our life enjoyable", "input", "helps to make our life enjoyable", 2),
    ("接続詞", "2025年11月 B問2", "並べかえ：I ( give / don’t / it / she / think / to / will ) her niece.", [], -1, "否定繰り上げ I don’t think S+V。", "input", "don’t think she will give it to", 3),
]
for item in nov_all:
    if len(item) == 7:
        unit, src, pr, ch, ai, ex, st = item
        add_q("nov_past", unit, src, pr, ch, ai, ch[ai], ex, "mcq", st)
    else:
        unit, src, pr, ch, ai, ex, qt, at, st = item
        add_q("nov_past", unit, src, pr, ch, ai, at, ex, qt, st)

# ==================== 5. これまでの全24回 既習文法問題（重複除去・全収録） ====================
seen_norm = set()
# Pre-seed with prompt keys only inside grammar_all so past exams stay intact
for r in bml.records:
    en = (r.get("en") or "").strip()
    ans = (r.get("ans") or "").replace("正解：", "").strip()
    if not en or len(en) < 10:
        continue
    k = norm_key(en)
    if k in seen_norm:
        continue
    seen_norm.add(k)
    # Hide answer inside "( ans )" if leaked by newer 1217-1224 schema
    prompt = en
    ans_clean = re.sub(r"^[①-④1-4]\s*", "", ans).strip()
    if ans_clean and re.search(r"\(\s*" + re.escape(ans_clean) + r"\s*\)", prompt, re.I):
        prompt = re.sub(r"\(\s*" + re.escape(ans_clean) + r"\s*\)", "(　　)", prompt, count=1, flags=re.I)
    # Strip trailing choices from raw snippets if any
    ins = (r.get("insight") or "").strip()
    exp = f"単元：{r['unit']} ｜ {ins}" if ins else f"単元：{r['unit']}"
    # Lookup real class rate if available
    qdigits = re.search(r"(\d+)", r.get("qnum", ""))
    c_rate, c_detail = None, None
    if qdigits:
        entry = COHORT_RATES.get((r.get("folder", ""), qdigits.group(1)))
        if entry:
            c_rate, cor, tot = entry
            if cor is not None and tot is not None:
                c_detail = f"{cor}/{tot}"
    add_q("grammar_all", r["unit"], f"{r['label']} {r['qnum']}", prompt, [], -1, ans_clean or ans, exp, "input", class_rate=c_rate, class_detail=c_detail)

# ==================== 6. Insight 全問インポート（4択 1,635問 ＋ 整序 357問） ====================
INSIGHT_JSON = Path(r"G:\マイドライブ\Document\1stEx\insight_database\insight_database.json")
if INSIGHT_JSON.exists():
    idb = json.loads(INSIGHT_JSON.read_text(encoding="utf-8"))
    ch_titles = {int(c["chapter_num"]): c["title"] for c in idb.get("chapters", []) if str(c.get("chapter_num", "")).isdigit()}
    diff_map = {}
    for qm in idb.get("questions", []):
        qnum_k = str(qm.get("qnum", "")).strip()
        df = str(qm.get("difficulty", "")).strip()
        if qnum_k and df:
            if any(k in df for k in ["基本", "基礎", "1"]):
                diff_map[qnum_k] = 1
            elif any(k in df for k in ["発展", "応用", "難", "3"]):
                diff_map[qnum_k] = 3
            else:
                diff_map[qnum_k] = 2

    def map_insight_stars(qnum, qtype, unit, text):
        s = diff_map.get(str(qnum).strip())
        if s:
            return s
        return estimate_stars(unit, qtype, text, "", "", "insight")

    ins_4c_cnt = 0
    for row in idb.get("four_choice_questions", []):
        en = (row.get("english_question") or "").strip()
        chs = [str(row.get(f"choice_{i}") or "").strip() for i in range(1, 5)]
        corr = row.get("correct_choice")
        if not en or any(not c for c in chs) or not str(corr).isdigit():
            continue
        cidx = int(corr) - 1
        if not (0 <= cidx < 4):
            continue
        chnum = row.get("chapter_num")
        unit = ch_titles.get(int(chnum), f"第{chnum}章") if str(chnum).isdigit() else "Insight総合"
        qnum = str(row.get("qnum", "")).strip()
        ja = (row.get("japanese_text") or "").strip()
        exp = (row.get("explanation") or "").strip()
        dist = (row.get("distractor_explanation") or "").strip()
        full_exp = f"【和訳】{ja}\n{exp}" + (f"\n{dist}" if dist else "")
        prompt = f"{en}" + (f"\n（{ja}）" if ja else "")
        add_q(
            "insight_4c",
            unit,
            f"Insight In.{qnum}",
            prompt,
            chs,
            cidx,
            chs[cidx],
            full_exp[:480],
            "mcq",
            stars=map_insight_stars(qnum, "mcq", unit, en),
        )
        ins_4c_cnt += 1

    ins_ro_cnt = 0
    for row in idb.get("reorder_questions", []):
        scr = (row.get("scrambled_words") or "").strip()
        ans = (row.get("english_answer") or "").strip()
        if not scr or not ans:
            continue
        qnum = str(row.get("qnum", "")).strip()
        raw_ch = re.sub(r"精選英作文\s*\d+\s*|QR.*$", "", str(row.get("chapter_title") or "")).strip()
        unit = raw_ch or "Insight整序"
        ja = (row.get("japanese_text") or "").strip()
        prompt = f"並べかえ：{ja}\n{scr}" if ja else f"並べかえ：{scr}"
        add_q(
            "insight_reorder",
            unit,
            f"Insight 整序 In.{qnum}",
            prompt,
            [],
            -1,
            ans,
            f"【和訳】{ja} ｜ 正解：{ans}",
            "input",
            stars=map_insight_stars(qnum, "input", unit, ans),
        )
        ins_ro_cnt += 1
    print(f"Imported Insight: 4-choice={ins_4c_cnt}, reorder={ins_ro_cnt}")

# ==================== 7. Insight 類題 Batch 1-20（最重要300項目 × 4題 ＝ 1,200問） ====================
import importlib
ALL_TWINS = []
for bnum in range(1, 21):
    mod = importlib.import_module(f"twins_batch{bnum}")
    ALL_TWINS.extend(getattr(mod, f"BATCH_{bnum}_TWINS"))
for unit, src, pr, ch, ai, ex, st, ssn in ALL_TWINS:
    add_q("insight_twin", unit, src, pr, ch, ai, ch[ai], ex, "mcq", stars=st, season=ssn)
print(f"Imported Insight Twins Batch 1-20: {len(ALL_TWINS)} questions")

# ==================== 8. 整序問題 類題（120問・決定論的シャッフル＋語数一致保証） ====================
import random
from reorder_twins import REORDER_TWINS_120
rng = random.Random(20261223)
ro_cnt = 0
for unit, src, ja, pre, ans_ph, suf, ex, st, ssn in REORDER_TWINS_120:
    words = ans_ph.split()
    scr = words[:]
    if len(scr) >= 2:
        for _ in range(10):
            rng.shuffle(scr)
            if scr != words:
                break
    prompt = f"並べかえ：{ja}\n{pre}( {' / '.join(scr)} ){suf}"
    full_exp = f"完成文：{pre}{ans_ph}{suf}\nポイント：{ex}"
    add_q("reorder_twin", unit, src, prompt, [], -1, ans_ph, full_exp, "input", stars=st, season=ssn)
    ro_cnt += 1
print(f"Imported Reorder Twins: {ro_cnt} questions")

out_js = APP_DIR / "questions_data.js"
out_js.write_text("window.QUESTION_BANK = " + json.dumps(questions, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(f"Wrote {out_js} ({out_js.stat().st_size / 1024:.1f} KB) with {len(questions)} TOTAL questions!")
print("By track:", Counter(q["track"] for q in questions))
print("By stars:", sorted(Counter(q["stars"] for q in questions).items()))
print("By season:", Counter(q["season"] for q in questions))
print("With real classRate:", sum(1 for q in questions if q["classRate"] is not None))
