# -*- coding: utf-8 -*-
"""Batch 11: 15 verb/preposition/idiom & clause nuances x 4 distinct questions = 60 Qs.
Focuses on high-frequency exam vocabulary grammar (Kyote / Shinken / High-2)."""

BATCH_11_TWINS = [
    # 1. thank / congratulate / apologize / blame (4)
    ("動詞の語法", "In.550 類題1", "I want to thank you (　　) helping me move yesterday.", ["at", "for", "of", "to"], 1, "thank 人 for 理由「〜に対して人に感謝する」。", 1, "nov"),
    ("動詞の語法", "In.550 類題2", "Everyone congratulated her (　　) winning first prize.", ["at", "for", "on", "with"], 2, "congratulate 人 on ~「〜を人に祝う」。", 2, "jan"),
    ("動詞の語法", "In.550 類題3", "He apologized to the customer (　　) the late delivery.", ["at", "for", "of", "on"], 1, "apologize to 人 for 理由「〜について人に謝る」。", 2, "jan"),
    ("動詞の語法", "In.550 類題4", "She blamed the failure (　　) the bad weather.", ["at", "for", "on", "with"], 2, "blame A on B「AをBのせいにする」（blame B for A と対比）。", 3, "adv"),

    # 2. prevent / protect / refrain / recover (4)
    ("動詞の語法", "In.556 類題1", "Sunglasses protect your eyes (　　) strong sunlight.", ["at", "from", "of", "to"], 1, "protect A from B「AをBから守る」。", 1, "nov"),
    ("動詞の語法", "In.556 類題2", "It took him two months to recover (　　) the surgery.", ["at", "from", "of", "with"], 1, "recover from ~「〜から回復する」。", 2, "jan"),
    ("動詞の語法", "In.556 類題3", "Passengers are asked to refrain (　　) using cell phones.", ["at", "for", "from", "to"], 2, "refrain from -ing「〜するのを控える」。", 3, "adv"),
    ("動詞の語法", "In.556 類題4", "He suffers (　　) severe headaches in summer.", ["at", "for", "from", "of"], 2, "suffer from ~「（病気・苦痛などに）苦しむ」。", 2, "jan"),

    # 3. replace / compare / confuse / combine (4)
    ("動詞の語法", "In.562 類題1", "Electric cars may gradually replace gasoline cars (　　) the future.", ["at", "for", "in", "on"], 2, "in the future「将来」。replace は他動詞で directly 目的語をとる。", 1, "nov"),
    ("動詞の語法", "In.562 類題2", "People often confuse my sister (　　) me because we are twins.", ["at", "for", "of", "with"], 3, "confuse A with B「AとBを混同する」。", 2, "jan"),
    ("動詞の語法", "In.562 類題3", "This café combines traditional design (　　) modern comfort.", ["as", "for", "to", "with"], 3, "combine A with B「AをBと組み合わせる」。", 2, "jan"),
    ("動詞の語法", "In.562 類題4", "Life is often compared (　　) a long journey.", ["as", "for", "of", "to"], 3, "compare A to B「AをBにたとえる」（比較なら with も可）。", 2, "jan"),

    # 4. spend / waste / be worth / have trouble (4)
    ("動名詞", "In.156 類題1", "Don’t waste your time (　　) about things you can’t change.", ["worry", "worried", "worrying", "to worry"], 2, "waste 時間 -ing「〜して時間を無駄にする」。", 2, "jan"),
    ("動名詞", "In.156 類題2", "We had no trouble (　　) the hidden café.", ["find", "finding", "found", "to find"], 1, "have no trouble (in) -ing「苦労なく〜する」。", 2, "jan"),
    ("動名詞", "In.156 類題3", "That documentary is definitely worth (　　).", ["watch", "watched", "watching", "to watch"], 2, "be worth -ing「〜する価値がある」。", 1, "nov"),
    ("動名詞", "In.156 類題4", "I had a hard time (　　) asleep on the airplane.", ["fall", "falling", "fell", "to fall"], 1, "have a hard time -ing「〜するのに苦労する」。", 2, "jan"),

    # 5. prefer / would rather / had better (4)
    ("助動詞", "In.071 類題1", "I’d rather stay home tonight (　　) go out in the rain.", ["as", "from", "than", "to"], 2, "would rather A than B（原形同士を than で結ぶ）。", 2, "jan"),
    ("助動詞", "In.071 類題2", "She prefers walking (　　) taking the crowded subway.", ["from", "over", "than", "to"], 3, "prefer -ing to -ing（to を使う！）。", 2, "jan"),
    ("助動詞", "In.071 類題3", "You’d better (　　) your umbrella just in case.", ["bring", "bringing", "brought", "to bring"], 0, "had better + 動詞の原形。", 1, "nov"),
    ("助動詞", "In.071 類題4", "He would rather (　　) tell her the truth than lie.", ["tell", "telling", "to tell", "told"], 0, "would rather + 原形。", 2, "jan"),

    # 6. be known / be made / be filled / be tired (4)
    ("受動態", "In.039 類題1", "The glass was filled (　　) cold orange juice.", ["by", "from", "of", "with"], 3, "be filled with ~「〜で満たされている」。", 1, "nov"),
    ("受動態", "In.039 類題2", "I’m tired (　　) eating the same lunch every day.", ["at", "from", "of", "to"], 2, "be tired of ~「〜に飽き飽きしている」（be tired from は「〜で疲れた」）。", 2, "jan"),
    ("受動態", "In.039 類題3", "Mt. Fuji is known (　　) people all over the world.", ["as", "by", "for", "to"], 3, "be known to 人「〜に知られている」。", 1, "nov"),
    ("受動態", "In.039 類題4", "This paper is made (　　) recycled wood.", ["by", "from", "in", "with"], 1, "元の形が分からない材料変化 → be made from。", 1, "nov"),

    # 7. look 句動詞 (4)
    ("熟語・その他", "In.930 類題1", "Could you look (　　) this word in the dictionary?", ["after", "at", "for", "up"], 3, "look up ~「（辞書などで）調べる」。", 1, "nov"),
    ("熟語・その他", "In.930 類題2", "She promised to look (　　) my cat while I’m away.", ["after", "for", "into", "up"], 0, "look after ~「〜の世話をする」。", 1, "nov"),
    ("熟語・その他", "In.930 類題3", "The police are looking (　　) the cause of the accident.", ["after", "into", "over", "up"], 1, "look into ~「〜を調査する」。", 2, "jan"),
    ("熟語・その他", "In.930 類題4", "Please look (　　) your notes before the quiz starts.", ["after", "into", "over", "up"], 2, "look over ~「〜に目を通す／見直す」。", 2, "jan"),

    # 8. bring / carry / figure / find 句動詞 (4)
    ("熟語・その他", "In.935 類題1", "I finally figured (　　) how to solve that math problem.", ["in", "off", "out", "up"], 2, "figure out ~「〜を理解する／解決策を見つける」。", 2, "jan"),
    ("熟語・その他", "In.935 類題2", "He was brought (　　) by his grandparents in Nagano.", ["about", "down", "out", "up"], 3, "bring up ~「（子どもを）育てる」。", 2, "jan"),
    ("熟語・その他", "In.935 類題3", "Can you find (　　) when the museum opens tomorrow?", ["in", "off", "out", "up"], 2, "find out ~「〜を調べて知る」。", 1, "nov"),
    ("熟語・その他", "In.935 類題4", "She carried (　　) her plan despite many difficulties.", ["away", "off", "out", "up"], 2, "carry out ~「〜を実行・遂行する」。", 2, "jan"),

    # 9. turn / put 句動詞 (4)
    ("熟語・その他", "In.938 類題1", "Firefighters quickly put (　　) the small kitchen fire.", ["away", "off", "on", "out"], 3, "put out ~「（火などを）消す」。", 2, "jan"),
    ("熟語・その他", "In.938 類題2", "Please put (　　) your coat; it’s freezing outside.", ["away", "off", "on", "out"], 2, "put on ~「（服などを）着る」。", 1, "nov"),
    ("熟語・その他", "In.938 類題3", "More than 200 people turned (　　) for the charity concert.", ["down", "off", "out", "up"], 3, "turn up「現れる／姿を見せる」。", 3, "adv"),
    ("熟語・その他", "In.938 類題4", "Please turn (　　) the volume; it’s too loud.", ["down", "off", "on", "up"], 0, "turn down ~「（音量を）下げる／（依頼を）断る」。", 1, "nov"),

    # 10. 名詞の語法・可算不可算② (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.665 類題1", "The airport staff helped us with our heavy (　　).", ["baggages", "luggage", "luggages", "a luggage"], 1, "luggage は不可算名詞。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.665 類題2", "There is still (　　) work left to do before sunset.", ["a few", "a little", "few", "many"], 1, "不可算名詞 work＋肯定「少しある」→ a little。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.665 類題3", "We need to buy some (　　) for the new office.", ["equipment", "equipments", "an equipment", "many equipment"], 0, "equipment（設備・備品）は不可算名詞。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.665 類題4", "The teacher gave us helpful (　　) on the presentation.", ["advice", "advices", "an advice", "many advices"], 0, "advice は不可算名詞。", 1, "nov"),

    # 11. 形容詞＋of / for / to / with (4)
    ("熟語・その他", "In.890 類題1", "Water is essential (　　) all living creatures.", ["at", "for", "of", "with"], 1, "be essential for/to ~「〜に不可欠である」。", 2, "jan"),
    ("熟語・その他", "In.890 類題2", "Are you fond (　　) listening to jazz music?", ["at", "for", "of", "with"], 2, "be fond of ~「〜が好きである」。", 1, "nov"),
    ("熟語・その他", "In.890 類題3", "Please be patient (　　) the younger students.", ["at", "for", "of", "with"], 3, "be patient with ~「〜に対して忍耐強い」。", 2, "jan"),
    ("熟語・その他", "In.890 類題4", "She is always polite (　　) everyone she meets.", ["at", "for", "of", "to"], 3, "be polite to ~「〜に礼儀正しい」。", 1, "nov"),

    # 12. 関係代名詞 what / that 識別 (4)
    ("関係詞", "In.209 類題1", "I agree with (　　) you said at the meeting.", ["that", "what", "which", "who"], 1, "前置詞 with の目的語＝先行詞なしの what。", 2, "jan"),
    ("関係詞", "In.209 類題2", "He told me (　　) he would arrive late.", ["that", "what", "which", "who"], 0, "後ろが完全文（he would arrive late）→ 接続詞 that！", 2, "jan"),
    ("関係詞", "In.209 類題3", "Thank you for (　　) you have done for our club.", ["that", "what", "which", "who"], 1, "done の目的語が欠けている＋前置詞 for → what。", 2, "jan"),
    ("関係詞", "In.209 類題4", "The fact (　　) she passed the test surprised everyone.", ["that", "what", "which", "who"], 0, "後ろが完全文の同格の that（which/what 不可）。", 3, "adv"),

    # 13. 接続詞（because vs because of / while vs during） (4)
    ("接続詞", "In.252 類題1", "The match was canceled (　　) the heavy snow.", ["because", "because of", "since", "though"], 1, "後ろが名詞句 the heavy snow → because of。", 1, "nov"),
    ("接続詞", "In.252 類題2", "The match was canceled (　　) it snowed heavily.", ["because", "because of", "despite", "during"], 0, "後ろが S+V 節 → because。", 1, "nov"),
    ("接続詞", "In.252 類題3", "We stayed indoors (　　) the typhoon.", ["during", "for", "while", "since"], 0, "特定の期間名詞の前 → during。", 1, "nov"),
    ("接続詞", "In.252 類題4", "Don’t touch your phone (　　) you are driving.", ["during", "for", "while", "since"], 2, "後ろが S+V 節 → while。", 1, "nov"),

    # 14. 不定詞の受動・進行・完了 (4)
    ("不定詞", "In.124 類題1", "The meeting is expected (　　) tomorrow morning.", ["hold", "holding", "to be held", "to hold"], 2, "会議は「開催される」側 → 受動不定詞 to be held。", 2, "jan"),
    ("不定詞", "In.124 類題2", "She appears (　　) her mind about the trip.", ["change", "to change", "to have changed", "changing"], 2, "すでに変えてしまった（完了・過去）→ to have changed。", 3, "adv"),
    ("不定詞", "In.124 類題3", "The package seems (　　) lost in transit.", ["get", "getting", "to get", "to have gotten"], 3, "「紛失してしまったようだ」→ 完了不定詞 to have gotten。", 3, "adv"),
    ("不定詞", "In.124 類題4", "Every student is required (　　) a uniform at school.", ["wear", "wearing", "to wear", "worn"], 2, "require O to V の受動態 → be required to wear。", 2, "jan"),

    # 15. 分詞の形容詞的用法 (4)
    ("分詞・分詞構文", "In.170 類題1", "The language (　　) in Brazil is Portuguese.", ["speak", "speaking", "spoken", "to speak"], 2, "言語は「話される」側 → spoken。", 1, "nov"),
    ("分詞・分詞構文", "In.170 類題2", "Do you know the man (　　) to our teacher?", ["talk", "talked", "talking", "to talk"], 2, "「先生と話している男性」能動 → talking。", 1, "nov"),
    ("分詞・分詞構文", "In.170 類題3", "I received a letter (　　) in French yesterday.", ["write", "writing", "written", "to write"], 2, "手紙は「書かれる」側 → written。", 1, "nov"),
    ("分詞・分詞構文", "In.170 類題4", "There were many fans (　　) outside the stadium.", ["wait", "waited", "waiting", "to wait"], 2, "「外で待っているファン」能動 → waiting。", 1, "nov"),
]

assert len(BATCH_11_TWINS) == 60, f"Expected 60, got {len(BATCH_11_TWINS)}"
