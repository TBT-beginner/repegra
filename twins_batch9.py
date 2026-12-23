# -*- coding: utf-8 -*-
"""Batch 9: 15 verb collocations, confusing verbs, phrasal verbs, adjective+prep,
and prepositional phrases x 4 distinct questions = 60 Qs."""

BATCH_9_TWINS = [
    # 1. say / speak / talk / tell (4)
    ("動詞の語法", "In.495 類題1", "How many languages can your cousin (　　)?", ["say", "speak", "talk", "tell"], 1, "言語を話す＝speak。", 1, "nov"),
    ("動詞の語法", "In.495 類題2", "Can you (　　) the difference between these two photos?", ["say", "speak", "talk", "tell"], 3, "tell the difference（違いを見分ける）。", 2, "jan"),
    ("動詞の語法", "In.495 類題3", "What did the weather report (　　) about tomorrow?", ["say", "speak", "talk", "tell"], 0, "発言・報道の内容を直接目的語にとる＝say。", 1, "nov"),
    ("動詞の語法", "In.495 類題4", "We spent an hour (　　) about our summer vacation plans.", ["saying", "speaking", "talking", "telling"], 2, "talk about ~「〜について話し合う」。", 1, "nov"),

    # 2. lie / lay / rise / raise (4)
    ("動詞の語法", "In.482 類題1", "Please (　　) your hand if you have any questions.", ["arise", "raise", "rise", "rose"], 1, "他動詞「（手・値段などを）上げる」＝raise。", 1, "nov"),
    ("動詞の語法", "In.482 類題2", "The sun (　　) early in summer and sets late.", ["raises", "rises", "rose", "lay"], 1, "自動詞「昇る／上がる」＝rise。", 1, "nov"),
    ("動詞の語法", "In.482 類題3", "I was so tired that I (　　) down on the sofa for an hour.", ["laid", "lain", "lay", "lied"], 2, "自動詞 lie（横になる）の過去形は lay。", 3, "adv"),
    ("動詞の語法", "In.482 類題4", "She carefully (　　) the fragile glass box on the table.", ["laid", "lain", "lay", "lied"], 0, "他動詞 lay（〜を置く）の過去形は laid。", 3, "adv"),

    # 3. borrow / lend / rent (4)
    ("動詞の語法", "In.508 類題1", "Could you (　　) me your eraser for a second?", ["borrow", "lend", "rent", "use"], 1, "人に貸す＝lend 人 モノ。", 1, "nov"),
    ("動詞の語法", "In.508 類題2", "I need to (　　) three books from the city library.", ["borrow", "lend", "give", "pay"], 0, "人・場所から借りる＝borrow A from B。", 1, "nov"),
    ("動詞の語法", "In.508 類題3", "They decided to (　　) a small apartment near the university.", ["borrow", "lend", "rent", "owe"], 2, "お金を払って借りる＝rent。", 1, "nov"),
    ("動詞の語法", "In.508 類題4", "My uncle lent his camping tent (　　) our family.", ["at", "for", "from", "to"], 3, "lend モノ to 人（borrow は from）。", 1, "nov"),

    # 4. fit / suit / match (4)
    ("動詞の語法", "In.515 類題1", "This blue jacket really (　　) your white shoes.", ["fits", "matches", "suits", "wears"], 1, "色・柄・雰囲気が調和する＝match。", 2, "jan"),
    ("動詞の語法", "In.515 類題2", "These sneakers don’t (　　) me; they are too tight.", ["fit", "match", "suit", "put"], 0, "サイズ・形がぴったり合う＝fit。", 2, "jan"),
    ("動詞の語法", "In.515 類題3", "Short hair really (　　) you! It looks great.", ["fits", "matches", "suits", "wears"], 2, "スタイル・色・日程が人に似合う／合う＝suit。", 2, "jan"),
    ("動詞の語法", "In.515 類題4", "Saturday afternoon (　　) me best for our meeting.", ["fits", "keeps", "matches", "suits"], 3, "都合がよい・適している＝suit。", 2, "jan"),

    # 5. leave / remain / stay / keep (4)
    ("動詞の語法", "In.488 類題1", "Please (　　) seated until the plane comes to a complete stop.", ["keep", "leave", "remain", "stay"], 2, "remain + 過去分詞/形容詞「〜のままでいる」。", 2, "jan"),
    ("動詞の語法", "In.488 類題2", "Don’t (　　) the refrigerator door open while cooking.", ["become", "leave", "remain", "stay"], 1, "leave + O + 形容詞「Oを〜のままにしておく」。", 1, "nov"),
    ("動詞の語法", "In.488 類題3", "We (　　) calm during the sudden blackout last night.", ["kept", "left", "made", "put"], 0, "keep + 形容詞「〜の状態を保つ」（keep calm）。", 1, "nov"),
    ("動詞の語法", "In.488 類題4", "Only a few cookies (　　) in the jar.", ["kept", "remained", "stayed", "left"], 1, "「（まだ）残っている」自動詞 remain。", 2, "jan"),

    # 6. make / do コロケーション (4)
    ("熟語・その他", "In.905 類題1", "You need to (　　) a decision before Friday.", ["do", "have", "make", "take"], 2, "make a decision「決定する」。", 1, "nov"),
    ("熟語・その他", "In.905 類題2", "Could you (　　) me a favor and carry this box?", ["do", "give", "make", "take"], 0, "2023年11月問5型：do 人 a favor「頼みを聞く」。", 1, "nov"),
    ("熟語・その他", "In.905 類題3", "She has (　　) great progress in English this year.", ["done", "given", "made", "taken"], 2, "make progress「進歩する」（progress は不可算）。", 2, "jan"),
    ("熟語・その他", "In.905 類題4", "I usually (　　) the dishes right after dinner.", ["do", "make", "take", "keep"], 0, "do the dishes「皿を洗う」。", 1, "nov"),

    # 7. take コロケーション (4)
    ("熟語・その他", "In.910 類題1", "The next Olympics will take (　　) in four years.", ["care", "part", "place", "turn"], 2, "take place「開催される／起こる」。", 1, "nov"),
    ("熟語・その他", "In.910 類題2", "More than fifty students took (　　) in the clean-up event.", ["care", "part", "place", "time"], 1, "take part in ~「〜に参加する」。", 1, "nov"),
    ("熟語・その他", "In.910 類題3", "Please take your (　　); there’s no need to rush.", ["minute", "place", "time", "turn"], 2, "take one’s time「ゆっくりやる／急がない」。", 1, "nov"),
    ("熟語・その他", "In.910 類題4", "We take (　　) walking the dog every morning.", ["care", "part", "time", "turns"], 3, "2024年1月B2型：take turns -ing「交代で〜する」。", 2, "jan"),

    # 8. get 句動詞 (4)
    ("熟語・その他", "In.940 類題1", "Do you get (　　) well with your new roommates?", ["along", "away", "off", "over"], 0, "get along (well) with ~「〜と仲良くやる」。", 1, "nov"),
    ("熟語・その他", "In.940 類題2", "Don’t forget to get (　　) the bus at the third stop.", ["along", "into", "off", "up"], 2, "乗り物（バス・電車）から降りる＝get off。", 1, "nov"),
    ("熟語・その他", "In.940 類題3", "Let’s get (　　) of this old broken chair.", ["away", "off", "out", "rid"], 3, "get rid of ~「〜を取り除く／処分する」。", 2, "jan"),
    ("熟語・その他", "In.940 類題4", "We finally got (　　) to Tokyo after a three-hour drive.", ["along", "back", "down", "rid"], 1, "get back to ~「〜に戻る」。", 1, "nov"),

    # 9. go / keep 句動詞 (4)
    ("熟語・その他", "In.945 類題1", "Please keep (　　) practicing; you’re getting better!", ["away", "in", "on", "out"], 2, "keep on -ing「〜し続ける」。", 1, "nov"),
    ("熟語・その他", "In.945 類題2", "The fire alarm suddenly went (　　) during third period.", ["down", "off", "out", "up"], 1, "go off「（警報・目覚ましが）鳴る」。", 2, "jan"),
    ("熟語・その他", "In.945 類題3", "Keep (　　) touch with me after you move to Okinawa!", ["at", "in", "on", "with"], 1, "keep in touch with ~「〜と連絡を取り合う」。", 1, "nov"),
    ("熟語・その他", "In.945 類題4", "The milk will go (　　) if you leave it out of the fridge.", ["bad", "off", "out", "up"], 0, "go bad「（食べ物が）腐る・傷む」。", 2, "jan"),

    # 10. set / cut 句動詞 (4)
    ("熟語・その他", "In.955 類題1", "We set (　　) early in the morning to avoid traffic.", ["down", "off", "over", "up"], 1, "set off / out「出発する」。", 2, "jan"),
    ("熟語・その他", "In.955 類題2", "They plan to set (　　) a new community library next year.", ["down", "off", "out", "up"], 3, "set up ~「〜を設立・設置する」。", 2, "jan"),
    ("熟語・その他", "In.955 類題3", "I’m trying to cut (　　) on sugary drinks for my health.", ["down", "in", "off", "up"], 0, "cut down on ~「〜を減らす」。", 2, "jan"),
    ("熟語・その他", "In.955 類題4", "Our phone call was suddenly cut (　　) in the tunnel.", ["down", "off", "out", "up"], 1, "cut off「（通話・供給などを）切断する」。", 2, "jan"),

    # 11. 形容詞＋前置詞① (of / with) (4)
    ("熟語・その他", "In.880 類題1", "This small boat is capable (　　) carrying ten passengers.", ["at", "for", "of", "with"], 2, "be capable of -ing「〜する能力がある」。", 2, "jan"),
    ("熟語・その他", "In.880 類題2", "Are you aware (　　) the deadline for the application?", ["at", "of", "on", "to"], 1, "be aware of ~「〜に気づいている／知っている」。", 2, "jan"),
    ("熟語・その他", "In.880 類題3", "I’m quite familiar (　　) this neighborhood.", ["at", "for", "of", "with"], 3, "人 be familiar with モノ「〜をよく知っている」。", 2, "jan"),
    ("熟語・その他", "In.880 類題4", "The manager was pleased (　　) our quick response.", ["at", "of", "to", "with"], 3, "be pleased with ~「〜に満足している」。", 2, "jan"),

    # 12. 形容詞＋前置詞② (at / to / for) (4)
    ("熟語・その他", "In.885 類題1", "My little brother is really good (　　) drawing animals.", ["at", "for", "in", "with"], 0, "be good at ~「〜が得意である」。", 1, "nov"),
    ("熟語・その他", "In.885 類題2", "Regular exercise is good (　　) both your body and mind.", ["at", "for", "of", "to"], 1, "be good for ~「〜にとって良い（健康など）」。", 1, "nov"),
    ("熟語・その他", "In.885 類題3", "The new museum is similar (　　) the one in Bilbao.", ["at", "for", "to", "with"], 2, "be similar to ~「〜に似ている」。", 1, "nov"),
    ("熟語・その他", "In.885 類題4", "Who is responsible (　　) organizing the festival?", ["at", "for", "of", "to"], 1, "be responsible for ~「〜に責任がある」。", 2, "jan"),

    # 13. 前置詞句① (in / on / at) (4)
    ("熟語・その他", "In.980 類題1", "Sorry, I dropped your mug (　　) accident.", ["at", "by", "in", "on"], 1, "by accident「偶然に／うっかり」。", 1, "nov"),
    ("熟語・その他", "In.980 類題2", "I’m sure he didn’t break the rule (　　) purpose.", ["at", "by", "in", "on"], 3, "on purpose「わざと／故意に」。", 1, "nov"),
    ("熟語・その他", "In.980 類題3", "Please stay calm (　　) least until help arrives.", ["at", "by", "in", "on"], 0, "at least「少なくとも」。", 1, "nov"),
    ("熟語・その他", "In.980 類題4", "Everything will work out well (　　) the end.", ["at", "by", "in", "on"], 2, "in the end「結局／ついには」。", 1, "nov"),

    # 14. 前置詞句② (out of / in / for) (4)
    ("熟語・その他", "In.985 類題1", "The elevator on the first floor is out of (　　).", ["danger", "order", "place", "time"], 1, "2023年11月問3型：out of order「故障して」。", 1, "nov"),
    ("熟語・その他", "In.985 類題2", "The patient is finally out of (　　) now.", ["danger", "order", "sight", "touch"], 0, "out of danger「危険を脱して」。", 2, "jan"),
    ("熟語・その他", "In.985 類題3", "In (　　), we need to practice listening every day.", ["common", "general", "short", "time"], 2, "in short「要するに／手短に言えば」。", 2, "jan"),
    ("熟語・その他", "In.985 類題4", "She speaks English fluently, (　　) example, at work.", ["at", "by", "for", "in"], 2, "for example「たとえば」。", 1, "nov"),

    # 15. hold / hand / pass 句動詞 (4)
    ("熟語・その他", "In.965 類題1", "Please hold (　　) a minute while I check the schedule.", ["at", "on", "out", "up"], 1, "hold on「（電話や場で）ちょっと待つ」。", 1, "nov"),
    ("熟語・その他", "In.965 類題2", "Don’t forget to hand (　　) your homework by Friday.", ["down", "in", "off", "over"], 1, "hand in ~「〜を提出する」。", 1, "nov"),
    ("熟語・その他", "In.965 類題3", "The teacher handed (　　) the test papers to the class.", ["away", "in", "out", "up"], 2, "hand out ~「〜を配布する」。", 2, "jan"),
    ("熟語・その他", "In.965 類題4", "The old story has been passed (　　) for generations.", ["down", "in", "off", "out"], 0, "pass down ~「（後世に）伝え継ぐ」。", 3, "adv"),
]

assert len(BATCH_9_TWINS) == 60, f"Expected 60, got {len(BATCH_9_TWINS)}"
