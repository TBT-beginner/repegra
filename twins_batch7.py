# -*- coding: utf-8 -*-
"""Batch 7: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers Stative verbs, have been to/gone to/in, Phrasal verb passives, Modal review,
Infinitive adverbial nuances, Gerund idioms II, Dangling/idiomatic participles,
Omitted relatives, Core conjunctions, Comparison idioms II, Reflexive/reciprocal pronouns,
Negation idioms II, Emphatic do/inversion, Quantifier nouns, and on/in verb idioms."""

BATCH_7_TWINS = [
    # 1. 進行形不可の状態動詞 (4)
    ("時制・完了形", "In.005 類題1", "This vintage watch (　　) to my grandfather for fifty years.", ["is belonging", "has belonged", "was belonging", "has been belonging"], 1, "belong は状態動詞なので進行形不可 → 現在完了 has belonged。", 2, "jan"),
    ("時制・完了形", "In.005 類題2", "I (　　) Tom since we were in elementary school.", ["am knowing", "have known", "have been knowing", "knew"], 1, "know は状態動詞。継続は完了進行形ではなく現在完了 have known。", 2, "jan"),
    ("時制・完了形", "In.005 類題3", "My family (　　) a small bakery near the river.", ["is owning", "owns", "own", "are owning"], 1, "own（所有している）は状態動詞なので単純現在形 owns。", 1, "nov"),
    ("時制・完了形", "In.005 類題4", "This soup (　　) delicious. What did you put in it?", ["is tasting", "tastes", "taste", "was tasting"], 1, "知覚・状態「〜の味がする」の taste は通常進行形にしない。", 1, "nov"),

    # 2. have been to / have gone to / have been in (4)
    ("時制・完了形", "In.013 類題1", "My sister isn’t here now. She has (　　) to Osaka for a conference.", ["been", "go", "gone", "went"], 2, "「行ってしまって今はここにいない（結果）」→ has gone to。", 1, "nov"),
    ("時制・完了形", "In.013 類題2", "How many times have you (　　) to Okinawa?", ["been", "go", "gone", "went"], 0, "経験「行ったことがある」→ have been to。", 1, "nov"),
    ("時制・完了形", "In.013 類題3", "Ken has (　　) in Canada since last September.", ["been", "gone", "go", "went"], 0, "継続「（ずっと）滞在している」→ have been in。", 2, "jan"),
    ("時制・完了形", "In.013 類題4", "Have you ever (　　) to the top of Mount Fuji?", ["been", "gone", "going", "went"], 0, "経験の疑問文 Have you ever been to ~?。", 1, "nov"),

    # 3. 群動詞の受動態 (4)
    ("受動態", "In.036 類題1", "The injured dog was well looked (　　) by the volunteers.", ["after", "at", "for", "of"], 0, "look after（世話をする）の受動態 → be looked after。", 2, "jan"),
    ("受動態", "In.036 類題2", "The old bridge will be pulled (　　) next month.", ["at", "down", "of", "with"], 1, "pull down（取り壊す）の受動態。", 3, "adv"),
    ("受動態", "In.036 類題3", "She hates being laughed (　　) in front of her classmates.", ["after", "at", "for", "to"], 1, "laugh at（あざ笑う）の受動態は at を絶対に落とさない！", 2, "jan"),
    ("受動態", "In.036 類題4", "That famous novel has been translated (　　) twenty languages.", ["by", "for", "into", "with"], 2, "translate A into B「AをBに翻訳する」。", 2, "jan"),

    # 4. 助動詞の重要対比 (4)
    ("助動詞", "In.060 類題1", "He (　　) be tired after running a full marathon.", ["can", "must", "need", "shouldn’t"], 1, "根拠のある強い推量「〜に違いない」＝must。", 1, "nov"),
    ("助動詞", "In.060 類題2", "That story (　　) be true! Nobody could jump that high.", ["can’t", "must", "mustn’t", "needn’t"], 0, "2020年11月問3型：否定の推量「〜のはずがない」＝can’t。", 1, "nov"),
    ("助動詞", "In.060 類題3", "(　　) I use your charger for a few minutes?", ["Must", "May", "Need", "Shouldn’t"], 1, "丁寧な許可を求める表現＝May I ~?。", 1, "nov"),
    ("助動詞", "In.060 類題4", "My uncle (　　) to smoke, but he quit five years ago.", ["is used", "used", "was used", "would"], 1, "過去の状態・習慣「以前は〜していた」＝used to + 原形。", 1, "nov"),

    # 5. 不定詞の副詞的用法（結果・判断の根拠） (4)
    ("不定詞", "In.102 類題1", "He grew up to (　　) a world-famous violinist.", ["be", "being", "been", "is"], 0, "不定詞の結果用法「成長して〜になった」。", 2, "jan"),
    ("不定詞", "In.102 類題2", "You must be crazy (　　) outside without a coat in this snow.", ["go", "going", "to go", "went"], 2, "判断の根拠「〜するなんて（無茶だ）」＝to V。", 2, "jan"),
    ("不定詞", "In.102 類題3", "I hurried to the station, only (　　) that the train had left.", ["find", "finding", "to find", "found"], 2, "結果の慣用表現：only to V「〜したが結局…だった」。", 3, "adv"),
    ("不定詞", "In.102 類題4", "She opened the window (　　) some fresh air into the room.", ["let", "letting", "to let", "lets"], 2, "目的を表す副詞的用法「〜するために」。", 1, "nov"),

    # 6. 動名詞の慣用表現② (4)
    ("動名詞", "In.158 類題1", "It is no use (　　) over spilled milk.", ["cry", "crying", "to cry", "cried"], 1, "It is no use -ing「〜しても無駄だ」。", 2, "jan"),
    ("動名詞", "In.158 類題2", "There is no (　　) what will happen tomorrow.", ["know", "knowing", "known", "to know"], 1, "There is no -ing「〜することはできない」。", 3, "adv"),
    ("動名詞", "In.158 類題3", "Mom is busy (　　) dinner for the guests tonight.", ["cook", "cooked", "cooking", "to cook"], 2, "be busy -ing「〜するのに忙しい」。", 1, "nov"),
    ("動名詞", "In.158 類題4", "I’m used (　　) early on weekdays.", ["get up", "getting up", "to get up", "to getting up"], 3, "be used to -ing「〜することに慣れている」。", 2, "jan"),

    # 7. 慣用的な独立分詞構文 (4)
    ("分詞・分詞構文", "In.189 類題1", "Generally (　　), Japanese trains are very punctual.", ["speak", "speaking", "spoken", "to speak"], 1, "generally speaking「一般的に言えば」。", 2, "jan"),
    ("分詞・分詞構文", "In.189 類題2", "(　　) from the sky, it’s going to rain soon.", ["Judge", "Judged", "Judging", "To judge"], 2, "judging from ~「〜から判断すると」。", 2, "jan"),
    ("分詞・分詞構文", "In.189 類題3", "(　　) his age, he runs remarkably fast.", ["Consider", "Considered", "Considering", "To consider"], 2, "considering ~「〜を考慮すると」。", 2, "jan"),
    ("分詞・分詞構文", "In.189 類題4", "Strictly (　　), this rule applies to all first-year students.", ["speak", "speaking", "spoken", "to speak"], 1, "strictly speaking「厳密に言えば」。", 3, "adv"),

    # 8. 目的格関係代名詞の省略・接触節 (4)
    ("関係詞", "In.195 類題1", "The movie (　　) we watched last night was really moving.", ["what", "where", "which", "whose"], 2, "モノ＋目的格の関係代名詞 which（または省略可）。", 1, "nov"),
    ("関係詞", "In.195 類題2", "She is the person (　　) I want to introduce to you.", ["what", "which", "whom", "whose"], 2, "人＋目的格の関係代名詞 whom（who / that / 省略も可）。", 2, "jan"),
    ("関係詞", "In.195 類題3", "The time (　　) we spent together in Hokkaido was unforgettable.", ["that", "what", "when", "where"], 0, "spent の目的語が欠けている → 関係代名詞 that/which（when 不可！）。", 3, "adv"),
    ("関係詞", "In.195 類題4", "Everything (　　) he said turned out to be true.", ["that", "what", "where", "who"], 0, "先行詞 Everything の後ろは that（what 不可）。", 2, "jan"),

    # 9. 接続詞（since / whether / because / although） (4)
    ("接続詞", "In.240 類題1", "I’m not sure (　　) he will join us tonight or not.", ["that", "what", "whether", "which"], 2, "〜かどうか（… or not）＝whether（that 不可）。", 1, "nov"),
    ("接続詞", "In.240 類題2", "(　　) it’s already late, let’s continue tomorrow morning.", ["Because of", "Despite", "Since", "Unless"], 2, "理由を表す接続詞 Since「〜なので」（後ろが S+V）。", 1, "nov"),
    ("接続詞", "In.240 類題3", "I have been busy (　　) the new semester started.", ["by", "for", "since", "until"], 2, "現在完了＋過去の起点節 → since。", 1, "nov"),
    ("接続詞", "In.240 類題4", "(　　) I studied hard, I failed to pass the test.", ["Although", "Because", "Despite", "Since"], 0, "逆接の接続詞 Although「〜だけれども」。", 1, "nov"),

    # 10. 比較の重要表現② (4)
    ("比較", "In.318 類題1", "She doesn’t even know English, (　　) less French.", ["many", "more", "much", "very"], 2, "否定文＋much less ~「まして〜はなおさらない」。", 3, "adv"),
    ("比較", "In.318 類題2", "This is the same camera (　　) I lost last summer.", ["as", "that", "which", "than"], 1, "全く同一のもの＝the same A that ~（同種別物なら as）。", 3, "adv"),
    ("比較", "In.318 類題3", "He is as honest a boy (　　) you will ever meet.", ["as", "so", "than", "that"], 0, "as + 形容詞 + a + 単数名詞 + as ~ の語順。", 3, "adv"),
    ("比較", "In.318 類題4", "I want to learn (　　) much about history as possible.", ["as", "more", "so", "very"], 0, "as much ~ as possible「できるだけ多く」。", 1, "nov"),

    # 11. 再帰代名詞・相互代名詞 (4)
    ("代名詞", "In.342 類題1", "Please help (　　) to some sandwiches and juice.", ["you", "your", "yours", "yourself"], 3, "help oneself to ~「（飲食物などを）自由に取って食べる」。", 1, "nov"),
    ("代名詞", "In.342 類題2", "We enjoyed (　　) at the summer music festival.", ["us", "our", "ours", "ourselves"], 3, "enjoy oneself「楽しむ」。", 1, "nov"),
    ("代名詞", "In.342 類題3", "Ken and Yuta often help (　　) with homework.", ["each other", "another", "others", "the other"], 0, "each other「お互いに（2人）」。", 1, "nov"),
    ("代名詞", "In.342 類題4", "She managed to fix the bicycle by (　　).", ["her", "hers", "herself", "she"], 2, "by oneself「ひとりで（独力で）」。", 1, "nov"),

    # 12. 否定の慣用②（no sooner ~ than / at all） (4)
    ("否定", "In.415 類題1", "No sooner had I arrived home (　　) it started to rain.", ["before", "since", "than", "when"], 2, "No sooner had S p.p. than ~「〜するとすぐに」。", 3, "adv"),
    ("否定", "In.415 類題2", "I don’t mind waiting here (　　) all.", ["at", "for", "in", "of"], 0, "not ~ at all「少しも〜ない」。", 1, "nov"),
    ("否定", "In.415 類題3", "She wasn’t surprised in the (　　).", ["last", "least", "less", "little"], 1, "not ~ in the least「少しも〜ない」。", 3, "adv"),
    ("否定", "In.415 類題4", "He is (　　) longer a member of our club.", ["any", "no", "not", "never"], 1, "no longer「もはや〜ない」。", 1, "nov"),

    # 13. 動詞の強調 do / does / did (4)
    ("省略・倒置・強調", "In.440 類題1", "I (　　) hope you will enjoy your trip to Kyoto.", ["am", "do", "have", "was"], 1, "一般動詞の直前に do を置いて「本当に〜する」と強調。", 2, "jan"),
    ("省略・倒置・強調", "In.440 類題2", "She (　　) tell me the truth yesterday, even though it was hard.", ["did", "do", "does", "was"], 0, "過去形の強調：did + 動詞の原形。", 2, "jan"),
    ("省略・倒置・強調", "In.440 類題3", "(　　) careful when you walk on the wet floor!", ["Be", "Do", "Is", "Are"], 0, "形容詞 careful への命令文は Be careful!", 1, "nov"),
    ("省略・倒置・強調", "In.440 類題4", "So cold (　　) that the lake froze overnight.", ["it was", "was it", "it is", "is it"], 1, "So + 形容詞が文頭に出た倒置：So cold was it that ~。", 3, "adv"),

    # 14. 数量・名詞の慣用（amount of / number of / pair of） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.675 類題1", "A large (　　) of money was spent on the new stadium.", ["amount", "many", "number", "few"], 0, "不可算名詞 money の「量」＝an amount of。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.675 類題2", "A large (　　) of students volunteered to clean the park.", ["amount", "little", "much", "number"], 3, "可算名詞複数 students の「数」＝a number of。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.675 類題3", "I bought a new (　　) of jeans yesterday.", ["piece", "pair", "slice", "cup"], 1, "2つで1組のもの（jeans / glasses / scissors）＝a pair of。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.675 類題4", "Would you like a (　　) of cake with your tea?", ["pair", "piece", "pair of", "cup"], 1, "ケーキ1切れ＝a piece of cake。", 1, "nov"),

    # 15. 動詞＋前置詞の定番（rely on / depend on / insist on / succeed in） (4)
    ("動詞の語法", "In.595 類題1", "You can always rely (　　) her to keep her promises.", ["at", "for", "in", "on"], 3, "rely on ~「〜を頼りにする」。", 1, "nov"),
    ("動詞の語法", "In.595 類題2", "Our picnic plans depend (　　) the weather tomorrow.", ["at", "for", "in", "on"], 3, "depend on ~「〜次第である／〜に頼る」。", 1, "nov"),
    ("動詞の語法", "In.595 類題3", "He finally succeeded (　　) passing the difficult exam.", ["at", "in", "on", "to"], 1, "succeed in -ing「〜することに成功する」。", 2, "jan"),
    ("動詞の語法", "In.595 類題4", "She insisted (　　) paying for everyone’s dinner.", ["at", "for", "in", "on"], 3, "insist on -ing「〜することを強く主張する」。", 2, "jan"),
]

assert len(BATCH_7_TWINS) == 60, f"Expected 60, got {len(BATCH_7_TWINS)}"
