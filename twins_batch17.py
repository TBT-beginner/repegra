# -*- coding: utf-8 -*-
"""Batch 17: 15 distinct core patterns x 4 fresh twin questions = 60 Qs."""

BATCH_17_TWINS = [
    # 1. 現在完了進行形 vs 単純過去（文脈識別） (4)
    ("時制・完了形", "In.019 類題1", "Sorry my hands are dirty; I (　　) the bike in the garage.", ["fixed", "have been fixing", "fix", "will fix"], 1, "直前まで続いていて現在に影響がある動作 → 現在完了進行形。", 2, "jan"),
    ("時制・完了形", "In.019 類題2", "Alexander Fleming (　　) penicillin in 1928.", ["discovers", "discovered", "has discovered", "had discovered"], 1, "明確な過去の年（in 1928）→ 単純過去形。", 1, "nov"),
    ("時制・完了形", "In.019 類題3", "I (　　) that novel three times, and I still love it.", ["read", "am reading", "have read", "had read"], 2, "現在までの経験回数（three times）→ 現在完了 have read。", 1, "nov"),
    ("時制・完了形", "In.019 類題4", "Before I moved to Nara, I (　　) never seen a wild deer.", ["have", "had", "was", "did"], 1, "過去の時点（moved）より前の経験 → 過去完了 had never seen。", 2, "jan"),

    # 2. 進行形と状態・感情動詞の注意 (4)
    ("時制・完了形", "In.004 類題1", "Look! That little boy (　　) to climb the tall tree.", ["tries", "is trying", "has tried", "tried"], 1, "Look! の合図＝今目の前で進行中 → is trying。", 1, "nov"),
    ("時制・完了形", "In.004 類題2", "I (　　) what you mean, even though I don’t fully agree.", ["am understanding", "understand", "understood to", "was understanding"], 1, "understand は状態動詞なので通常進行形にしない。", 1, "nov"),
    ("時制・完了形", "In.004 類題3", "She is always (　　) her keys at home!", ["lose", "lost", "losing", "to lose"], 2, "always + 進行形「いつも〜してばかりいる（非難・呆れ）」。", 3, "adv"),
    ("時制・完了形", "In.004 類題4", "My flight (　　) tomorrow evening from Haneda.", ["is leaving", "left", "has left", "leaves to"], 0, "近い未来の確定した個人予定 → 現在進行形 is leaving。", 2, "jan"),

    # 3. 受動態（動作受動 vs 状態受動 / 不可算） (4)
    ("受動態", "In.044 類題1", "The museum doors are (　　) at 5 p.m. sharp every day.", ["close", "closing", "closed", "to close"], 2, "毎日の規則的受動態 are closed。", 1, "nov"),
    ("受動態", "In.044 類題2", "This delicate vase must be (　　) with great care.", ["handle", "handled", "handling", "to handle"], 1, "助動詞＋受動態 must be handled。", 2, "jan"),
    ("受動態", "In.044 類題3", "A new subway line is (　　) constructed in the western part of the city.", ["be", "been", "being", "to be"], 2, "進行形の受動態 is being constructed。", 2, "jan"),
    ("受動態", "In.044 類題4", "He was (　　) president of the student council last week.", ["elect", "elected", "electing", "to elect"], 1, "第5文型 elect O C の受動態：was elected president（無冠詞）。", 3, "adv"),

    # 4. 助動詞（dare / need / ought not to / had better） (4)
    ("助動詞", "In.062 類題1", "You (　　) not worry about the exam results; you did great.", ["are", "do", "have", "need"], 3, "助動詞の need not + 原形「〜する必要はない」。", 2, "jan"),
    ("助動詞", "In.062 類題2", "Nobody (　　) to question the coach’s decision.", ["dared", "may", "must", "should"], 0, "動詞の dare to V「あえて〜する」。", 3, "adv"),
    ("助動詞", "In.062 類題3", "We ought (　　) to waste so much electricity.", ["no", "not", "don’t", "never to"], 1, "ought not to + 原形「〜すべきでない」。", 2, "jan"),
    ("助動詞", "In.062 類題4", "Shall we (　　) for a coffee after the lecture?", ["go", "going", "to go", "went"], 0, "Shall we + 動詞の原形「〜しませんか？」。", 1, "nov"),

    # 5. 不定詞の形容詞的用法（前置詞落ち防止特訓） (4)
    ("不定詞", "In.104 類題1", "Do you have a small box to keep these coins (　　)?", ["at", "in", "on", "with"], 1, "keep coins in a box → in を残す。", 2, "jan"),
    ("不定詞", "In.104 類題2", "I need a reliable partner to work (　　).", ["at", "by", "on", "with"], 3, "work with a partner → with を残す。", 2, "jan"),
    ("不定詞", "In.104 類題3", "We are looking for a nice place to stay (　　) during the festival.", ["at", "for", "of", "to"], 0, "stay at a place → at を残す。", 2, "jan"),
    ("不定詞", "In.104 類題4", "She bought a thick notebook to write her diary (　　).", ["at", "by", "in", "with"], 2, "write in a notebook → in を残す。", 2, "jan"),

    # 6. 動名詞の慣用③（feel like / look forward to / can't stand / get used to） (4)
    ("動名詞", "In.157 類題1", "I can’t stand (　　) in such long lines every morning.", ["wait", "waited", "waiting", "to wait"], 2, "can’t stand -ing「〜するのに我慢できない」。", 2, "jan"),
    ("動名詞", "In.157 類題2", "He is eager to get used to (　　) English every day.", ["speak", "speaking", "spoke", "to speak"], 1, "get used to -ing。", 2, "jan"),
    ("動名詞", "In.157 類題3", "She doesn’t feel like (　　) anywhere this weekend.", ["go", "going", "to go", "went"], 1, "feel like -ing「〜したい気がする」。", 1, "nov"),
    ("動名詞", "In.157 類題4", "We appreciate your (　　) us finish the setup on time.", ["help", "helped", "helping", "to help"], 2, "appreciate + 所有格 + -ing「〜していただき感謝する」。", 3, "adv"),

    # 7. 分詞構文の慣用・付帯状況② (4)
    ("分詞・分詞構文", "In.184 類題1", "She sat quietly with her arms (　　).", ["cross", "crossed", "crossing", "to cross"], 1, "腕を組んで＝with her arms crossed（受動）。", 2, "jan"),
    ("分詞・分詞構文", "In.184 類題2", "Don’t talk with your mouth (　　).", ["fill", "full", "filled to", "filling"], 1, "付帯状況 with + O + 形容詞：口がいっぱいの状態で。", 2, "jan"),
    ("分詞・分詞構文", "In.184 類題3", "(　　) frankly, I think the first draft was better.", ["Speak", "Speaking", "Spoken", "To speak"], 1, "frankly speaking「率直に言えば」。", 2, "jan"),
    ("分詞・分詞構文", "In.184 類題4", "All things (　　), the event was a huge success.", ["consider", "considered", "considering", "to consider"], 1, "独立分詞構文：All things considered「すべてを考慮すると」。", 3, "adv"),

    # 8. 関係詞の総点検（前置詞位置・カンマ・先行詞） (4)
    ("関係詞", "In.207 類題1", "The chair on (　　) I was sitting suddenly broke.", ["that", "what", "which", "who"], 2, "前置詞 on の直後は which（that 不可）。", 2, "jan"),
    ("関係詞", "In.207 類題2", "He lent me a book, (　　) helped me write the report.", ["that", "what", "which", "who"], 2, "非制限用法の , which。", 2, "jan"),
    ("関係詞", "In.207 類題3", "I’m proud of the team (　　) I belong to.", ["that", "what", "where", "whose"], 0, "to の目的語が欠けている → that / which。", 2, "jan"),
    ("関係詞", "In.207 類題4", "Do you recall the year (　　) we won the regional cup?", ["what", "when", "where", "which"], 1, "時の先行詞 the year＋完全文 → when。", 1, "nov"),

    # 9. 接続詞の対比（whether vs if / that vs what） (4)
    ("接続詞", "In.242 類題1", "(　　) we will win tomorrow depends on our teamwork.", ["If", "That", "Whether", "What"], 2, "文頭の主語節「〜かどうか」は Whether のみ（If 不可！）。", 3, "adv"),
    ("接続詞", "In.242 類題2", "The problem is (　　) we don’t have enough time.", ["if", "that", "what", "which"], 1, "後ろが完全文の名詞節 → 接続詞 that。", 2, "jan"),
    ("接続詞", "In.242 類題3", "The problem is (　　) we should invite to the ceremony.", ["if", "that", "who", "whose"], 2, "invite の目的語（人）が欠けている → who。", 2, "jan"),
    ("接続詞", "In.242 類題4", "It depends on (　　) it rains or not.", ["if", "that", "whether", "what"], 2, "前置詞 on の直後で「〜かどうか」＝whether のみ。", 3, "adv"),

    # 10. 比較（less / fewer / older / elder / farther / further） (4)
    ("比較", "In.290 類題1", "There are (　　) students in this class than last year.", ["fewer", "less", "little", "few"], 0, "可算名詞複数 students の比較級 → fewer。", 2, "jan"),
    ("比較", "In.290 類題2", "If you need (　　) information, please visit our website.", ["farther", "further", "older", "elder"], 1, "程度「さらなる情報」＝further information。", 2, "jan"),
    ("比較", "In.290 類題3", "My (　　) sister lives in Nagoya with her husband.", ["elder", "farther", "further", "less"], 0, "家族の年上（名詞の前のみ）＝elder / older。", 2, "jan"),
    ("比較", "In.290 類題4", "Tokyo is much (　　) from here than Yokohama.", ["farther", "further", "less", "fewer"], 0, "物理的距離「より遠い」＝farther。", 2, "jan"),

    # 11. 代名詞（some / any / none / no） (4)
    ("代名詞", "In.350 類題1", "Would you like (　　) hot tea to warm up?", ["any", "no", "none", "some"], 3, "勧め・依頼の疑問文では some を使う！", 1, "nov"),
    ("代名詞", "In.350 類題2", "If you have (　　) questions, please raise your hand.", ["any", "no", "none", "some"], 0, "条件節 if の中では any「何か質問があれば」。", 1, "nov"),
    ("代名詞", "In.350 類題3", "(　　) of the three keys opened the back door.", ["Neither", "No", "None", "Any"], 2, "3つ以上の全否定「どれも〜ない」＝None of。", 2, "jan"),
    ("代名詞", "In.350 類題4", "We have (　　) choice but to wait for the next train.", ["any", "no", "none", "not"], 1, "have no choice but to V「〜するしかない」。", 2, "jan"),

    # 12. 否定の語法（not ~ yet / no more / hardly ever） (4)
    ("否定", "In.405 類題1", "My brother (　　) ever plays video games on school nights.", ["always", "hardly", "nearly", "usually"], 1, "hardly ever「めったに〜ない」。", 2, "jan"),
    ("否定", "In.405 類題2", "I’m (　　) quite sure whether that date is correct.", ["no", "none", "not", "never"], 2, "not quite「完全には〜ない」（部分否定）。", 2, "jan"),
    ("否定", "In.405 類題3", "He left the office (　　) saying a single word.", ["besides", "despite", "unless", "without"], 3, "without -ing「〜しないで」。", 1, "nov"),
    ("否定", "In.405 類題4", "There is (　　) doubt that practice makes perfect.", ["no", "none", "not", "nothing"], 0, "There is no doubt that ~「〜なのは疑いない」。", 2, "jan"),

    # 13. 形容詞の語法（数量・可能・類似） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.795 類題1", "I’m not (　　) to lift that heavy trunk alone.", ["able", "capable", "possible", "probable"], 0, "主語が人で be able to V（possible は通常 It is possible for 人 to V）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.795 類題2", "It is (　　) that the train will be crowded at 8 a.m.", ["able", "capable", "likely", "possible of"], 2, "It is likely that S+V「〜しそうだ／可能性が高い」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.795 類題3", "This café is very (　　) with local high school students.", ["famous", "known", "popular", "well"], 2, "be popular with ~「〜に人気がある」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.795 類題4", "Smoking is (　　) to your health.", ["harm", "harmed", "harmful", "harming"], 2, "be harmful to ~「〜に有害である」。", 1, "nov"),

    # 14. 前置詞句（in front of / in spite of / by means of / for the sake of） (4)
    ("熟語・その他", "In.994 類題1", "She solved the problem by (　　) of a clever trick.", ["means", "order", "reason", "way"], 0, "by means of ~「〜によって／〜の手段で」。", 3, "adv"),
    ("熟語・その他", "In.994 類題2", "They planted trees for the (　　) of future generations.", ["case", "front", "sake", "spite"], 2, "for the sake of ~「〜のために」。", 3, "adv"),
    ("熟語・その他", "In.994 類題3", "In (　　) of his injury, he finished the marathon.", ["case", "charge", "front", "spite"], 3, "in spite of ~「〜にもかかわらず」。", 2, "jan"),
    ("熟語・その他", "In.994 類題4", "Let’s meet in (　　) of the main ticket gate at noon.", ["case", "front", "place", "spite"], 1, "in front of ~「〜の前で」。", 1, "nov"),

    # 15. 熟語（keep / catch / make / take 定番） (4)
    ("熟語・その他", "In.996 類題1", "I ran fast to catch (　　) with the rest of the group.", ["in", "on", "out", "up"], 3, "catch up with ~「〜に追いつく」。", 1, "nov"),
    ("熟語・その他", "In.996 類題2", "Please keep in (　　) that the deadline is tomorrow.", ["brain", "head", "heart", "mind"], 3, "keep in mind that ~「〜を心に留めておく」。", 2, "jan"),
    ("熟語・その他", "In.996 類題3", "The new rule will take (　　) next Monday.", ["effect", "effort", "part", "turn"], 0, "take effect「（規則・薬が）効力を発する」。", 3, "adv"),
    ("熟語・その他", "In.996 類題4", "You should make the (　　) of your winter vacation.", ["best", "good", "most", "much"], 2, "make the most of ~「〜を最大限に活用する」。", 2, "jan"),
]

assert len(BATCH_17_TWINS) == 60, f"Expected 60, got {len(BATCH_17_TWINS)}"
