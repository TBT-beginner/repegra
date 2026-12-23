# -*- coding: utf-8 -*-
"""Batch 12: 15 core grammar & mock-prep items x 4 distinct questions = 60 Qs.
Brings Insight Twins to 720 total Qs (180 core items x 4 twins)!"""

BATCH_12_TWINS = [
    # 1. 現在完了進行形 vs 現在完了 (4)
    ("時制・完了形", "In.017 類題1", "It (　　) since six o’clock this morning, and it’s still pouring.", ["rained", "rains", "has been raining", "will rain"], 2, "朝から今も降り続けている動作 → 現在完了進行形。", 2, "jan"),
    ("時制・完了形", "In.017 類題2", "She (　　) three books by that author already.", ["has read", "has been reading", "reads", "is reading"], 0, "回数・量（three books already）の完了結果 → 現在完了 has read。", 2, "jan"),
    ("時制・完了形", "In.017 類題3", "We (　　) for the bus for twenty minutes. Where is it?", ["wait", "waited", "have been waiting", "had waited"], 2, "今も待ち続けている → 現在完了進行形 have been waiting。", 2, "jan"),
    ("時制・完了形", "In.017 類題4", "How long (　　) your English teacher?", ["do you know", "did you know", "have you known", "have you been knowing"], 2, "状態動詞 know の継続 → 現在完了 have you known。", 2, "jan"),

    # 2. 助動詞＋have p.p. 総復習 (4)
    ("助動詞", "In.074 類題1", "He didn’t answer my email. He (　　) have been very busy.", ["can", "must", "need", "should"], 1, "過去の強い推量「忙しかったに違いない」＝must have been。", 2, "jan"),
    ("助動詞", "In.074 類題2", "She (　　) have seen Ken yesterday; he’s been in Italy all week.", ["can’t", "must", "needn’t", "should"], 0, "過去の否定推量「見たはずがない」＝can’t have seen。", 2, "jan"),
    ("助動詞", "In.074 類題3", "I (　　) have brought an umbrella. Now I’m soaking wet!", ["can’t", "must", "needn’t", "should"], 3, "過去の後悔「持ってくるべきだった」＝should have brought。", 2, "jan"),
    ("助動詞", "In.074 類題4", "You (　　) have bought more milk; we already have two cartons.", ["can’t", "must", "needn’t", "would"], 2, "「買う必要はなかった（のに買った）」＝needn’t have bought。", 3, "adv"),

    # 3. 仮定法総合（I wish / as if / If） (4)
    ("仮定法", "In.092 類題1", "If I (　　) a car, I could drive you to the airport.", ["had", "have", "will have", "would have"], 0, "仮定法過去：If I had a car, I could ...。", 1, "nov"),
    ("仮定法", "In.092 類題2", "I wish I (　　) play the piano as well as you do.", ["can", "could", "will", "would have"], 1, "現在の願望：I wish I could + 原形。", 1, "nov"),
    ("仮定法", "In.092 類題3", "He acted as if nothing (　　) happened.", ["has", "had", "is", "was"], 1, "acted（過去）より前の反事実 → as if S had happened。", 3, "adv"),
    ("仮定法", "In.092 類題4", "But for music, my life (　　) much more boring.", ["is", "was", "would be", "will be"], 2, "But for ~「もし〜がなかったら」＋would be（現在）。", 2, "jan"),

    # 4. 不定詞・疑問詞＋to V (4)
    ("不定詞", "In.109 類題1", "I can’t decide which shirt (　　) for the interview.", ["wear", "wearing", "to wear", "wore"], 2, "which + 名詞 + to V「どれを〜すべきか」。", 1, "nov"),
    ("不定詞", "In.109 類題2", "She taught me how (　　) this video editing app.", ["use", "using", "to use", "used"], 2, "how to V「〜する方法」。", 1, "nov"),
    ("不定詞", "In.109 類題3", "Nobody told us where (　　) after the ceremony.", ["go", "going", "to go", "went"], 2, "where to V「どこへ行くべきか」。", 1, "nov"),
    ("不定詞", "In.109 類題4", "Do you know when (　　) the application form?", ["submit", "submitting", "to submit", "submitted"], 2, "when to V「いつ提出すべきか」。", 1, "nov"),

    # 5. 動名詞の識別（前置詞 to の落とし穴） (4)
    ("動名詞", "In.153 類題1", "She is devoted to (　　) endangered sea turtles.", ["save", "saved", "saving", "to save"], 2, "be devoted to -ing（to は前置詞！）。", 3, "adv"),
    ("動名詞", "In.153 類題2", "When it comes to (　　), nobody beats Ken.", ["cook", "cooked", "cooking", "to cook"], 2, "when it comes to -ing「〜のこととなると」。", 3, "adv"),
    ("動名詞", "In.153 類題3", "He is accustomed to (　　) long hours at the lab.", ["work", "worked", "working", "to work"], 2, "be accustomed to -ing「〜することに慣れている」。", 3, "adv"),
    ("動名詞", "In.153 類題4", "What do you say to (　　) a walk in the park?", ["take", "taken", "taking", "to take"], 2, "What do you say to -ing?「〜しませんか？」。", 2, "jan"),

    # 6. 分詞（感情形容詞の識別） (4)
    ("分詞・分詞構文", "In.792 類題1", "The sudden loud noise was really (　　).", ["frighten", "frightened", "frightening", "fright"], 2, "騒音は人を「怖がらせる」側 → frightening。", 2, "jan"),
    ("分詞・分詞構文", "In.792 類題2", "We were all (　　) by the magician’s tricks.", ["amaze", "amazed", "amazing", "amazement"], 1, "私たちは「驚かされた」側 → amazed。", 1, "nov"),
    ("分詞・分詞構文", "In.792 類題3", "Walking up the steep stairs was very (　　).", ["tire", "tired", "tiring", "tires"], 2, "階段を登ることは人を「疲れさせる」側 → tiring。", 2, "jan"),
    ("分詞・分詞構文", "In.792 類題4", "She looked (　　) when she heard the good news.", ["delight", "delighted", "delighting", "delightful"], 1, "彼女は「喜ばされた」側 → delighted。", 2, "jan"),

    # 7. 関係詞（what / which / that / who 実践判定） (4)
    ("関係詞", "In.218 類題1", "The book (　　) cover is red belongs to my teacher.", ["that", "which", "who", "whose"], 3, "モノの所有格 whose cover。", 2, "jan"),
    ("関係詞", "In.218 類題2", "Always remember (　　) I told you about safety.", ["that", "what", "which", "who"], 1, "先行詞なし＋told の目的語なし → what。", 2, "jan"),
    ("関係詞", "In.218 類題3", "That is the village (　　) my grandmother grew up.", ["that", "what", "where", "which"], 2, "後ろが完全文（grew up 自動詞）＋場所 → where。", 2, "jan"),
    ("関係詞", "In.218 類題4", "She passed the driving test, (　　) made her very happy.", ["that", "what", "which", "who"], 2, "前の文全体を受ける非制限用法 , which。", 2, "jan"),

    # 8. 接続詞（time / condition / concession） (4)
    ("接続詞", "In.272 類題1", "I’ll lend you the novel (　　) that you return it next week.", ["although", "because", "on condition", "unless"], 2, "on condition that ~「〜という条件で」。", 3, "adv"),
    ("接続詞", "In.272 類題2", "By the (　　) I got home, everyone had gone to bed.", ["moment", "time", "while", "when"], 1, "by the time S+V「〜する時までには」。", 2, "jan"),
    ("接続詞", "In.272 類題3", "No matter (　　) hard it seems, don’t give up.", ["how", "what", "when", "where"], 0, "no matter how + 形容詞/副詞。", 2, "jan"),
    ("接続詞", "In.272 類題4", "(　　) I agree with your goal, I think we need a better plan.", ["Because", "Since", "While", "Unless"], 2, "文頭で譲歩「〜ではあるが」を表す While。", 3, "adv"),

    # 9. 比較の総まとめ (4)
    ("比較", "In.322 類題1", "My desk is twice as (　　) as yours.", ["wide", "wider", "widest", "more wide"], 0, "倍数詞＋as＋原級＋as。", 1, "nov"),
    ("比較", "In.322 類題2", "The (　　) you eat, the healthier you’ll feel.", ["better", "best", "good", "well"], 0, "the + 比較級, the + 比較級。", 1, "nov"),
    ("比較", "In.322 類題3", "He is (　　) than I expected at public speaking.", ["far better", "more better", "very better", "best"], 0, "far + 比較級（very better / more better は不可）。", 2, "jan"),
    ("比較", "In.322 類題4", "I’d like to stay in a (　　) hotel than last time.", ["nice", "nicer", "nicest", "most nice"], 1, "than がある比較級 → nicer。", 1, "nov"),

    # 10. 代名詞（one / another / others / neither / either） (4)
    ("代名詞", "In.368 類題1", "“Which seat do you want?” “(　　) seat is fine with me.”", ["Both", "Either", "All", "Neither"], 1, "2つのうち「どちらでもよい」＝Either + 単数名詞。", 2, "jan"),
    ("代名詞", "In.368 類題2", "(　　) of the two roads leads to the station; both are dead ends.", ["All", "Both", "Either", "Neither"], 3, "「どちらも〜ない」＝Neither（単数動詞 leads）。", 2, "jan"),
    ("代名詞", "In.368 類題3", "I forgot my pen. Do you have a spare (　　)?", ["it", "one", "that", "those"], 1, "不特定の同じ種類の単数名詞＝one。", 1, "nov"),
    ("代名詞", "In.368 類題4", "I need (　　) five minutes to finish this email.", ["another", "other", "others", "the other"], 0, "another＋数詞＋複数名詞「あと5分」。", 1, "nov"),

    # 11. 強調構文 vs 形式主語 it (4)
    ("省略・倒置・強調", "In.438 類題1", "It was Tokyo (　　) hosted the Olympics in 2021.", ["that", "what", "when", "where"], 0, "It was ~ that を取ると Tokyo hosted ~ が完全文 → 強調構文。", 2, "jan"),
    ("省略・倒置・強調", "In.438 類題2", "It is true (　　) he passed the exam on his first try.", ["that", "what", "which", "who"], 0, "形式主語 It is true that S+V（that節が真主語）。", 1, "nov"),
    ("省略・倒置・強調", "In.438 類題3", "It was (　　) of her carelessness that she lost the key.", ["because", "since", "although", "despite"], 0, "理由の副詞句 because of ~ を強調した強調構文。", 2, "jan"),
    ("省略・倒置・強調", "In.438 類題4", "It is surprising (　　) she solved that problem so quickly.", ["that", "what", "which", "who"], 0, "形式主語 It is surprising that S+V。", 1, "nov"),

    # 12. 否定の語順と部分否定総まとめ (4)
    ("否定", "In.420 類題1", "Not (　　) birds can fly; penguins and ostriches cannot.", ["all", "any", "either", "no"], 0, "部分否定：Not all「すべての〜が…なわけではない」。", 1, "nov"),
    ("否定", "In.420 類題2", "I didn’t meet (　　) from my middle school at the party.", ["anyone", "no one", "someone", "none"], 0, "否定文の中は not ~ anyone（＝no one）。", 1, "nov"),
    ("否定", "In.420 類題3", "She (　　) eats junk food because she trains every day.", ["always", "nearly", "rarely", "usually"], 2, "準否定語 rarely「めったに〜ない」。", 2, "jan"),
    ("否定", "In.420 類題4", "Little (　　) realize how hard the job would be.", ["I did", "did I", "I do", "do I"], 1, "否定語文頭倒置：Little did I realize。", 3, "adv"),

    # 13. 動詞＋前置詞の総仕上げ (4)
    ("動詞の語法", "In.602 類題1", "He applied (　　) the scholarship last month.", ["at", "for", "of", "with"], 1, "apply for ~「〜に申し込む・応募する」。", 2, "jan"),
    ("動詞の語法", "In.602 類題2", "She belongs (　　) the school orchestra.", ["at", "for", "in", "to"], 3, "belong to ~「〜に所属している」。", 1, "nov"),
    ("動詞の語法", "In.602 類題3", "We need to focus (　　) our weak points before the test.", ["at", "for", "in", "on"], 3, "focus on ~「〜に集中する」。", 1, "nov"),
    ("動詞の語法", "In.602 類題4", "The teacher dealt (　　) the issue calmly and fairly.", ["at", "for", "in", "with"], 3, "deal with ~「〜を処理する／扱う」。", 2, "jan"),

    # 14. 前置詞の基本対比総まとめ (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.768 類題1", "The train passes (　　) three tunnels on the way.", ["across", "between", "through", "over"], 2, "トンネルの中を通り抜ける → through。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.768 類題2", "There is a convenience store (　　) the street from the station.", ["across", "among", "during", "through"], 0, "across the street「通りの向かいに」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.768 類題3", "He divided the profits equally (　　) his two partners.", ["among", "between", "into", "through"], 1, "2人の間は between（3人以上は among）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.768 類題4", "The report must be completed (　　) the end of this week.", ["by", "during", "for", "until"], 0, "完了期限「〜までに」＝by。", 1, "nov"),

    # 15. 熟語・イディオム総合 (4)
    ("熟語・その他", "In.995 類題1", "Don’t worry; everything will turn (　　) all right.", ["down", "off", "out", "up"], 2, "turn out「結局〜であることがわかる／〜となる」。", 2, "jan"),
    ("熟語・その他", "In.995 類題2", "She had to make (　　) her mind quickly.", ["for", "out", "to", "up"], 3, "make up one’s mind「決心する」。", 1, "nov"),
    ("熟語・その他", "In.995 類題3", "Please keep an (　　) on my bag for a minute.", ["arm", "ear", "eye", "hand"], 2, "keep an eye on ~「〜から目を離さない／見守る」。", 2, "jan"),
    ("熟語・その他", "In.995 類題4", "He gave (　　) trying to fix the TV and called a repairman.", ["away", "in", "out", "up"], 3, "give up -ing「〜するのをあきらめる」。", 1, "nov"),
]

assert len(BATCH_12_TWINS) == 60, f"Expected 60, got {len(BATCH_12_TWINS)}"
