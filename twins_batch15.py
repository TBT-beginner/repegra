# -*- coding: utf-8 -*-
"""Batch 15: 15 core grammar/idiom/exam-trap items x 4 distinct questions = 60 Qs."""

BATCH_15_TWINS = [
    # 1. 条件・仮定の接続詞（unless / in case / as long as / provided） (4)
    ("接続詞", "In.261 類題1", "You can’t enter the club (　　) you have a membership card.", ["as long as", "if", "unless", "when"], 2, "unless「〜しない限り」（＝if you don’t）。", 1, "nov"),
    ("接続詞", "In.261 類題2", "Take some extra cash in (　　) the store doesn’t accept cards.", ["case", "order", "spite", "way"], 0, "in case S+V「〜するといけないので」。", 2, "jan"),
    ("接続詞", "In.261 類題3", "I’ll lend you my notes as (　　) as you return them tomorrow.", ["far", "long", "much", "soon"], 1, "as long as「〜しさえすれば（条件）」。", 2, "jan"),
    ("接続詞", "In.261 類題4", "They will cancel the flight (　　) the storm doesn’t pass.", ["as if", "if", "even though", "unless"], 1, "事実・条件の if 節（現在形）。", 1, "nov"),

    # 2. 不定詞の意味上の変化（be to V 構文） (4)
    ("不定詞", "In.110 類題1", "All passengers are (　　) wear seatbelts during takeoff.", ["to", "for", "of", "by"], 0, "be to V（義務・規則）「〜しなければならない」。", 3, "adv"),
    ("不定詞", "In.110 類題2", "If you are (　　) succeed, you must practice consistently.", ["be", "to", "for", "in"], 1, "be to V（意図・目的）「〜するつもりなら」。", 3, "adv"),
    ("不定詞", "In.110 類題3", "The new museum is (　　) open next April.", ["be", "to", "for", "with"], 1, "be to V（予定）「〜する予定である」。", 2, "jan"),
    ("不定詞", "In.110 類題4", "Not a single cloud was (　　) be seen in the blue sky.", ["for", "in", "of", "to"], 3, "否定＋be to be seen（可能）「見ることができなかった」。", 3, "adv"),

    # 3. 動名詞 vs 名詞（-ing と派生名詞） (4)
    ("動名詞", "In.159 類題1", "His (　　) late to class annoyed the teacher.", ["be", "being", "is", "to be"], 1, "所有格＋動名詞：His being late「彼が遅刻したこと」。", 2, "jan"),
    ("動名詞", "In.159 類題2", "Thank you for your (　　) to help us move.", ["offer", "offered", "offering", "to offer"], 0, "your の後ろで自然なのは名詞 offer。", 2, "jan"),
    ("動名詞", "In.159 類題3", "Do you mind (　　) using your laptop for a minute?", ["I", "me", "mine", "my"], 3, "動名詞の意味上の主語は所有格 my（または目的格 me）。", 2, "jan"),
    ("動名詞", "In.159 類題4", "She insisted on (　　) coming to the airport with me.", ["he", "him", "his", "himself"], 2, "前置詞＋所有格＋動名詞：on his coming。", 3, "adv"),

    # 4. 分詞（前置修飾と感情・状態の識別） (4)
    ("分詞・分詞構文", "In.168 類題1", "He tried to calm the (　　) child.", ["cry", "cried", "crying", "to cry"], 2, "泣いている子ども（能動・進行）＝crying child。", 1, "nov"),
    ("分詞・分詞構文", "In.168 類題2", "We cleaned up the (　　) glass on the kitchen floor.", ["break", "breaking", "broken", "to break"], 2, "割れてしまったガラス（完了・受動）＝broken glass。", 1, "nov"),
    ("分詞・分詞構文", "In.168 類題3", "They used (　　) water to make the pasta.", ["boil", "boiled", "boiling", "to boil"], 2, "沸騰しているお湯＝boiling water（boiled は一度沸かして冷ました湯）。", 2, "jan"),
    ("分詞・分詞構文", "In.168 類題4", "The (　　) workers demanded safer conditions.", ["satisfy", "dissatisfied", "dissatisfying", "satisfaction"], 1, "不満を抱かされた労働者＝dissatisfied workers。", 3, "adv"),

    # 5. 関係代名詞 what / whatever / which (4)
    ("関係詞", "In.215 類題1", "You can order (　　) you want from this menu.", ["however", "whatever", "whichever", "whenever"], 1, "何でも〜するもの＝whatever。", 2, "jan"),
    ("関係詞", "In.215 類題2", "I’ll buy (　　) of the two jackets is cheaper.", ["however", "whatever", "whichever", "whoever"], 2, "2つのうちどちらでも＝whichever。", 2, "jan"),
    ("関係詞", "In.215 類題3", "She gave me (　　) she had in her pocket.", ["that", "what", "which", "who"], 1, "先行詞なし＋had の目的語なし → what。", 2, "jan"),
    ("関係詞", "In.215 類題4", "He lost his keys, (　　) delayed our departure by an hour.", ["that", "what", "which", "who"], 2, "前の文全体を受ける , which。", 2, "jan"),

    # 6. 動詞＋副詞（目的語の位置） (4)
    ("熟語・その他", "In.948 類題1", "Please pick (　　) from the airport at 5 p.m.", ["up me", "me up", "up to me", "for me up"], 1, "他動詞＋副詞の代名詞目的語は必ず間に入れる：pick me up。", 2, "jan"),
    ("熟語・その他", "In.948 類題2", "It’s too dark in here. Could you turn (　　)?", ["on it", "it on", "on at it", "it at on"], 1, "代名詞 it は turn と on の間：turn it on。", 2, "jan"),
    ("熟語・その他", "In.948 類題3", "I forgot to put (　　) before I went outside.", ["on them", "them on", "them up", "off them"], 1, "put + 代名詞 + on（身につける）。", 2, "jan"),
    ("熟語・その他", "In.948 類題4", "Why didn’t you write (　　) when he told you?", ["down it", "it down", "down at it", "at it down"], 1, "write it down（書き留める）。", 2, "jan"),

    # 7. 数量表現の微妙な違い (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.705 類題1", "There are (　　) apples left in the basket, enough for a pie.", ["a few", "a little", "few", "little"], 0, "可算名詞 apples＋肯定「少しある」→ a few。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.705 類題2", "Unfortunately, we have (　　) money left for souvenirs.", ["a few", "a little", "few", "little"], 3, "不可算名詞 money＋否定「ほとんどない」→ little。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.705 類題3", "(　　) of time was spent discussing the minor issue.", ["A large number", "Many", "A great deal", "Several"], 2, "不可算名詞 time を修飾＝a great deal of。", 3, "adv"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.705 類題4", "There are (　　) of reasons to learn a second language.", ["a great deal", "much", "plenty", "little"], 2, "plenty of ~（可算・不可算どちらもOK）「たくさんの」。", 2, "jan"),

    # 8. 助動詞の慣用②（had better / would rather / used to） (4)
    ("助動詞", "In.072 類題1", "You had better not (　　) that email without checking it first.", ["send", "sending", "sent", "to send"], 0, "had better not + 動詞の原形。", 1, "nov"),
    ("助動詞", "In.072 類題2", "She would rather read quietly (　　) attend a loud party.", ["as", "from", "than", "to"], 2, "would rather A than B。", 2, "jan"),
    ("助動詞", "In.072 類題3", "I used (　　) play tennis every weekend in junior high.", ["to", "for", "of", "with"], 0, "used to + 原形（以前の習慣）。", 1, "nov"),
    ("助動詞", "In.072 類題4", "He (　　) have forgotten; he’s usually so punctual.", ["must", "needn’t", "shouldn’t", "used to"], 0, "過去の強い推量 must have forgotten。", 2, "jan"),

    # 9. 受動態の慣用（by以外）② (4)
    ("受動態", "In.040 類題1", "The children were very excited (　　) the upcoming field trip.", ["about", "by", "from", "of"], 0, "be excited about ~「〜にワクワクしている」。", 1, "nov"),
    ("受動態", "In.040 類題2", "I was surprised (　　) the news of his retirement.", ["at", "for", "of", "on"], 0, "be surprised at ~「〜に驚く」。", 1, "nov"),
    ("受動態", "In.040 類題3", "She is married (　　) a software engineer.", ["at", "by", "to", "with"], 2, "be married to ~「〜と結婚している」。", 2, "jan"),
    ("受動態", "In.040 類題4", "We were disappointed (　　) the ending of the drama.", ["at", "for", "of", "with"], 3, "be disappointed with / in / at ~（物事・結果）。", 2, "jan"),

    # 10. 仮定法（If it were not for / Had it not been for） (4)
    ("仮定法", "In.088 類題1", "If it (　　) not for your help, I couldn’t run this shop.", ["is", "was", "were", "will be"], 2, "If it were not for ~「もし今〜がなければ」。", 3, "adv"),
    ("仮定法", "In.088 類題2", "If it (　　) not been for the map, we would have gotten lost.", ["has", "had", "have", "were"], 1, "If it had not been for ~「もしあの時〜がなかったら」。", 3, "adv"),
    ("仮定法", "In.088 類題3", "(　　) it not been for his mistake, we would have won.", ["Had", "Has", "If", "Were"], 0, "倒置：Had it not been for ~。", 3, "adv"),
    ("仮定法", "In.088 類題4", "It’s high time we (　　) packing for the trip.", ["start", "started", "will start", "would start"], 1, "It’s high time S + 過去形。", 3, "adv"),

    # 11. 比較（no more ~ than / ラテン比較） (4)
    ("比較", "In.315 類題1", "This laptop is slightly superior (　　) the older version.", ["as", "for", "than", "to"], 3, "superior to ~（than 不可）。", 2, "jan"),
    ("比較", "In.315 類題2", "He is three years junior (　　) my older sister.", ["as", "from", "than", "to"], 3, "junior to ~（〜より年下）。", 2, "jan"),
    ("比較", "In.315 類題3", "I’m (　　) interested in history than in geography.", ["much", "more", "most", "very"], 1, "more A than B（BよりAの方により〜）。", 1, "nov"),
    ("比較", "In.315 類題4", "That was (　　) the best meal I have ever had.", ["by far", "far very", "more", "very"], 0, "最上級を強調する表現＝by far（または much）。", 3, "adv"),

    # 12. 否定の慣用（can't help / cannot but / never fail to） (4)
    ("否定", "In.418 類題1", "She never fails (　　) her grandmother on Sundays.", ["visit", "visiting", "to visit", "visited"], 2, "never fail to V「必ず〜する」（二重否定）。", 3, "adv"),
    ("否定", "In.418 類題2", "He cannot (　　) feel nervous before the big speech.", ["but", "help", "just", "only"], 0, "cannot but + 動詞の原形「〜せざるを得ない」。", 3, "adv"),
    ("否定", "In.418 類題3", "We could hardly (　　) the stage from the back row.", ["see", "seeing", "saw", "to see"], 0, "助動詞 could の後ろは原形 see。", 1, "nov"),
    ("否定", "In.418 類題4", "Nothing is (　　) impossible if you keep trying.", ["ever", "never", "hardly", "no"], 0, "否定語 Nothing の後ろは肯定の副詞 ever。", 2, "jan"),

    # 13. 時制（未来完了・過去進行形） (4)
    ("時制・完了形", "In.022 類題1", "By the time you wake up, I will (　　) for the airport.", ["leave", "left", "have left", "be left"], 2, "未来のある時点までに完了 → 未来完了 will have left。", 3, "adv"),
    ("時制・完了形", "In.022 類題2", "I (　　) dinner when the phone suddenly rang.", ["cook", "cooked", "was cooking", "have cooked"], 2, "過去の一時点に進行中だった動作 → 過去進行形。", 1, "nov"),
    ("時制・完了形", "In.022 類題3", "This time tomorrow, we will be (　　) over the Pacific Ocean.", ["fly", "flying", "flew", "flown"], 1, "未来のある時点に進行中 → 未来進行形 will be -ing。", 2, "jan"),
    ("時制・完了形", "In.022 類題4", "He (　　) already finished lunch when I called him.", ["has", "had", "is", "was"], 1, "called（過去）より前に完了 → 過去完了 had already finished。", 2, "jan"),

    # 14. 動詞の語法（make / keep / find + O + C） (4)
    ("動詞の語法", "In.498 類題1", "Please keep the hallway (　　) at all times.", ["clear", "clearly", "cleared to", "to clear"], 0, "keep + O + 形容詞 C（clear）。", 2, "jan"),
    ("動詞の語法", "In.498 類題2", "I found the instructions very (　　).", ["confuse", "confused", "confusing", "confusion"], 2, "説明書は人を「混乱させる」側 → confusing。", 2, "jan"),
    ("動詞の語法", "In.498 類題3", "The warm welcome made us (　　) right at home.", ["feel", "feeling", "felt", "to feel"], 0, "make + O + 原形不定詞 feel。", 1, "nov"),
    ("動詞の語法", "In.498 類題4", "She left her window (　　) by mistake.", ["open", "opened to", "opening to", "to open"], 0, "leave + O + 形容詞 open。", 2, "jan"),

    # 15. 熟語（on / in / out of 定番） (4)
    ("熟語・その他", "In.992 類題1", "The tickets are now (　　) sale online.", ["at", "in", "on", "with"], 2, "on sale「発売中で／特売で」。", 1, "nov"),
    ("熟語・その他", "In.992 類題2", "Please speak (　　) general terms when explaining to beginners.", ["at", "by", "in", "on"], 2, "in general terms「一般的に言って」。", 2, "jan"),
    ("熟語・その他", "In.992 類題3", "The book I wanted was out of (　　) at the store.", ["order", "print", "sight", "touch"], 1, "out of print「絶版になって」。", 3, "adv"),
    ("熟語・その他", "In.992 類題4", "We ran into each other (　　) chance at the station.", ["at", "by", "in", "on"], 1, "by chance「偶然に」（＝by accident）。", 1, "nov"),
]

assert len(BATCH_15_TWINS) == 60, f"Expected 60, got {len(BATCH_15_TWINS)}"
