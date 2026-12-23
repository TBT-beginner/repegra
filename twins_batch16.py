# -*- coding: utf-8 -*-
"""Batch 16: 15 core grammar & exam-prep items x 4 distinct questions = 60 Qs.
Brings Insight Twins to 960 total Qs (240 core items x 4 twins)!"""

BATCH_16_TWINS = [
    # 1. 受動態（前置詞・完了・未来） (4)
    ("受動態", "In.046 類題1", "The final winner will be (　　) tomorrow afternoon.", ["announce", "announced", "announcing", "to announce"], 1, "未来の受動態 will be announced。", 1, "nov"),
    ("受動態", "In.046 類題2", "The window looks like it was (　　) from the outside.", ["break", "breaking", "broken", "broke"], 2, "過去の受動態 was broken。", 1, "nov"),
    ("受動態", "In.046 類題3", "He is well known (　　) a talented young pianist.", ["as", "by", "for", "to"], 0, "資格・肩書き「〜として知られている」＝be known as。", 2, "jan"),
    ("受動態", "In.046 類題4", "My bike has been (　　) outside the station.", ["steal", "stealing", "stole", "stolen"], 3, "現在完了の受動態 has been stolen。", 2, "jan"),

    # 2. 不定詞・動名詞（頻度高チェック） (4)
    ("動名詞", "In.154 類題1", "He denied (　　) any money from the desk.", ["take", "taken", "taking", "to take"], 2, "deny は動名詞のみ目的語にとる。", 2, "jan"),
    ("不定詞", "In.154 類題2", "She managed (　　) the project ahead of schedule.", ["finish", "finishing", "to finish", "finished"], 2, "2020年1月C1型：manage to V「なんとか〜する」。", 2, "jan"),
    ("動名詞", "In.154 類題3", "I’m considering (　　) to a different club next term.", ["change", "changed", "changing", "to change"], 2, "consider は動名詞のみ目的語にとる。", 2, "jan"),
    ("不定詞", "In.154 類題4", "He pretended (　　) asleep when his mom came in.", ["be", "being", "to be", "been"], 2, "pretend to V「〜するふりをする」。", 2, "jan"),

    # 3. 動詞＋人＋モノ / 動詞＋モノ＋前置詞＋人 (4)
    ("動詞の語法", "In.478 類題1", "Can you lend this book (　　) your sister?", ["at", "for", "of", "to"], 3, "give/lend/send/show 型は前置詞 to。", 1, "nov"),
    ("動詞の語法", "In.478 類題2", "My dad cooked a special curry (　　) us last night.", ["at", "for", "of", "to"], 1, "make/buy/cook/find 型は前置詞 for。", 1, "nov"),
    ("動詞の語法", "In.478 類題3", "May I ask a favor (　　) you?", ["at", "for", "of", "to"], 2, "ask A of B（〜をBにお願いする）は前置詞 of。", 2, "jan"),
    ("動詞の語法", "In.478 類題4", "He bought a nice scarf (　　) his mother’s birthday.", ["at", "for", "of", "to"], 1, "buy A for B（〜のために買う）。", 1, "nov"),

    # 4. 関係代名詞（制限 vs 非制限） (4)
    ("関係詞", "In.212 類題1", "I have an uncle (　　) works as a firefighter in Osaka.", ["what", "which", "who", "whom"], 2, "人＋主格の関係代名詞 who。", 1, "nov"),
    ("関係詞", "In.212 類題2", "I visited my uncle, (　　) lives near Lake Biwa.", ["that", "what", "which", "who"], 3, "カンマあり＋人 → , who（that 不可）。", 2, "jan"),
    ("関係詞", "In.212 類題3", "He failed the driving test, (　　) surprised all of us.", ["that", "what", "which", "who"], 2, "前の文全体を受ける , which。", 2, "jan"),
    ("関係詞", "In.212 類題4", "The bag (　　) I bought yesterday was on sale.", ["that", "what", "where", "who"], 0, "モノ＋目的格の関係代名詞 that / which。", 1, "nov"),

    # 5. 分詞構文（完了・受動・否定） (4)
    ("分詞・分詞構文", "In.187 類題1", "(　　) not heard from him, we started to worry.", ["Have", "Having", "Being", "To have"], 1, "完了分詞構文：Having not heard（または Not having heard）。", 3, "adv"),
    ("分詞・分詞構文", "In.187 類題2", "(　　) from a distance, the mountain looks like a triangle.", ["See", "Seeing", "Seen", "To see"], 2, "山は「見られる」側 → Seen。", 2, "jan"),
    ("分詞・分詞構文", "In.187 類題3", "(　　) knowing the way, he asked a police officer.", ["No", "Not", "Never to", "Don’t"], 1, "否定の分詞構文は直前に Not。", 2, "jan"),
    ("分詞・分詞構文", "In.187 類題4", "The bus arrived late, (　　) us miss the start of the show.", ["make", "made", "making", "to make"], 2, "結果の分詞構文「その結果〜させた」→ making。", 3, "adv"),

    # 6. 接続詞（時・理由・譲歩・条件） (4)
    ("接続詞", "In.245 類題1", "I’ll wait here (　　) you finish your phone call.", ["by", "during", "until", "while"], 2, "継続「〜するまでずっと」＋節 → until。", 1, "nov"),
    ("接続詞", "In.245 類題2", "(　　) she was nervous, she gave a fantastic speech.", ["Because", "Despite", "Though", "Unless"], 2, "譲歩の接続詞 Though（後ろが S+V）。", 1, "nov"),
    ("接続詞", "In.245 類題3", "We stayed home (　　) it was pouring outside.", ["although", "because", "despite", "unless"], 1, "理由の接続詞 because。", 1, "nov"),
    ("接続詞", "In.245 類題4", "(　　) you need any help, just press the green button.", ["Despite", "If", "Unless", "Until"], 1, "条件の接続詞 If。", 1, "nov"),

    # 7. 仮定法（基本〜応用） (4)
    ("仮定法", "In.082 類題1", "If I knew the answer, I (　　) tell you right away.", ["can", "will", "would", "would have"], 2, "仮定法過去の帰結節：would + 原形。", 1, "nov"),
    ("仮定法", "In.082 類題2", "If we had left earlier, we (　　) seen the opening act.", ["had", "will have", "would", "would have"], 3, "仮定法過去完了の帰結節：would have + p.p.。", 2, "adv"),
    ("仮定法", "In.082 類題3", "He acts as if he (　　) the owner of this café.", ["is", "was been", "were", "will be"], 2, "as if + 仮定法過去 were。", 2, "jan"),
    ("仮定法", "In.082 類題4", "I wish I (　　) more photographs during my trip.", ["take", "took", "had taken", "have taken"], 2, "過去の反事実願望：I wish S + had + p.p.。", 2, "adv"),

    # 8. 比較（倍数・最上級・原級） (4)
    ("比較", "In.280 類題1", "This river is twice as (　　) as the one in my hometown.", ["long", "longer", "longest", "more long"], 0, "倍数詞＋as＋原級＋as。", 1, "nov"),
    ("比較", "In.280 類題2", "She is the (　　) runner in our entire school.", ["fast", "faster", "fastest", "most fast"], 2, "最上級 the fastest。", 1, "nov"),
    ("比較", "In.280 類題3", "Your essay is (　　) better than the first draft.", ["many", "more", "much", "very"], 2, "比較級の強調＝much。", 1, "nov"),
    ("比較", "In.280 類題4", "The earlier you go to bed, the (　　) you wake up.", ["easily", "more easily", "most easily", "easy"], 1, "the + 比較級, the + 比較級（副詞比較級 more easily）。", 2, "jan"),

    # 9. 代名詞（all / both / each / every / neither） (4)
    ("代名詞", "In.358 類題1", "(　　) of the two trains goes to Osaka Station.", ["All", "Both", "Every", "Neither"], 3, "単数動詞 goes と呼応する2者の否定＝Neither。", 2, "jan"),
    ("代名詞", "In.358 類題2", "(　　) of my parents likes spicy food.", ["All", "Both", "Each", "Every"], 2, "単数動詞 likes＋of の後ろを取れる＝Each。", 2, "jan"),
    ("代名詞", "In.358 類題3", "(　　) students must bring their own water bottles.", ["All", "Each", "Every", "Neither"], 0, "複数名詞 students の前 → All。", 1, "nov"),
    ("代名詞", "In.358 類題4", "(　　) student received a copy of the handout.", ["All", "Both", "Every", "Most"], 2, "単数名詞 student の前 → Every。", 1, "nov"),

    # 10. 助動詞（should / must / can / might） (4)
    ("助動詞", "In.055 類題1", "I lost my key; I (　　) have dropped it at the park.", ["can", "might", "mustn’t", "needn’t"], 1, "「落としたかもしれない」過去の弱い推量 might have p.p.。", 2, "jan"),
    ("助動詞", "In.055 類題2", "You (　　) apologize when you step on someone’s foot.", ["can’t", "needn’t", "should", "wouldn’t"], 2, "義務・助言「〜すべき」＝should。", 1, "nov"),
    ("助動詞", "In.055 類題3", "It’s a free event, so you (　　) pay anything.", ["can’t", "don’t have to", "mustn’t", "shouldn’t"], 1, "不必要「払う必要はない」＝don’t have to。", 1, "nov"),
    ("助動詞", "In.055 類題4", "(　　) you mind turning off the fan?", ["Can", "Must", "Should", "Would"], 3, "丁寧な依頼表現 Would you mind -ing?。", 1, "nov"),

    # 11. 強調・倒置（確認） (4)
    ("省略・倒置・強調", "In.439 類題1", "It was last Sunday (　　) we visited the new aquarium.", ["that", "what", "when", "where"], 0, "強調構文 It was ~ that ...。", 1, "nov"),
    ("省略・倒置・強調", "In.439 類題2", "Never (　　) heard such a strange rumor.", ["I have", "have I", "I did", "did I"], 1, "否定語文頭倒置：Never have I heard。", 3, "adv"),
    ("省略・倒置・強調", "In.439 類題3", "“I didn’t finish the book.” “(　　) did I.”", ["Either", "Neither", "So", "Too"], 1, "否定文への同意倒置：Neither did I。", 1, "nov"),
    ("省略・倒置・強調", "In.439 類題4", "Only then (　　) realize how tired she was.", ["she did", "did she", "she does", "does she"], 1, "Only then 文頭 → 倒置 did she。", 3, "adv"),

    # 12. 疑問文（間接疑問・付加疑問） (4)
    ("疑問文", "In.465 類題1", "Do you know where (　　)?", ["does the bus stop", "is the bus stop", "the bus stops", "stops the bus"], 2, "間接疑問文：疑問詞＋S＋V。", 1, "nov"),
    ("疑問文", "In.465 類題2", "It’s a lovely morning, (　　)?", ["is it", "isn’t it", "does it", "doesn’t it"], 1, "be動詞肯定文の付加疑問 → isn’t it?。", 1, "nov"),
    ("疑問文", "In.465 類題3", "She can speak Chinese, (　　)?", ["can she", "can’t she", "does she", "doesn’t she"], 1, "助動詞 can 肯定文の付加疑問 → can’t she?。", 1, "nov"),
    ("疑問文", "In.465 類題4", "I wonder what (　　) for lunch today.", ["is there", "there is", "are there", "there are"], 1, "間接疑問の語順：what there is。", 2, "jan"),

    # 13. 形容詞・副詞（enough / too / quite / rather） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.855 類題1", "She is tall (　　) to reach the top shelf.", ["enough", "so", "too", "very"], 0, "形容詞＋enough＋to V。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.855 類題2", "We have (　　) chairs for everyone in the room.", ["enough", "much", "too", "very"], 0, "名詞の前にも置ける enough chairs。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.855 類題3", "This bag is (　　) expensive for a student to buy.", ["enough", "so", "too", "very"], 2, "too + 形容詞 + for 人 + to V。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.855 類題4", "It was (　　) a surprise to see him there.", ["enough", "much", "quite", "very"], 2, "quite a + 名詞「なかなかの〜」（very a は不可）。", 3, "adv"),

    # 14. 前置詞（for / since / during / in / by / until） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.738 類題1", "I haven’t eaten anything (　　) breakfast.", ["by", "during", "for", "since"], 3, "過去の起点「朝食以来」＝since。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.738 類題2", "Please wait here (　　) the rain stops.", ["by", "during", "for", "until"], 3, "継続＋節「やむまでずっと」＝until。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.738 類題3", "The movie will begin (　　) ten minutes.", ["by", "during", "in", "until"], 2, "今から〜後（経過後）＝in ten minutes。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.738 類題4", "Return the library books (　　) Thursday.", ["by", "during", "for", "in"], 0, "期限「木曜日までに」＝by Thursday。", 1, "nov"),

    # 15. 熟語（come / go / get / make 定番） (4)
    ("熟語・その他", "In.998 類題1", "His dream of becoming a chef finally came (　　).", ["out", "real", "true", "up"], 2, "come true「（夢・願いが）実現する」。", 1, "nov"),
    ("熟語・その他", "In.998 類題2", "Please make (　　) you lock the back door.", ["care", "clear", "sure", "true"], 2, "make sure (that) ~「確実に〜する／確かめる」。", 1, "nov"),
    ("熟語・その他", "In.998 類題3", "We need to get (　　) for the school trip tomorrow.", ["done", "ready", "sure", "used"], 1, "get ready for ~「〜の準備をする」。", 1, "nov"),
    ("熟語・その他", "In.998 類題4", "Everything will go (　　) if we work together.", ["smoothly", "smooth", "well to", "good to"], 0, "go smoothly「順調に進む」（副詞 smoothly）。", 2, "jan"),
]

assert len(BATCH_16_TWINS) == 60, f"Expected 60, got {len(BATCH_16_TWINS)}"
