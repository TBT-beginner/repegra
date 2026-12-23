# -*- coding: utf-8 -*-
"""Batch 1: 15 highest-priority Insight items x 4 genuinely distinct twin questions = 60 Qs.
Targeted at High-1 January Shinken mock & December student weak points."""

BATCH_1_TWINS = [
    # 1. In.007-2 単純過去 vs 現在完了 (4)
    ("時制・完了形", "In.007-2 類題1", "My aunt (　　) in Sendai for five years before she moved to Fukuoka.", ["has lived", "is living", "lived", "lives"], 2, "before she moved（過去の一点）より前の期間がすでに完結 → 単純過去形 lived。", 2, "jan"),
    ("時制・完了形", "In.007-2 類題2", "Ken (　　) soccer every afternoon before he hurt his knee last spring.", ["has played", "played", "plays", "will play"], 1, "last spring の怪我以前で終わった過去の習慣 → 単純過去形 played。", 2, "jan"),
    ("時制・完了形", "In.007-2 類題3", "It (　　) ten years since my grandfather retired from the bank.", ["has been", "is being", "was", "will be"], 0, "It has been + 期間 + since S+V過去「〜してから…年たつ」。", 2, "jan"),
    ("時制・完了形", "In.007-2 類題4", "I (　　) my wallet yesterday, and I still haven’t found it.", ["have lost", "lose", "lost", "was losing"], 2, "明確な過去を表す副詞 yesterday があるため前半は単純過去 lost。", 1, "nov"),

    # 2. In.016-1 現在完了進行形 / 過去完了 (4)
    ("時制・完了形", "In.016-1 類題1", "You look tired. How long (　　) for the exam today?", ["are you studying", "did you study", "have you been studying", "were you studying"], 2, "今も続いている動作の期間「どれくらい勉強し続けているの？」→ 現在完了進行形。", 2, "jan"),
    ("時制・完了形", "In.016-1 類題2", "By the time we reached the theater, the movie (　　) already started.", ["had", "has", "is", "was"], 0, "reached（過去）よりさらに前に完了 → 過去完了 had already started。", 2, "jan"),
    ("時制・完了形", "In.016-1 類題3", "When Mom called me, I (　　) my room for almost an hour.", ["had been cleaning", "have been cleaning", "am cleaning", "clean"], 0, "過去のある時点（called）まで続いていた動作 → 過去完了進行形。", 3, "jan"),
    ("時制・完了形", "In.016-1 類題4", "She (　　) to Hokkaido twice since she entered high school.", ["had been", "has been", "has gone", "went"], 1, "since節と結びつく現在完了の経験「行ったことがある」→ has been to。", 1, "nov"),

    # 3. In.033 進行形の受動態 (4)
    ("受動態", "In.033 類題1", "Please use the stairs. The elevator (　　) right now.", ["is fixing", "is being fixed", "fixes", "has fixed"], 1, "「今まさに修理されている最中」→ 進行形の受動態 is being fixed。", 2, "jan"),
    ("受動態", "In.033 類題2", "A new library (　　) across the street from our school at present.", ["is building", "is built", "is being built", "was built"], 2, "at present（現在）＋建てられている最中 → is being built。", 2, "jan"),
    ("受動態", "In.033 類題3", "When I visited the factory last week, new robots (　　) tested.", ["are", "are being", "were", "were being"], 3, "last week の時点で「テストされている最中だった」→ 過去進行形の受動態。", 3, "jan"),
    ("受動態", "In.033 類題4", "As usual, the school sports festival (　　) next Friday.", ["will be held", "will be holding", "will have held", "will hold"], 0, "行事は「開催される」側なので未来の受動態 will be held。", 1, "nov"),

    # 4. In.070系 had better not + 原形 (4)
    ("助動詞", "In.070 類題1", "It’s starting to snow heavily. You had better (　　) out tonight.", ["not go", "not to go", "to not go", "don’t go"], 0, "had better の否定は had better not + 動詞の原形。", 1, "nov"),
    ("助動詞", "In.070 類題2", "Your throat sounds bad. You (　　) drink iced water right now.", ["had better not", "had better not to", "had not better", "had not better to"], 0, "2024年1月型：had better を1つの助動詞と見て後ろに not。", 1, "jan"),
    ("助動詞", "In.070 類題3", "We (　　) hurry if we don’t want to miss the last train.", ["had better", "had better to", "better had", "have better"], 0, "had better + 動詞の原形「〜した方がよい」。to は不要。", 1, "nov"),
    ("助動詞", "In.070 類題4", "You had better not (　　) your teacher about the surprise party.", ["telling", "told", "tell", "to tell"], 2, "had better not の直後は必ず動詞の原形 tell。", 1, "nov"),

    # 5. In.103 不定詞＋前置詞 (4)
    ("不定詞", "In.103 類題1", "I’m looking for a quiet room (　　).", ["to study", "to study at", "to study in", "to studying in"], 2, "study in a quiet room → 前置詞 in を残す。", 2, "jan"),
    ("不定詞", "In.103 類題2", "Do you have a pen (　　)? My ink just ran out.", ["to write", "to write on", "to write with", "to writing with"], 2, "道具 pen で書く＝write with a pen。paper なら write on。", 2, "jan"),
    ("不定詞", "In.103 類題3", "Moving to a new town is hard when you have no one (　　).", ["to talk", "to talk with", "to talking", "talked with"], 1, "talk with no one → 前置詞 with が必須。", 2, "jan"),
    ("不定詞", "In.103 類題4", "There weren’t enough chairs (　　) at the hall yesterday.", ["to sit", "to sit on", "sit on", "sitting on"], 1, "sit on a chair（椅子に座る）→ 前置詞 on を落とさない。", 2, "jan"),

    # 6. In.118 tell / ask / warn O (not) to do (4)
    ("不定詞", "In.118 類題1", "The doctor advised my father (　　) less salt every day.", ["eat", "eating", "to eat", "eats"], 2, "advise + O + to V「Oに〜するよう助言する」。", 1, "nov"),
    ("不定詞", "In.118 類題2", "My mother warned me (　　) my bicycle too fast in the rain.", ["don’t ride", "not ride", "not to ride", "to not riding"], 2, "warn + O + not to V「Oに〜しないよう警告する」。", 2, "jan"),
    ("不定詞", "In.118 類題3", "The heavy snow enabled the kids (　　) a huge snowman.", ["build", "building", "built", "to build"], 3, "enable + O + to V「Oが〜できるようにする」。", 2, "jan"),
    ("不定詞", "In.118 類題4", "How many times have I told you (　　) the refrigerator door open?", ["leave not", "not leave", "not to leave", "to leave not"], 2, "2024年1月B1型：tell O not to V。", 2, "jan"),

    # 7. In.152-1 be/get used to -ing vs used to + 原形 (4)
    ("動名詞", "In.152-1 類題1", "After living in Tokyo for a year, Yuta is now used to (　　) crowded trains.", ["ride", "riding", "rode", "to ride"], 1, "be used to -ing「〜するのに慣れている」。", 2, "jan"),
    ("動名詞", "In.152-1 類題2", "It took me two weeks to get used to (　　) up at six every morning.", ["get", "getting", "got", "to get"], 1, "get used to -ing「〜するのに慣れる」。get も be と同じ仲間！", 2, "jan"),
    ("助動詞", "In.152-1 類題3", "There (　　) be a small bookstore on this corner ten years ago.", ["is used to", "used to", "was used to", "got used to"], 1, "後ろが原形 be なので「かつて〜があった」＝used to + 原形。", 2, "jan"),
    ("動名詞", "In.152-1 類題4", "This solar panel is used (　　) electricity for the school.", ["generate", "generating", "to generate", "to generating"], 2, "モノが主語の受動態「〜するために使われる」＝be used to + 原形！（引っかけ）", 3, "adv"),

    # 8. In.174-2 have + モノ + p.p. (4)
    ("分詞・分詞構文", "In.174-2 類題1", "I need to have my smartphone screen (　　) this weekend.", ["fix", "fixed", "fixing", "to fix"], 1, "画面は「修理される」側 → have + モノ + p.p.。", 2, "jan"),
    ("分詞・分詞構文", "In.174-2 類題2", "She had her bag (　　) while walking through the crowded station.", ["steal", "stealing", "stole", "stolen"], 3, "被害を表す have + O + p.p.「バッグを盗まれた」。", 3, "adv"),
    ("分詞・分詞構文", "In.174-2 類題3", "We got the air conditioner (　　) before summer began.", ["clean", "cleaned", "cleaning", "to clean"], 1, "get + モノ + p.p. も「〜してもらう」の意味。", 2, "jan"),
    ("分詞・分詞構文", "In.174-2 類題4", "My father had me (　　) the dog before dinner.", ["walk", "walked", "walking", "to walk"], 0, "人が「散歩させる（能動）」側 → 使役 have + 人 + 原形！", 2, "jan"),

    # 9. In.185 受動の分詞構文 (4)
    ("分詞・分詞構文", "In.185 類題1", "(　　) in simple English, this book is easy for beginners to read.", ["Writing", "Written", "To write", "Having written"], 1, "主節の主語 this book は「書かれる」側 → 過去分詞 Written。", 2, "jan"),
    ("分詞・分詞構文", "In.185 類題2", "(　　) from the top of the tower, the city lights look like jewels.", ["Seeing", "Seen", "To see", "Saw"], 1, "2023年1月問2型：city lights は「見られる」側 → Seen。", 2, "jan"),
    ("分詞・分詞構文", "In.185 類題3", "(　　) what to say, Ken just smiled quietly.", ["Knowing not", "Not knowing", "Not known", "To not know"], 1, "否定の分詞構文は直前に Not。Ken は「知らない（能動）」→ Not knowing。", 2, "jan"),
    ("分詞・分詞構文", "In.185 類題4", "(　　) by the sudden thunder, the dog hid under the sofa.", ["Scaring", "Scared", "To scare", "Scare"], 1, "犬は雷に「驚かされる（感情を受ける）」側 → Scared。", 2, "jan"),

    # 10. In.200-1 関係副詞 where (4)
    ("関係詞", "In.200-1 類題1", "That’s the small café (　　) I first met my best friend.", ["that", "when", "where", "which"], 2, "後ろが完全文（I met my best friend）＋場所の先行詞 → where。", 1, "nov"),
    ("関係詞", "In.200-1 類題2", "I’ll never forget the town (　　) my grandparents used to live.", ["what", "where", "which", "who"], 1, "live は自動詞で後ろが完全文 → 関係副詞 where（＝in which）。", 2, "jan"),
    ("関係詞", "In.200-1 類題3", "I’ll never forget the town (　　) my grandparents visited last year.", ["what", "where", "which", "when"], 2, "visited の目的語が欠けている（不完全文）→ 関係代名詞 which！", 3, "jan"),
    ("関係詞", "In.200-1 類題4", "In situations (　　) teamwork matters most, clear communication is key.", ["how", "what", "where", "who"], 2, "2019年1月問6型：状況・場面を表す先行詞 situations → where。", 3, "adv"),

    # 11. In.208-1 関係代名詞 what (4)
    ("関係詞", "In.208-1 類題1", "This isn’t (　　) I ordered online last week.", ["that", "what", "which", "who"], 1, "先行詞なし＋ordered の目的語なし → 名詞節 what「〜なもの」。", 2, "jan"),
    ("関係詞", "In.208-1 類題2", "Please pay close attention to (　　) the teacher is explaining.", ["that", "what", "which", "where"], 1, "前置詞 to の後ろに置ける先行詞なしの関係詞は what。", 2, "jan"),
    ("関係詞", "In.208-1 類題3", "(　　) surprised us most was that he walked ten kilometers home.", ["That", "What", "Which", "Who"], 1, "文頭で「私たちを最も驚かせたこと」という主語節を作る what。", 2, "jan"),
    ("関係詞", "In.208-1 類題4", "Everything (　　) you need for the trip is inside that bag.", ["that", "what", "where", "who"], 0, "先行詞 Everything があるので what は不可！that を使う（引っかけ）。", 2, "jan"),

    # 12. In.211系 非制限用法 , which / , who (4)
    ("関係詞", "In.211 類題1", "Ken passed the Eiken test, (　　) made his parents very proud.", ["that", "what", "which", "who"], 2, "前の文全体を受ける非制限用法は , which のみ（that/what 絶対不可）。", 2, "jan"),
    ("関係詞", "In.211 類題2", "I visited Mr. Sato, (　　) used to be my junior high school teacher.", ["that", "what", "which", "who"], 3, "先行詞が人（Mr. Sato）＋カンマあり → , who。", 1, "nov"),
    ("関係詞", "In.211 類題3", "My sister bought a used bike, (　　) turned out to be very light.", ["that", "what", "which", "whom"], 2, "モノ＋カンマありの非制限用法 → , which。", 2, "jan"),
    ("関係詞", "In.211 類題4", "The cafe has three windows, all of (　　) face the ocean.", ["them", "that", "which", "what"], 2, "2つの節をつなぐ「all of + 関係代名詞」→ all of which（them 不可）。", 3, "adv"),

    # 13. In.262 so + 形/副 + that (4)
    ("接続詞", "In.262 類題1", "The question was so (　　) that almost everyone solved it quickly.", ["easy", "easily", "easier", "easiest"], 0, "was の補語の位置なので形容詞 easy（副詞 easily 不可）。", 1, "nov"),
    ("接続詞", "In.262 類題2", "He ran so (　　) that nobody could catch up with him.", ["fast", "faster", "fastly", "quick"], 0, "動詞 ran を修飾する副詞 fast（fastly という語は存在しない）。", 2, "jan"),
    ("接続詞", "In.262 類題3", "It was (　　) a hot day that we stayed inside all afternoon.", ["so", "such", "too", "very"], 1, "後ろが a + 形容詞 + 名詞（名詞句）→ such a hot day that。", 2, "jan"),
    ("接続詞", "In.262 類題4", "We had (　　) much homework that we couldn’t go to the movie.", ["so", "such", "too", "very"], 0, "much / many / little / few の直前は必ず so（so much ~ that）。", 3, "adv"),

    # 14. In.540 remind / inform A of B (4)
    ("動詞の語法", "In.540 類題1", "That old song always reminds me (　　) my elementary school days.", ["about", "for", "of", "with"], 2, "2025年1月問1型：remind 人 of モノ「人に〜を思い出させる」。", 1, "jan"),
    ("動詞の語法", "In.540 類題2", "The school informed parents (　　) the schedule change by email.", ["about", "of", "on", "to"], 1, "inform 人 of 事柄「人に〜を知らせる」。", 2, "jan"),
    ("動詞の語法", "In.540 類題3", "A thief robbed the tourist (　　) his wallet near the station.", ["from", "of", "on", "with"], 1, "rob 人 of モノ「人から〜を奪う」（同じ「A of B」型動詞）。", 3, "adv"),
    ("動詞の語法", "In.540 類題4", "Please remind me (　　) my umbrella before we leave the cafe.", ["bring", "bringing", "to bring", "of bring"], 2, "後ろが「〜するのを忘れないように」という動作 → remind 人 to V！", 2, "jan"),

    # 15. In.554 prevent / stop / keep O from -ing (4)
    ("動詞の語法", "In.554 類題1", "Heavy rain stopped us (　　) enjoying the picnic last Sunday.", ["by", "for", "from", "with"], 2, "stop + O + from -ing「Oが〜するのを妨げる」。", 1, "nov"),
    ("動詞の語法", "In.554 類題2", "High costs prevent many families (　　) buying electric cars.", ["at", "from", "of", "to"], 1, "prevent + O + from -ing（2021年11月C2でも出題）。", 2, "jan"),
    ("動詞の語法", "In.554 類題3", "Nothing will keep me (　　) pursuing my dream.", ["from", "in", "of", "to"], 0, "keep + O + from -ing「Oに〜させない」。", 2, "jan"),
    ("動詞の語法", "In.554 類題4", "The teacher’s advice saved him (　　) making a serious mistake.", ["by", "from", "of", "with"], 1, "save + O + from -ing「Oが〜するのを防ぐ・免れさせる」。", 3, "adv"),
]

assert len(BATCH_1_TWINS) == 60, f"Expected 60, got {len(BATCH_1_TWINS)}"
