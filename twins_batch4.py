# -*- coding: utf-8 -*-
"""Batch 4: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers Compound relatives, Inversion/Ellipsis, Comparison idioms, Advanced participles,
Advanced infinitives/gerunds, Passive prepositions, Complex prepositions, Phrasal verbs,
Idioms, Correlative conjunctions, Quantifiers/Uncountables, Modal idioms, when/why/how,
and Provide/Supply/Blame patterns."""

BATCH_4_TWINS = [
    # 1. 複合関係詞 (4)
    ("関係詞", "In.216 類題1", "(　　) wins this match will go to the final.", ["Whichever", "Whoever", "Whatever", "However"], 1, "人・主語「〜する人は誰でも」＝Whoever（＝Anyone who）。", 2, "adv"),
    ("関係詞", "In.216 類題2", "You can choose (　　) book you like from this shelf.", ["however", "whenever", "wherever", "whichever"], 3, "名詞 book を修飾して「どちらの〜でも」＝whichever。", 3, "adv"),
    ("関係詞", "In.216 類題3", "(　　) hard he tried, he couldn’t open the rusty gate.", ["However", "Whatever", "Whichever", "Whoever"], 0, "However + 形容詞/副詞 + S + V「どんなに〜でも」。", 3, "adv"),
    ("関係詞", "In.216 類題4", "Call me (　　) you need help with your homework.", ["however", "whenever", "whichever", "whoever"], 1, "「〜する時はいつでも」＝whenever。", 2, "jan"),

    # 2. 省略・倒置 (4)
    ("省略・倒置・強調", "In.428 類題1", "“I really enjoyed the concert.” “(　　) did I.”", ["Either", "Neither", "So", "Too"], 2, "肯定文（過去形）への同意：So + did + 主語。", 1, "nov"),
    ("省略・倒置・強調", "In.428 類題2", "“I haven’t seen Ken today.” “(　　) have I.”", ["Either", "Neither", "So", "Too"], 1, "否定文への同意：Neither + 助動詞 + 主語。", 1, "nov"),
    ("省略・倒置・強調", "In.428 類題3", "Only after the exam (　　) realize how important sleep is.", ["he did", "did he", "he does", "does he"], 1, "Only + 副詞句が文頭に出ると疑問文の語順（倒置）did he。", 3, "adv"),
    ("省略・倒置・強調", "In.428 類題4", "On the top of the hill (　　) an old stone castle.", ["stands", "is standing it", "did stand", "standing"], 0, "場所の副詞句が文頭の完全倒置：場所句 + V + S（名詞主語）。", 3, "adv"),

    # 3. 比較慣用構文 (4)
    ("比較", "In.312 類題1", "He is not so much a musician (　　) a storyteller.", ["as", "like", "than", "to"], 0, "not so much A as B「AというよりむしろB」。", 3, "adv"),
    ("比較", "In.312 類題2", "She doesn’t live in this neighborhood (　　).", ["any longer", "no longer", "any soon", "no more than"], 0, "not ~ any longer（＝no longer）「もはや〜ない」。", 2, "jan"),
    ("比較", "In.312 類題3", "There were at (　　) fifty people waiting outside the store.", ["least", "less", "little", "few"], 0, "at least「少なくとも」（反対は at most「多くても」）。", 1, "nov"),
    ("比較", "In.312 類題4", "That car costs more (　　) three million yen.", ["as", "from", "than", "to"], 2, "more than ~「〜以上（〜より多く）」。", 1, "nov"),

    # 4. 分詞構文の応用（付帯状況 with / 完了分詞構文） (4)
    ("分詞・分詞構文", "In.188 類題1", "He listened to the speech with his eyes (　　).", ["close", "closed", "closing", "to close"], 1, "付帯状況 with + O + p.p.：目は「閉じられる」側 → closed。", 2, "jan"),
    ("分詞・分詞構文", "In.188 類題2", "She walked down the street with her dog (　　) beside her.", ["run", "ran", "running", "to run"], 2, "犬は「走っている（能動）」側 → running。", 2, "jan"),
    ("分詞・分詞構文", "In.188 類題3", "(　　) finished his homework early, he went out to play soccer.", ["Have", "Having", "Being", "To have"], 1, "主節より前の完了を表す分詞構文：Having + p.p.。", 3, "adv"),
    ("分詞・分詞構文", "In.188 類題4", "Weather (　　), the picnic will be held tomorrow morning.", ["permit", "permitted", "permitting", "to permit"], 2, "独立分詞構文：Weather permitting「天気が許せば」。", 3, "adv"),

    # 5. 不定詞の応用（完了・受動・独立） (4)
    ("不定詞", "In.121 類題1", "She seems (　　) very busy yesterday.", ["to be", "to have been", "being", "having been"], 1, "主節（seems現在）より前のこと（yesterday）→ 完了不定詞 to have been。", 3, "adv"),
    ("不定詞", "In.121 類題2", "Nobody wants (　　) in front of the whole class.", ["to laugh", "to laugh at", "to be laughed", "to be laughed at"], 3, "受動不定詞＋群動詞 laugh at の at を残す！", 3, "adv"),
    ("不定詞", "In.121 類題3", "To (　　) the truth, I completely forgot about today’s meeting.", ["say", "speak", "talk", "tell"], 3, "独立不定詞：To tell the truth「実を言うと」。", 1, "nov"),
    ("不定詞", "In.121 類題4", "To make matters (　　), it started to rain just as we left.", ["bad", "worst", "worse", "badly"], 2, "To make matters worse「さらに悪いことに」。", 2, "jan"),

    # 6. 動名詞の意味上の主語・受動・完了 (4)
    ("動名詞", "In.148 類題1", "I’m angry at (　　) late without calling me.", ["he being", "him being", "him to be", "he was"], 1, "2023年1月問3型：前置詞 at の後ろ＝動名詞＋意味上の主語 him being。", 2, "jan"),
    ("動名詞", "In.148 類題2", "She doesn’t like (　　) like a small child.", ["treat", "treating", "being treated", "to treat"], 2, "「扱われること」＝受動の動名詞 being treated。", 2, "jan"),
    ("動名詞", "In.148 類題3", "Thank you for (　　) me to your birthday party.", ["invite", "invited", "inviting", "to invite"], 2, "前置詞 for の後ろは動名詞 inviting。", 1, "nov"),
    ("動名詞", "In.148 類題4", "He apologized for (　　) my message until today.", ["not reply", "not replying", "reply not", "not to reply"], 1, "動名詞の否定は直前に not：for not replying。", 2, "jan"),

    # 7. 受動態（by以外の前置詞） (4)
    ("受動態", "In.037 類題1", "Cheese is made (　　) milk.", ["by", "from", "of", "with"], 1, "化学的変化で元の材料が分からない → be made from。", 1, "nov"),
    ("受動態", "In.037 類題2", "This desk is made (　　) oak wood.", ["by", "from", "of", "in"], 2, "物理的変化で見て材料が分かる → be made of。", 1, "nov"),
    ("受動態", "In.037 類題3", "Kyoto is known (　　) its many historical temples.", ["as", "by", "for", "to"], 2, "2022年11月B1型：理由「〜で有名・知られている」＝be known for。", 1, "nov"),
    ("受動態", "In.037 類題4", "The mountain peaks were covered (　　) thick snow.", ["by", "from", "of", "with"], 3, "be covered with ~「〜で覆われている」。", 1, "nov"),

    # 8. 群前置詞 (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.990 類題1", "(　　) to the weather forecast, it will be sunny tomorrow.", ["According", "Due", "Instead", "Thanks"], 0, "according to ~「〜によれば」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.990 類題2", "In (　　) to English, she can speak Spanish fluently.", ["addition", "case", "front", "spite"], 0, "in addition to ~「〜に加えて」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.990 類題3", "We stayed home (　　) of going to the beach.", ["because", "in front", "instead", "thanks"], 2, "instead of ~「〜の代わりに」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.990 類題4", "The train was delayed (　　) to a signal problem.", ["according", "due", "next", "prior"], 1, "due to ~「〜のために（原因）」。", 2, "jan"),

    # 9. 重要熟語①（動詞＋副詞/前置詞） (4)
    ("熟語・その他", "In.950 類題1", "The outdoor festival was put (　　) until next Sunday.", ["away", "off", "on", "out"], 1, "put off ~「〜を延期する」（＝postpone）。", 2, "jan"),
    ("熟語・その他", "In.950 類題2", "She had to turn (　　) the job offer because she was moving.", ["down", "off", "on", "up"], 0, "turn down ~「（申し出・依頼を）断る」。", 2, "jan"),
    ("熟語・その他", "In.950 類題3", "The soccer match was called (　　) because of the storm.", ["in", "off", "on", "up"], 1, "call off ~「〜を中止する」（＝cancel）。", 2, "jan"),
    ("熟語・その他", "In.950 類題4", "Scientists are carrying (　　) a new study on sleep.", ["away", "off", "on", "out"], 3, "carry out ~「（実験・計画などを）実施する」。", 2, "jan"),

    # 10. 重要熟語②（形容詞・名詞含む） (4)
    ("熟語・その他", "In.920 類題1", "His parents are very proud (　　) his hard work.", ["at", "in", "of", "with"], 2, "be proud of ~「〜を誇りに思う」。", 1, "nov"),
    ("熟語・その他", "In.920 類題2", "Ms. Tanaka is in (　　) of the school library this year.", ["care", "charge", "front", "order"], 1, "be in charge of ~「〜を担当している」。", 2, "jan"),
    ("熟語・その他", "In.920 類題3", "We should take (　　) of this chance to practice English.", ["advantage", "care", "part", "place"], 0, "take advantage of ~「〜をうまく利用する」。", 2, "jan"),
    ("熟語・その他", "In.920 類題4", "This math explanation really makes (　　) to me now.", ["place", "sense", "sure", "use"], 1, "make sense「意味が通る／なるほどと思う」。", 2, "jan"),

    # 11. 接続詞の相関表現 (4)
    ("接続詞", "In.235 類題1", "Either Ken (　　) his brother has to clean the kitchen today.", ["and", "but", "nor", "or"], 3, "either A or B「AかBのどちらか」。", 1, "nov"),
    ("接続詞", "In.235 類題2", "Neither my sister (　　) I liked that scary movie.", ["and", "nor", "or", "so"], 1, "neither A nor B「AもBも〜ない」。", 2, "jan"),
    ("接続詞", "In.235 類題3", "I woke up early (　　) that I could catch the first bus.", ["as", "in order", "so", "such"], 2, "so that S can / could ~「〜できるように（目的）」。", 1, "nov"),
    ("接続詞", "In.235 類題4", "Not only the students (　　) the teacher was surprised by the news.", ["and also", "but also", "or also", "so also"], 1, "not only A but also B「AだけでなくBも」。", 1, "nov"),

    # 12. 数量・不可算名詞 (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.660 類題1", "We bought several pieces of new (　　) for our living room.", ["furniture", "furnitures", "a furniture", "furnish"], 0, "furniture は不可算名詞（a / 複数形 s は不可）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.660 類題2", "I have (　　) time left, so we can grab a quick coffee.", ["a few", "a little", "few", "little"], 1, "不可算名詞 time＋肯定「少しある」→ a little。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.660 類題3", "She had to carry two heavy pieces of (　　) alone.", ["luggage", "luggages", "a luggage", "baggages"], 0, "luggage / baggage は不可算名詞。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.660 類題4", "(　　) of students attended the open campus yesterday.", ["Hundred", "Hundreds", "Two hundreds", "The hundred"], 1, "漠然とした数「何百人もの」＝hundreds of。", 2, "jan"),

    # 13. 助動詞の慣用表現 (4)
    ("助動詞", "In.068 類題1", "It’s raining outside. We may (　　) well stay home and watch a movie.", ["as", "be", "have", "so"], 0, "may as well 原形「〜する方がましだ／〜してもよい」。", 3, "adv"),
    ("助動詞", "In.068 類題2", "I would rather walk home (　　) wait for the crowded bus.", ["as", "from", "than", "to"], 2, "would rather A than B「BするよりむしろAしたい」。", 2, "jan"),
    ("助動詞", "In.068 類題3", "You cannot be (　　) careful when crossing this busy road.", ["enough", "so", "too", "very"], 2, "cannot ~ too ...「どんなに…しても〜しすぎることはない」。", 3, "adv"),
    ("助動詞", "In.068 類題4", "You may (　　) be right about the test schedule.", ["as", "so", "too", "well"], 3, "may well 原形「〜するのももっともだ／おそらく〜だろう」。", 2, "adv"),

    # 14. 関係副詞 when / why / how (4)
    ("関係詞", "In.201 類題1", "I still remember the day (　　) we first met at the park.", ["what", "when", "where", "which"], 1, "時の先行詞 the day＋後ろが完全文 → when。", 1, "nov"),
    ("関係詞", "In.201 類題2", "That is the reason (　　) she decided to leave the team.", ["how", "when", "where", "why"], 3, "理由の先行詞 the reason → why。", 1, "nov"),
    ("関係詞", "In.201 類題3", "She didn’t like the (　　) he answered her question.", ["how", "way", "what", "why"], 1, "the way how は併用不可！the way S+V が正解。", 2, "jan"),
    ("関係詞", "In.201 類題4", "I can’t forget the moment (　　) our team won the championship.", ["what", "when", "where", "which"], 1, "時を表す先行詞 the moment → when。", 2, "jan"),

    # 15. 動詞の語法（provide / supply / blame / share） (4)
    ("動詞の語法", "In.545 類題1", "The hotel provides guests (　　) free breakfast every morning.", ["for", "from", "of", "with"], 3, "provide 人 with モノ「人に〜を提供する」。", 2, "jan"),
    ("動詞の語法", "In.545 類題2", "The company supplies clean water (　　) local schools.", ["at", "for", "to", "with"], 2, "supply モノ to 人「〜を人に供給する」。", 2, "jan"),
    ("動詞の語法", "In.545 類題3", "Don’t blame me (　　) your own careless mistake.", ["about", "for", "of", "with"], 1, "blame 人 for 理由「〜のことで人を責める」。", 2, "jan"),
    ("動詞の語法", "In.545 類題4", "Can you share your notes (　　) me after class?", ["at", "for", "to", "with"], 3, "share A with B「AをBと共有する」。", 1, "nov"),
]

assert len(BATCH_4_TWINS) == 60, f"Expected 60, got {len(BATCH_4_TWINS)}"
