# -*- coding: utf-8 -*-
"""Batch 20 (Final Core Milestone Batch!): 15 distinct core items x 4 fresh Qs = 60 Qs.
Brings Insight Twins to 1,200 total Qs (300 core items x 4 twins)!"""

BATCH_20_TWINS = [
    # 1. 時制（総合識別チェック） (4)
    ("時制・完了形", "In.031 類題1", "The exhibition (　　) for two weeks last month.", ["has lasted", "lasts", "lasted", "will last"], 2, "last month（過去）→ 単純過去 lasted。", 1, "nov"),
    ("時制・完了形", "In.031 類題2", "She (　　) in this city since she was born.", ["lives", "lived", "has lived", "is living"], 2, "since節と組む継続 → 現在完了 has lived。", 1, "nov"),
    ("時制・完了形", "In.031 類題3", "I (　　) my homework when my friend called.", ["do", "did", "was doing", "have done"], 2, "過去の一時点で進行中だった動作 → 過去進行形。", 1, "nov"),
    ("時制・完了形", "In.031 類題4", "By next summer, they (　　) building the new station.", ["finish", "finished", "will have finished", "are finishing"], 2, "未来の期限 By next summer → 未来完了 will have finished。", 3, "adv"),

    # 2. 受動態（総合識別チェック） (4)
    ("受動態", "In.041 類題1", "English is (　　) in many countries around the world.", ["speak", "speaking", "spoken", "spoke"], 2, "受動態 is spoken。", 1, "nov"),
    ("受動態", "In.041 類題2", "The problem is (　　) discussed by the committee right now.", ["be", "been", "being", "to be"], 2, "進行形の受動態 is being discussed。", 2, "jan"),
    ("受動態", "In.041 類題3", "The lost dog has finally been (　　).", ["find", "finding", "found", "founded"], 2, "現在完了受動態 has been found（find の過去分詞）。", 2, "jan"),
    ("受動態", "In.041 類題4", "These tickets can be (　　) online.", ["purchase", "purchased", "purchasing", "to purchase"], 1, "助動詞＋受動態 can be purchased。", 2, "jan"),

    # 3. 助動詞（総合識別チェック） (4)
    ("助動詞", "In.078 類題1", "He (　　) have missed the bus; he is never late.", ["can’t", "must", "needn’t", "used to"], 1, "過去の強い推量「乗り遅れたに違いない」＝must have p.p.。", 2, "jan"),
    ("助動詞", "In.078 類題2", "You (　　) cross the street when the light is red.", ["don’t have to", "mustn’t", "needn’t", "wouldn’t"], 1, "禁止「〜してはいけない」＝mustn’t。", 1, "nov"),
    ("助動詞", "In.078 類題3", "We (　　) better leave before rush hour starts.", ["had", "have", "ought", "would"], 0, "had better + 原形。", 1, "nov"),
    ("助動詞", "In.078 類題4", "I’d rather (　　) tea than coffee tonight.", ["have", "having", "to have", "had"], 0, "would rather + 原形。", 2, "jan"),

    # 4. 仮定法（総合識別チェック） (4)
    ("仮定法", "In.099 類題1", "If I (　　) free tomorrow, I would join the hike.", ["am", "was been", "were", "will be"], 2, "仮定法過去の be動詞＝were。", 1, "jan"),
    ("仮定法", "In.099 類題2", "If she had known the truth, she (　　) differently.", ["acts", "acted", "would act", "would have acted"], 3, "仮定法過去完了の帰結節：would have acted。", 3, "adv"),
    ("仮定法", "In.099 類題3", "I wish I (　　) drive a car.", ["can", "could", "will", "would have"], 1, "I wish + could + 原形。", 1, "jan"),
    ("仮定法", "In.099 類題4", "Without your support, we (　　) have succeeded.", ["cannot", "couldn’t", "will not", "didn’t"], 1, "Without ~ の仮定法過去完了 → couldn’t have succeeded。", 2, "adv"),

    # 5. 不定詞（総合識別チェック） (4)
    ("不定詞", "In.138 類題1", "She asked me (　　) the window.", ["close", "closing", "to close", "closed"], 2, "ask O to V。", 1, "nov"),
    ("不定詞", "In.138 類題2", "We went to the library (　　) for the exam.", ["study", "studying", "to study", "studied"], 2, "目的の副詞的用法 to study。", 1, "nov"),
    ("不定詞", "In.138 類題3", "It is easy (　　) us to use this app.", ["by", "for", "of", "to"], 1, "easy の意味上の主語＝for us。", 1, "nov"),
    ("不定詞", "In.138 類題4", "I need a pen to write (　　).", ["at", "in", "on", "with"], 3, "write with a pen → with を残す。", 2, "jan"),

    # 6. 動名詞（総合識別チェック） (4)
    ("動名詞", "In.162 類題1", "He kept (　　) even after everyone else stopped.", ["run", "running", "ran", "to run"], 1, "keep -ing。", 1, "nov"),
    ("動名詞", "In.162 類題2", "She suggested (　　) a taxi to save time.", ["take", "taken", "taking", "to take"], 2, "suggest -ing。", 2, "jan"),
    ("動名詞", "In.162 類題3", "This roof needs (　　) before the rainy season.", ["fix", "fixed", "fixing", "to fix"], 2, "need -ing（受動の意味）。", 3, "adv"),
    ("動名詞", "In.162 類題4", "Are you used to (　　) on the left side of the road?", ["drive", "driven", "driving", "to drive"], 2, "be used to -ing。", 2, "jan"),

    # 7. 分詞・分詞構文（総合識別チェック） (4)
    ("分詞・分詞構文", "In.190b 類題1", "The story was so (　　) that I read it in one sitting.", ["excite", "excited", "exciting", "excitement"], 2, "物語は「ワクワクさせる」側 → exciting。", 1, "nov"),
    ("分詞・分詞構文", "In.190b 類題2", "He had his bike (　　) at the local shop.", ["repair", "repaired", "repairing", "to repair"], 1, "have + モノ + p.p.。", 2, "jan"),
    ("分詞・分詞構文", "In.190b 類題3", "(　　) in Japanese, the sign was hard for tourists to read.", ["Write", "Writing", "Written", "To write"], 2, "受動の分詞構文 Written。", 2, "jan"),
    ("分詞・分詞構文", "In.190b 類題4", "She walked away, (　　) loudly.", ["laugh", "laughed", "laughing", "to laugh"], 2, "付帯状況の分詞構文 laughing。", 1, "nov"),

    # 8. 関係詞（総合識別チェック） (4)
    ("関係詞", "In.222 類題1", "That’s the bakery (　　) sells fresh croissants.", ["what", "where", "which", "whose"], 2, "sells の主語が欠けている → which。", 1, "nov"),
    ("関係詞", "In.222 類題2", "That’s the bakery (　　) we bought these croissants.", ["that", "what", "where", "which"], 2, "場所＋完全文 → where。", 2, "jan"),
    ("関係詞", "In.222 類題3", "I love (　　) you cooked for dinner.", ["that", "what", "which", "who"], 1, "先行詞なし＋cooked の目的語なし → what。", 2, "jan"),
    ("関係詞", "In.222 類題4", "Ken moved to Sapporo, (　　) is famous for snow festivals.", ["that", "what", "which", "who"], 2, "非制限用法の , which。", 2, "jan"),

    # 9. 接続詞（総合識別チェック） (4)
    ("接続詞", "In.273 類題1", "She was so tired (　　) she fell asleep immediately.", ["as", "that", "than", "when"], 1, "so + 形容詞 + that S+V。", 1, "nov"),
    ("接続詞", "In.273 類題2", "It was (　　) a loud sound that everyone turned around.", ["so", "such", "too", "very"], 1, "such a + 形容詞 + 名詞 + that。", 2, "jan"),
    ("接続詞", "In.273 類題3", "(　　) it was raining, we had a great time indoors.", ["Although", "Because", "Despite", "During"], 0, "譲歩の接続詞 Although。", 1, "nov"),
    ("接続詞", "In.273 類題4", "Wait here (　　) I buy the tickets.", ["by", "during", "for", "while"], 3, "後ろが S+V 節 → while。", 1, "nov"),

    # 10. 比較（総合識別チェック） (4)
    ("比較", "In.325 類題1", "My suitcase is twice (　　) heavy as yours.", ["as", "more", "so", "than"], 0, "twice as + 原級 + as。", 1, "nov"),
    ("比較", "In.325 類題2", "The harder we work, the (　　) we succeed.", ["more", "most", "much", "very"], 0, "the + 比較級, the + 比較級。", 2, "jan"),
    ("比較", "In.325 類題3", "He is (　　) taller than anyone else in his class.", ["many", "more", "much", "very"], 2, "比較級強調＝much。", 1, "nov"),
    ("比較", "In.325 類題4", "I prefer science (　　) math.", ["from", "over", "than", "to"], 3, "prefer A to B。", 2, "jan"),

    # 11. 代名詞・一致（総合識別チェック） (4)
    ("代名詞", "In.373 類題1", "I have two jackets. One is gray, and (　　) is navy.", ["another", "other", "others", "the other"], 3, "2つのうち残りの1つ＝the other。", 1, "nov"),
    ("主語と動詞の一致", "In.373 類題2", "Not only Ken but also I (　　) invited to the dinner.", ["am", "are", "is", "were"], 0, "B（I）に一致 → am。", 3, "adv"),
    ("代名詞", "In.373 類題3", "We need (　　) two chairs for the guests.", ["another", "other", "others", "the other"], 0, "another＋数詞＋複数名詞。", 2, "jan"),
    ("主語と動詞の一致", "In.373 類題4", "Every student (　　) a library card.", ["are", "has", "have", "were"], 1, "Every + 単数名詞 → 単数動詞 has。", 1, "nov"),

    # 12. 否定・強調・倒置（総合識別チェック） (4)
    ("否定", "In.445 類題1", "Not (　　) of the two answers is right.", ["all", "both", "either", "none"], 1, "2者の部分否定 Not both。", 2, "jan"),
    ("省略・倒置・強調", "In.445 類題2", "It was in Osaka (　　) I met my best friend.", ["that", "what", "where", "which"], 0, "強調構文 It was ~ that ...。", 2, "jan"),
    ("省略・倒置・強調", "In.445 類題3", "Never (　　) seen such a colorful rainbow.", ["I have", "have I", "I did", "did I"], 1, "否定語文頭倒置 Never have I。", 3, "adv"),
    ("否定", "In.445 類題4", "She can (　　) believe the good news.", ["almost", "hardly", "mostly", "nearly"], 1, "準否定語 hardly。", 1, "nov"),

    # 13. 疑問文（総合識別チェック） (4)
    ("疑問文", "In.476 類題1", "Could you tell me what time (　　)?", ["does the train leave", "is the train leaving", "the train leaves", "leaves the train"], 2, "間接疑問文：疑問詞＋S＋V。", 2, "jan"),
    ("疑問文", "In.476 類題2", "Let’s head home now, (　　)?", ["do we", "don’t we", "shall we", "will you"], 2, "Let’s ~, shall we?。", 2, "jan"),
    ("疑問文", "In.476 類題3", "How (　　) is your flight from Tokyo to Seoul?", ["far", "long", "many", "often"], 1, "所要時間 How long。", 1, "nov"),
    ("疑問文", "In.476 類題4", "(　　) an amazing performance that was!", ["How", "So", "Such", "What"], 3, "What + a + 形容詞 + 名詞！", 1, "nov"),

    # 14. 動詞の語法（総合識別チェック） (4)
    ("動詞の語法", "In.653 類題1", "The heavy rain prevented us (　　) going hiking.", ["at", "for", "from", "with"], 2, "prevent O from -ing。", 2, "jan"),
    ("動詞の語法", "In.653 類題2", "This photo reminds me (　　) our school trip.", ["about", "for", "of", "with"], 2, "remind A of B。", 1, "jan"),
    ("動詞の語法", "In.653 類題3", "The teacher explained the rules (　　) the new students.", ["for", "of", "to", "with"], 2, "explain A to B。", 2, "jan"),
    ("動詞の語法", "In.653 類題4", "They agreed (　　) the schedule for the event.", ["at", "in", "on", "with"], 2, "agree on 計画・日程。", 2, "jan"),

    # 15. 前置詞・熟語（総合識別チェック） (4)
    ("熟語・その他", "In.1000 類題1", "The baseball game was called (　　) due to rain.", ["in", "off", "on", "up"], 1, "call off「中止する」。", 2, "jan"),
    ("熟語・その他", "In.1000 類題2", "We should take (　　) of every learning opportunity.", ["advantage", "care", "part", "place"], 0, "take advantage of ~「〜を活用する」。", 2, "jan"),
    ("熟語・その他", "In.1000 類題3", "You can count (　　) me anytime you need help.", ["at", "for", "in", "on"], 3, "count on ~「〜を頼りにする」。", 2, "jan"),
    ("熟語・その他", "In.1000 類題4", "The old bridge is now out of (　　) for repairs.", ["danger", "fact", "order", "use"], 3, "out of use「使用されていない」。", 3, "adv"),
]

assert len(BATCH_20_TWINS) == 60, f"Expected 60, got {len(BATCH_20_TWINS)}"
