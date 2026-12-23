# -*- coding: utf-8 -*-
"""Batch 18: 15 distinct core patterns x 4 fresh twin questions = 60 Qs."""

BATCH_18_TWINS = [
    # 1. 時制（時を表す節・完了の識別） (4)
    ("時制・完了形", "In.021 類題1", "Wait here until I (　　) back with the car.", ["come", "came", "will come", "am coming"], 0, "until節（時の副詞節）は現在形。", 1, "nov"),
    ("時制・完了形", "In.021 類題2", "She (　　) her keys ten minutes ago, so she’s searching now.", ["loses", "lost", "has lost", "had lost"], 1, "ten minutes ago（明確な過去）→ 単純過去形 lost。", 1, "nov"),
    ("時制・完了形", "In.021 類題3", "I (　　) to Tokyo many times since I started college.", ["am", "was", "have been", "had been"], 2, "since節と組む現在完了の経験 → have been to。", 1, "nov"),
    ("時制・完了形", "In.021 類題4", "When we arrived at the park, the fireworks (　　) already ended.", ["has", "had", "is", "was"], 1, "arrived（過去）より前の完了 → 過去完了 had ended。", 2, "jan"),

    # 2. 受動態（by以外・感情・進行） (4)
    ("受動態", "In.047 類題1", "The hikers were (　　) by the breathtaking mountain view.", ["amaze", "amazed", "amazing", "amazement"], 1, "人は景色に「驚かされる」側 → amazed。", 1, "nov"),
    ("受動態", "In.047 類題2", "My computer is (　　) updated right now, so please wait.", ["be", "been", "being", "to be"], 2, "進行形の受動態 is being updated。", 2, "jan"),
    ("受動態", "In.047 類題3", "This bridge was (　　) in 1965.", ["build", "building", "built", "to build"], 2, "過去の受動態 was built。", 1, "nov"),
    ("受動態", "In.047 類題4", "Butter is made (　　) fresh cream.", ["at", "by", "from", "of"], 2, "化学変化で見分けがつかない材料 → be made from。", 1, "nov"),

    # 3. 助動詞（推量・義務・慣用） (4)
    ("助動詞", "In.075 類題1", "You (　　) have told me earlier; I could have helped you!", ["can’t", "must", "needn’t", "should"], 3, "「もっと早く言ってくれるべきだった」should have p.p.。", 2, "jan"),
    ("助動詞", "In.075 類題2", "He (　　) be very rich to buy three sports cars.", ["can’t", "must", "needn’t", "shouldn’t"], 1, "強い推量「〜に違いない」＝must。", 1, "nov"),
    ("助動詞", "In.075 類題3", "We (　　) not hurry; the store is open until midnight.", ["had", "must", "need", "would"], 2, "不必要の助動詞 need not + 原形。", 2, "jan"),
    ("助動詞", "In.075 類題4", "I would (　　) stay inside than walk in this storm.", ["better", "prefer", "rather", "sooner to"], 2, "would rather A than B。", 2, "jan"),

    # 4. 仮定法（基本・wish・without） (4)
    ("仮定法", "In.094 類題1", "If she (　　) here right now, she would know what to do.", ["is", "was been", "were", "will be"], 2, "仮定法過去の be動詞＝were。", 1, "jan"),
    ("仮定法", "In.094 類題2", "I wish I (　　) more sleep last night.", ["get", "got", "had gotten", "have gotten"], 2, "過去の後悔：I wish S + had + p.p.。", 2, "adv"),
    ("仮定法", "In.094 類題3", "(　　) electricity, modern hospitals couldn’t operate.", ["Although", "Because", "Despite", "Without"], 3, "Without ~「もし〜がなかったら」。", 2, "jan"),
    ("仮定法", "In.094 類題4", "If I had seen him, I (　　) hello.", ["say", "said", "would say", "would have said"], 3, "仮定法過去完了の帰結節：would have said。", 2, "adv"),

    # 5. 不定詞（結果・程度・独立） (4)
    ("不定詞", "In.137 類題1", "To be (　　) with you, I didn’t really like the movie.", ["honest", "honesty", "honestly", "truth"], 0, "To be honest with you「正直に言うと」。", 1, "nov"),
    ("不定詞", "In.137 類題2", "He ran to the bus stop, only (　　) the bus pulling away.", ["see", "seeing", "to see", "saw"], 2, "結果の only to V「〜したが結局…だった」。", 3, "adv"),
    ("不定詞", "In.137 類題3", "It is wise (　　) you to save some money every month.", ["at", "for", "of", "with"], 2, "人の性質を表す形容詞 wise → of you。", 2, "jan"),
    ("不定詞", "In.137 類題4", "She worked hard in order (　　) win the scholarship.", ["at", "for", "so", "to"], 3, "in order to V「〜するために」。", 1, "nov"),

    # 6. 動名詞（基本・慣用） (4)
    ("動名詞", "In.160 類題1", "Please avoid (　　) personal information online.", ["share", "shared", "sharing", "to share"], 2, "avoid は動名詞のみ目的語にとる。", 1, "nov"),
    ("動名詞", "In.160 類題2", "I’m looking forward to (　　) your presentation next week.", ["hear", "heard", "hearing", "to hear"], 2, "look forward to -ing。", 1, "nov"),
    ("動名詞", "In.160 類題3", "It’s no use (　　) with him; he never changes his mind.", ["argue", "argued", "arguing", "to argue"], 2, "It’s no use -ing「〜しても無駄だ」。", 2, "jan"),
    ("動名詞", "In.160 類題4", "Do you mind my (　　) the radio on?", ["turn", "turned", "turning", "to turn"], 2, "所有格＋動名詞：my turning。", 2, "jan"),

    # 7. 分詞・分詞構文（実践） (4)
    ("分詞・分詞構文", "In.190 類題1", "(　　) in Kyoto, this tea is famous for its rich flavor.", ["Grow", "Growing", "Grown", "To grow"], 2, "お茶は「育てられる」側 → 過去分詞 Grown。", 2, "jan"),
    ("分詞・分詞構文", "In.190 類題2", "She stood by the door, (　　) for her friend.", ["wait", "waited", "waiting", "to wait"], 2, "付帯状況「待ちながら」→ waiting。", 1, "nov"),
    ("分詞・分詞構文", "In.190 類題3", "(　　) from her smile, she must be very happy.", ["Judge", "Judged", "Judging", "To judge"], 2, "judging from ~「〜から判断すると」。", 2, "jan"),
    ("分詞・分詞構文", "In.190 類題4", "The car (　　) near the gate belongs to our principal.", ["park", "parked", "parking", "to park"], 1, "「門の近くに停められた車」受動の後置修飾 → parked。", 2, "jan"),

    # 8. 関係詞（実践チェック） (4)
    ("関係詞", "In.220 類題1", "The student (　　) speech won first place is my neighbor.", ["that", "which", "who", "whose"], 3, "所有格 whose speech。", 2, "jan"),
    ("関係詞", "In.220 類題2", "Tell me (　　) you bought at the weekend market.", ["that", "what", "where", "which"], 1, "先行詞なし＋bought の目的語なし → what。", 1, "nov"),
    ("関係詞", "In.220 類題3", "That is the studio (　　) the band recorded their album.", ["that", "what", "where", "which"], 2, "場所＋完全文 → where。", 2, "jan"),
    ("関係詞", "In.220 類題4", "We had pizza for lunch, (　　) was delicious.", ["that", "what", "which", "who"], 2, "カンマあり＋モノ → , which。", 1, "nov"),

    # 9. 接続詞（総合チェック） (4)
    ("接続詞", "In.274 類題1", "Walk quickly, (　　) we’ll miss the ferry.", ["and", "or", "so", "unless"], 1, "命令文, or ~「さもないと」。", 1, "nov"),
    ("接続詞", "In.274 類題2", "(　　) he is young, he is very mature and reliable.", ["Although", "Because", "Despite", "Unless"], 0, "譲歩の接続詞 Although。", 1, "nov"),
    ("接続詞", "In.274 類題3", "I’ll stay with you (　　) the storm passes.", ["by", "during", "for", "until"], 3, "継続＋節 → until。", 1, "nov"),
    ("接続詞", "In.274 類題4", "Write down the password (　　) you don’t forget it.", ["despite", "in spite of", "so that", "unless"], 2, "目的の so that S+V。", 2, "jan"),

    # 10. 比較（応用・確認） (4)
    ("比較", "In.324 類題1", "My new bike is (　　) lighter than my old one.", ["many", "more", "much", "very"], 2, "比較級強調＝much。", 1, "nov"),
    ("比較", "In.324 類題2", "This movie is not (　　) scary as the first one.", ["as", "more", "most", "very"], 0, "not as + 原級 + as。", 1, "nov"),
    ("比較", "In.324 類題3", "Of the three routes, this one is the (　　).", ["short", "shorter", "shortest", "most short"], 2, "3つ以上の最上級 the shortest。", 1, "nov"),
    ("比較", "In.324 類題4", "The air in the mountains is fresher than (　　) in the city.", ["it", "one", "that", "those"], 2, "単数不可算名詞 air の代用＝that。", 3, "adv"),

    # 11. 動詞の語法（情報伝達・感情・発生） (4)
    ("動詞の語法", "In.615 類題1", "Please inform us (　　) any changes to your flight.", ["at", "for", "of", "to"], 2, "inform 人 of 事柄「人に〜を知らせる」。", 2, "jan"),
    ("動詞の語法", "In.615 類題2", "This perfume reminds me (　　) my trip to Hawaii.", ["about", "for", "of", "with"], 2, "remind 人 of モノ「人に〜を思い出させる」。", 1, "jan"),
    ("動詞の語法", "In.615 類題3", "They thanked him (　　) his generous donation.", ["at", "for", "of", "with"], 1, "thank 人 for ~。", 1, "nov"),
    ("動詞の語法", "In.615 類題4", "Don’t worry; I’ll explain everything (　　) you later.", ["at", "for", "of", "to"], 3, "explain モノ to 人。", 2, "jan"),

    # 12. 動詞の語法（自動詞＋前置詞） (4)
    ("動詞の語法", "In.625 類題1", "We waited (　　) the train for thirty minutes.", ["at", "for", "on", "to"], 1, "wait for ~。", 1, "nov"),
    ("動詞の語法", "In.625 類題2", "Does this umbrella belong (　　) you?", ["at", "for", "of", "to"], 3, "belong to ~。", 1, "nov"),
    ("動詞の語法", "In.625 類題3", "You should listen carefully (　　) what she says.", ["at", "for", "on", "to"], 3, "listen to ~。", 1, "nov"),
    ("動詞の語法", "In.625 類題4", "We finally agreed (　　) the budget for the festival.", ["at", "for", "on", "with"], 2, "agree on 計画・条件・予算。", 2, "jan"),

    # 13. 代名詞（再帰・指示・不定） (4)
    ("代名詞", "In.372 類題1", "Make (　　) at home while you stay with us.", ["you", "your", "yours", "yourself"], 3, "make oneself at home「くつろぐ」。", 2, "jan"),
    ("代名詞", "In.372 類題2", "I lost my watch, so I bought a new (　　).", ["it", "one", "that", "those"], 1, "不特定の単数可算名詞＝one。", 1, "nov"),
    ("代名詞", "In.372 類題3", "Some like tea, and (　　) prefer coffee.", ["another", "other", "others", "the other"], 2, "some ~, others ...。", 1, "nov"),
    ("代名詞", "In.372 類題4", "(　　) of the twins plays the violin.", ["All", "Both", "Each", "Every"], 2, "単数動詞 plays と呼応 → Each。", 2, "jan"),

    # 14. 主語と動詞の一致（復習） (4)
    ("主語と動詞の一致", "In.389 類題1", "The number of smartphones sold (　　) increasing.", ["are", "is", "were", "have been"], 1, "the number of ~ は単数扱い → is。", 2, "jan"),
    ("主語と動詞の一致", "In.389 類題2", "A number of new cafés (　　) opened near the station.", ["has", "have", "is", "was"], 1, "a number of ~ は複数扱い → have。", 2, "jan"),
    ("主語と動詞の一致", "In.389 類題3", "Not only the teacher but also the students (　　) excited.", ["am", "are", "is", "was"], 1, "B（the students）に一致 → are。", 2, "jan"),
    ("主語と動詞の一致", "In.389 類題4", "Ten kilometers (　　) a long distance to walk.", ["are", "is", "were", "have"], 1, "距離のまとまりは単数扱い → is。", 2, "jan"),

    # 15. 熟語（前置詞句・群動詞） (4)
    ("熟語・その他", "In.999 類題1", "The old factory was shut (　　) last autumn.", ["down", "in", "on", "over"], 0, "shut down「閉鎖される」。", 2, "jan"),
    ("熟語・その他", "In.999 類題2", "She dropped (　　) of the race because of an injury.", ["down", "off", "out", "up"], 2, "drop out of ~「〜から脱落・中退する」。", 2, "jan"),
    ("熟語・その他", "In.999 類題3", "Don’t look (　　) on people who make mistakes.", ["after", "down", "into", "up"], 1, "look down on ~「〜を見下す」。", 2, "jan"),
    ("熟語・その他", "In.999 類題4", "We finally reached the station on (　　).", ["case", "fact", "order", "time"], 3, "on time「時間通りに」。", 1, "nov"),
]

assert len(BATCH_18_TWINS) == 60, f"Expected 60, got {len(BATCH_18_TWINS)}"
