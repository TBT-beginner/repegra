# -*- coding: utf-8 -*-
"""Batch 8: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers Perfect tense adverbs, Progressive/Perfect passive, Modal nuances,
Infinitive idioms (too/enough/so as to), regret/mean/forget/stop, Participle clauses,
Prep+which rewrites, No matter / now that, Advanced comparisons, those who / such as,
Agreement edge cases, how come / what if, Contrast prepositions, Phrasal verbs III,
and distinguish / substitute / prohibit / discourage."""

BATCH_8_TWINS = [
    # 1. 完了形の副詞（already / yet / just / ever） (4)
    ("時制・完了形", "In.015 類題1", "Has the package from Tokyo arrived (　　)?", ["already", "ever", "just", "yet"], 3, "疑問文・否定文の文末で「もう／まだ」＝yet。", 1, "nov"),
    ("時制・完了形", "In.015 類題2", "We have (　　) finished checking all twenty papers.", ["already", "ever", "never", "yet"], 0, "肯定文の完了「すでに〜し終えた」＝already。", 1, "nov"),
    ("時制・完了形", "In.015 類題3", "I have (　　) seen a real panda in my life.", ["already", "just", "never", "yet"], 2, "経験の否定「一度も〜ない」＝never。", 1, "nov"),
    ("時制・完了形", "In.015 類題4", "The train had (　　) left when we ran onto the platform.", ["ever", "just", "since", "yet"], 1, "過去完了＋「ちょうど〜したところだった」＝just。", 2, "jan"),

    # 2. 進行形受動態・完了形受動態 (4)
    ("受動態", "In.034 類題1", "The dining hall (　　) cleaned right now, so please wait outside.", ["is", "is being", "has", "was"], 1, "right now＋「今掃除されている最中」→ is being cleaned。", 2, "jan"),
    ("受動態", "In.034 類題2", "Our school gym (　　) repaired yet, so we can’t use it today.", ["hasn’t", "hasn’t been", "isn’t", "wasn’t being"], 1, "2020年11月問2型：完了形の受動態＋yet → hasn’t been repaired。", 2, "jan"),
    ("受動態", "In.034 類題3", "When I turned on the TV, the soccer match (　　) broadcast live.", ["is being", "was being", "has been", "will be"], 1, "過去のある時点で進行中だった受動態 → was being broadcast。", 3, "adv"),
    ("受動態", "In.034 類題4", "All the tickets for the summer festival have (　　) sold out.", ["already", "already been", "being", "been already"], 1, "現在完了の受動態の語順：have already been + p.p.。", 2, "jan"),

    # 3. 助動詞＋進行形・used to vs would (4)
    ("助動詞", "In.064 類題1", "Don’t call him now. He (　　) be sleeping after his night shift.", ["can’t", "may", "mustn’t", "shouldn’t"], 1, "「今ごろ寝ているかもしれない」推量 may be -ing。", 2, "jan"),
    ("助動詞", "In.064 類題2", "There (　　) be a large park where this shopping mall stands.", ["got used to", "used to", "was used to", "would"], 1, "過去の状態（存在）には would ではなく used to を使う！", 2, "jan"),
    ("助動詞", "In.064 類題3", "She (　　) be at home; the lights are all off and her car is gone.", ["can’t", "must", "ought", "should"], 0, "根拠のある否定推量「家にいるはずがない」＝can’t。", 1, "nov"),
    ("助動詞", "In.064 類題4", "We (　　) leave early if we want to get good seats.", ["had better", "had better to", "would better", "ought"], 0, "had better + 原形「〜した方がよい」。", 1, "nov"),

    # 4. 不定詞の慣用構文（too ~ to / so as to / in order to） (4)
    ("不定詞", "In.115 類題1", "The box was (　　) heavy for me to lift alone.", ["enough", "so", "too", "very"], 2, "too + 形容詞 + for 人 + to V「〜すぎて…できない」。", 1, "nov"),
    ("不定詞", "In.115 類題2", "He spoke slowly so (　　) to make everyone understand.", ["as", "for", "that", "which"], 0, "so as to V「〜するために」（＝in order to V）。", 2, "jan"),
    ("不定詞", "In.115 類題3", "She turned down the music in order (　　) to wake the baby.", ["don’t", "no", "not", "without"], 2, "否定の目的：in order not to V「〜しないように」。", 2, "jan"),
    ("不定詞", "In.115 類題4", "The coffee is hot (　　) to keep us warm on the hike.", ["enough", "so", "too", "very"], 0, "形容詞 + enough to V「〜するのに十分…だ」。", 1, "nov"),

    # 5. regret / mean / forget / stop（to V vs -ing） (4)
    ("動名詞", "In.146 類題1", "I regret (　　) you that your application was not accepted.", ["inform", "informing", "to inform", "informed"], 2, "regret to tell/inform「残念ながら〜とお知らせする」。", 3, "adv"),
    ("動名詞", "In.146 類題2", "I really regret (　　) my best friend such a harsh thing.", ["say", "saying", "to say", "said"], 1, "regret -ing「過去に〜したことを後悔している」。", 2, "jan"),
    ("動名詞", "In.146 類題3", "Taking the earlier flight means (　　) up at four in the morning.", ["get", "getting", "to get", "got"], 1, "mean -ing「〜することを意味する・伴う」。", 3, "adv"),
    ("動名詞", "In.146 類題4", "Don’t forget (　　) the front door before going to bed.", ["lock", "locking", "to lock", "locked"], 2, "これからすること＝forget to V（忘れないで〜する）。", 1, "nov"),

    # 6. 分詞構文の同時・理由・条件 (4)
    ("分詞・分詞構文", "In.180 類題1", "(　　) up the hill, we found a small shrine hidden in the trees.", ["Walk", "Walked", "Walking", "To walking"], 2, "能動の分詞構文「丘を歩いて登っているとき」＝Walking。", 2, "jan"),
    ("分詞・分詞構文", "In.180 類題2", "(　　) tired, I decided to go straight home after school.", ["Feel", "Feeling", "Felt", "To feel"], 1, "理由の分詞構文「疲れていたので」＝Feeling tired。", 2, "jan"),
    ("分詞・分詞構文", "In.180 類題3", "(　　) left at the corner, you’ll see the post office.", ["Turn", "Turned", "Turning", "To turn"], 2, "条件の分詞構文「角を左に曲がれば」＝Turning left。", 2, "jan"),
    ("分詞・分詞構文", "In.180 類題4", "He sat by the window, (　　) a cup of hot tea.", ["drink", "drank", "drinking", "drunk"], 2, "付帯状況の分詞構文「熱い紅茶を飲みながら」。", 1, "nov"),

    # 7. 関係副詞と前置詞＋whichの書き換え (4)
    ("関係詞", "In.202 類題1", "The park (　　) we played baseball is now a parking lot.", ["what", "when", "where", "which"], 2, "場所＋完全文 → where（＝in which）。", 1, "nov"),
    ("関係詞", "In.202 類題2", "Sunday is the day (　　) most shops in this town are closed.", ["on which", "in which", "at which", "to which"], 0, "曜日の前置詞は on → on which（＝when）。", 2, "jan"),
    ("関係詞", "In.202 類題3", "That is the reason (　　) I missed the morning class.", ["for which", "at which", "on which", "to which"], 0, "reason に呼応する前置詞は for → for which（＝why）。", 2, "jan"),
    ("関係詞", "In.202 類題4", "I’ll show you the hotel (　　) we stayed during our trip.", ["at which", "which", "who", "whom"], 0, "stay at a hotel → at which（＝where）。", 2, "jan"),

    # 8. No matter / now that / even though (4)
    ("接続詞", "In.270 類題1", "No (　　) how busy you are, you should eat breakfast.", ["care", "matter", "mind", "problem"], 1, "No matter how + 形容詞/副詞「どんなに〜でも」。", 2, "jan"),
    ("接続詞", "In.270 類題2", "(　　) that the exams are over, we can finally relax.", ["Even", "Now", "Once", "So"], 1, "now that S+V「今や〜なので（状況変化の理由）」。", 3, "adv"),
    ("接続詞", "In.270 類題3", "He went jogging (　　) though it was very cold outside.", ["even", "just", "only", "still"], 0, "even though「〜だけれども（事実の譲歩）」。", 1, "nov"),
    ("接続詞", "In.270 類題4", "I’ll support your choice no matter (　　) happens.", ["how", "what", "when", "where"], 1, "no matter what happens「何が起ころうとも」。", 2, "jan"),

    # 9. 比較の応用（all the more / not more than / less than） (4)
    ("比較", "In.320 類題1", "I like this bag all the (　　) because it’s handmade.", ["better", "best", "good", "well"], 0, "all the better for/because ~「〜のせいでなおさら良い」。", 3, "adv"),
    ("比較", "In.320 類題2", "The ticket costs (　　) than 1,000 yen, so it’s very affordable.", ["fewer", "less", "little", "few"], 1, "金額1,000円（ひとまとまり・不可算的）→ less than。", 2, "jan"),
    ("比較", "In.320 類題3", "She is (　　) older than me; we were born in the same year.", ["far", "much", "slightly", "very"], 2, "比較級を「少し」弱めに修飾するのは slightly / a bit（very 不可）。", 2, "jan"),
    ("比較", "In.320 類題4", "Health is (　　) valuable than money.", ["far", "far more", "more far", "very more"], 1, "far は比較級 more valuable の直前に置く。", 2, "jan"),

    # 10. 代名詞（those who / such ~ as） (4)
    ("代名詞", "In.355 類題1", "Heaven helps (　　) who help themselves.", ["it", "that", "them", "those"], 3, "those who ~「〜する人々（不特定多数）」。", 2, "jan"),
    ("代名詞", "In.355 類題2", "This dictionary is better than the (　　) I used last year.", ["it", "one", "ones", "that"], 1, "特定の「修飾語句がついた単数のもの」＝the one。", 2, "jan"),
    ("代名詞", "In.355 類題3", "Countries (　　) as Japan and Korea are in East Asia.", ["like", "so", "such", "that"], 2, "such A as B「BのようなA（例示）」。", 1, "nov"),
    ("代名詞", "In.355 類題4", "I want to buy shoes like (　　) in the shop window.", ["it", "one", "that", "those"], 3, "複数名詞 shoes を受ける指示代名詞＝those。", 2, "jan"),

    # 11. 主語と動詞の一致（応用） (4)
    ("主語と動詞の一致", "In.385 類題1", "The teacher, together with her students, (　　) visiting the museum.", ["are", "is", "were", "have been"], 1, "A together with B の動詞は A（The teacher：単数）に一致。", 3, "adv"),
    ("主語と動詞の一致", "In.385 類題2", "One of the books that (　　) on the desk is mine.", ["are", "is", "was", "has been"], 0, "関係詞節の先行詞は books（複数）→ are！", 3, "adv"),
    ("主語と動詞の一致", "In.385 類題3", "Each of the players (　　) given a uniform yesterday.", ["are", "is", "was", "were"], 2, "Each of 複数名詞 は単数扱い → was。", 2, "jan"),
    ("主語と動詞の一致", "In.385 類題4", "Learning foreign languages (　　) a lot of time and effort.", ["take", "takes", "are taking", "have taken"], 1, "動名詞句が主語の場合は単数扱い → takes。", 2, "jan"),

    # 12. 疑問詞の応用（how come / what if / whichever） (4)
    ("疑問文", "In.470 類題1", "How (　　) you didn’t answer my phone call last night?", ["come", "did", "does", "was"], 0, "How come S+V?「どうして〜なの？」（後ろは平叙文語順）。", 3, "adv"),
    ("疑問文", "In.470 類題2", "(　　) if the bus doesn’t come on time?", ["How", "What", "When", "Why"], 1, "What if S+V?「もし〜したらどうなる？」。", 2, "jan"),
    ("疑問文", "In.470 類題3", "(　　) do you prefer, tea or coffee?", ["How", "What", "Which", "Who"], 2, "限定された2択から選ぶ疑問詞＝Which。", 1, "nov"),
    ("疑問文", "In.470 類題4", "Do you know (　　) invented the telephone?", ["did who", "who", "whom", "whose"], 1, "who が主語のときは平叙文語順のまま who invented。", 2, "jan"),

    # 13. 前置詞（against / except for / apart from / despite） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.762 類題1", "Many residents are strongly (　　) the new highway plan.", ["about", "against", "beside", "toward"], 1, "be against ~「〜に反対である」（反対は be for ~）。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.762 類題2", "Your essay is great (　　) for a few spelling mistakes.", ["apart", "besides", "except", "instead"], 2, "except for ~「〜を除けば（全体評価の例外）」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.762 類題3", "Please lean the umbrella (　　) the wall.", ["against", "among", "through", "within"], 0, "接触・立てかけ「壁に立てかけて」＝against。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.762 類題4", "(　　) the heavy traffic, we arrived at the airport on time.", ["Although", "Because", "Despite", "Though"], 2, "名詞句 the heavy traffic の前で「〜にもかかわらず」＝Despite。", 2, "jan"),

    # 14. 句動詞③（get over / break out / make up for / run out of） (4)
    ("熟語・その他", "In.970 類題1", "It took her weeks to get (　　) the bad cold.", ["away", "off", "over", "through"], 2, "get over ~「（病気・困難などから）回復する／乗り越える」。", 2, "jan"),
    ("熟語・その他", "In.970 類題2", "A big fire broke (　　) in the old warehouse last night.", ["down", "off", "out", "up"], 2, "break out「（火事・戦争・病気などが）突然発生する」。", 2, "jan"),
    ("熟語・その他", "In.970 類題3", "We have run out (　　) printer paper in the office.", ["at", "from", "of", "with"], 2, "run out of ~「〜を使い果たす／切らす」。", 2, "jan"),
    ("熟語・その他", "In.970 類題4", "I worked extra hours to make up (　　) my absence.", ["for", "from", "of", "to"], 0, "make up for ~「〜の埋め合わせをする」。", 3, "adv"),

    # 15. distinguish / substitute / prohibit / discourage (4)
    ("動詞の語法", "In.610 類題1", "It’s hard to distinguish one twin (　　) the other.", ["between", "from", "of", "with"], 1, "distinguish A from B「AをBから区別する」。", 2, "jan"),
    ("動詞の語法", "In.610 類題2", "The law prohibits people (　　) smoking in public parks.", ["at", "by", "from", "of"], 2, "prohibit O from -ing「Oが〜するのを禁じる」。", 2, "jan"),
    ("動詞の語法", "In.610 類題3", "You can substitute honey (　　) sugar in this recipe.", ["for", "from", "of", "with"], 0, "substitute A for B「Bの代わりにAを使う」。", 3, "adv"),
    ("動詞の語法", "In.610 類題4", "His parents tried to discourage him (　　) quitting school.", ["at", "for", "from", "to"], 2, "discourage O from -ing「Oに〜するのを思いとどまらせる」。", 3, "adv"),
]

assert len(BATCH_8_TWINS) == 60, f"Expected 60, got {len(BATCH_8_TWINS)}"
