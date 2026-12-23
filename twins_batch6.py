# -*- coding: utf-8 -*-
"""Batch 6: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers A of B verbs, O to V verbs, cost/take/spend/pay, gerund-only vs inf-only,
adverb pairs (hard/hardly, late/lately, etc.), predicative adjectives, collective/singular nouns,
articles, prepositions of means/reason/range, special conjunctions, relative 'that' rules,
mandative subjunctive, phrasal verbs II, and inanimate subject causatives."""

BATCH_6_TWINS = [
    # 1. A of B 動詞 (4)
    ("動詞の語法", "In.542 類題1", "The medicine cured my grandfather (　　) his chronic cough.", ["from", "of", "on", "with"], 1, "cure 人 of 病気「人の病気を治す」。", 2, "jan"),
    ("動詞の語法", "In.542 類題2", "The police accused the man (　　) stealing the painting.", ["at", "for", "of", "with"], 2, "accuse 人 of 罪「人を〜の罪で告発・非難する」。", 3, "adv"),
    ("動詞の語法", "In.542 類題3", "I finally convinced my parents (　　) my plan to study abroad.", ["for", "of", "to", "with"], 1, "convince 人 of 事柄「人に〜を確信・納得させる」。", 3, "adv"),
    ("動詞の語法", "In.542 類題4", "The sudden storm deprived the town (　　) electricity.", ["from", "of", "on", "with"], 1, "deprive 人 of モノ「人から〜を奪う」。", 3, "adv"),

    # 2. O to V 動詞 (4)
    ("不定詞", "In.119 類題1", "She persuaded her brother (　　) the volunteer club.", ["join", "joining", "to join", "joined"], 2, "persuade O to V「Oを説得して〜させる」。", 2, "jan"),
    ("不定詞", "In.119 類題2", "Our coach encouraged us (　　) our best until the end.", ["do", "doing", "to do", "done"], 2, "encourage O to V「Oに〜するよう励ます」。", 1, "nov"),
    ("不定詞", "In.119 類題3", "The museum forbids visitors (　　) photos inside the gallery.", ["take", "taking", "to take", "took"], 2, "forbid O to V「Oに〜するのを禁じる」。", 2, "jan"),
    ("不定詞", "In.119 類題4", "The doctor warned him (　　) too much fast food.", ["don’t eat", "not eat", "not to eat", "to not eating"], 2, "warn O not to V「Oに〜しないよう警告する」。", 2, "jan"),

    # 3. cost / take / spend / pay (4)
    ("動詞の語法", "In.108 類題1", "It (　　) me two hours to finish the science report.", ["cost", "paid", "spent", "took"], 3, "It takes 人 時間 to V（時間・労力がかかる）。", 1, "nov"),
    ("動詞の語法", "In.108 類題2", "Repairing the old car (　　) my father 80,000 yen.", ["cost", "paid", "spent", "took"], 0, "モノ・コト cost 人 お金「（人）に〜の費用がかかる」。", 2, "jan"),
    ("動詞の語法", "In.108 類題3", "She (　　) three hours practicing the violin yesterday.", ["cost", "paid", "spent", "took"], 2, "人 spend 時間 -ing「（人）が〜して時間を過ごす」。", 1, "nov"),
    ("動詞の語法", "In.108 類題4", "How much did you (　　) for that new backpack?", ["cost", "pay", "spend", "take"], 1, "人 pay お金 for モノ「モノに対してお金を払う」。", 1, "nov"),

    # 4. 動名詞のみ vs 不定詞のみ目的語 (4)
    ("動名詞", "In.140 類題1", "Would you mind (　　) the window a little bit?", ["close", "closing", "to close", "closed"], 1, "mind は動名詞のみ目的語にとる（mind to V 不可）。", 1, "nov"),
    ("動名詞", "In.140 類題2", "He promised (　　) me back before nine o’clock.", ["call", "calling", "to call", "called"], 2, "promise は不定詞のみ目的語にとる。", 1, "nov"),
    ("動名詞", "In.140 類題3", "I have finally finished (　　) my summer reading book.", ["read", "reading", "to read", "reads"], 1, "finish は動名詞のみ目的語にとる。", 1, "nov"),
    ("動名詞", "In.140 類題4", "She refused (　　) any questions about the secret project.", ["answer", "answering", "to answer", "answered"], 2, "refuse は不定詞のみ目的語にとる。", 2, "jan"),

    # 5. 注意すべき副詞ペア（hard/hardly, late/lately 等） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.832 類題1", "Have you seen any good movies (　　)?", ["late", "lately", "later", "latest"], 1, "lately「最近」（＝recently）。現在完了と相性◎。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.832 類題2", "She studied (　　) enough to pass the difficult exam.", ["hard", "hardly", "harder", "hardest"], 0, "hard「一生懸命に」（hardly は「ほとんど〜ない」）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.832 類題3", "The teacher spoke (　　) of her student’s effort.", ["high", "higher", "highly", "height"], 2, "speak highly of ~「〜を高く評価する・ほめる」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.832 類題4", "The train arrived (　　) because of the heavy snow.", ["late", "lately", "latest", "latter"], 0, "late「遅れて」（副詞・形容詞とも同形）。", 1, "nov"),

    # 6. 叙述用法のみの形容詞 (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.785 類題1", "Luckily, the old dog was still (　　) when they found it.", ["alive", "live", "living", "life"], 0, "be 動詞の後ろ（叙述用法）で「生きている」＝alive。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.785 類題2", "Be quiet! The baby is still (　　).", ["asleep", "sleep", "sleeping to", "slept"], 0, "叙述用法のみで「眠っている」＝asleep（a sleeping baby）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.785 類題3", "Don’t be (　　) of making mistakes when speaking English.", ["afraid", "fear", "fright", "scaring"], 0, "be afraid of -ing「〜するのを恐れる」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.785 類題4", "The two sisters look very (　　) in this photograph.", ["alike", "like", "same", "similarly"], 0, "叙述用法のみで「似ている」＝alike（look alike）。", 2, "jan"),

    # 7. 集合名詞・単数扱いの複数形名詞 (4)
    ("主語と動詞の一致", "In.381 類題1", "The news about the earthquake (　　) very shocking.", ["are", "is", "were", "have been"], 1, "news は -s がついていても不可算・単数扱い → is。", 1, "nov"),
    ("主語と動詞の一致", "In.381 類題2", "The police (　　) investigating the cause of the fire.", ["are", "is", "was", "has been"], 0, "police は常に複数扱い → are。", 2, "jan"),
    ("主語と動詞の一致", "In.381 類題3", "Mathematics (　　) my favorite subject in high school.", ["are", "is", "were", "have"], 1, "学問名（mathematics / physics / economics）は単数扱い。", 2, "jan"),
    ("主語と動詞の一致", "In.381 類題4", "Two hours (　　) too long to wait in the cold.", ["are", "is", "were", "have"], 1, "時間・距離・金額を1つのまとまりで見るときは単数扱い。", 2, "jan"),

    # 8. 冠詞・無冠詞の慣用 (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.690 類題1", "My brother started playing (　　) guitar two years ago.", ["a", "an", "the", "（無冠詞）"], 2, "楽器を演奏する＝play the + 楽器名。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.690 類題2", "Do you usually commute to school by (　　) bus?", ["a", "an", "the", "（無冠詞）"], 3, "交通手段の by + 乗り物 は無冠詞（by bus / by train）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.690 類題3", "He was caught by the police and sent to (　　) prison.", ["a", "an", "the", "（無冠詞）"], 3, "施設本来の目的（服役）を表すときは無冠詞。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.690 類題4", "The sun rises in (　　) east.", ["a", "an", "the", "（無冠詞）"], 2, "方角・唯一物には定冠詞 the をつける。", 1, "nov"),

    # 9. 前置詞（手段・道具・材料） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.750 類題1", "This letter is written (　　) English.", ["by", "for", "in", "with"], 2, "言語・表現の手段を表す前置詞は in（in English）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.750 類題2", "He cut the paper (　　) a pair of scissors.", ["by", "for", "in", "with"], 3, "道具を表す前置詞は with。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.750 類題3", "I’m sorry (　　) keeping you waiting so long.", ["at", "for", "of", "with"], 1, "感情・謝罪の原因・理由＝be sorry for ~。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.750 類題4", "They sent the package (　　) airmail.", ["by", "from", "in", "with"], 0, "通信・輸送手段の by（無冠詞）。", 2, "jan"),

    # 10. 前置詞（範囲・方向・超過） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.758 類題1", "We must finish this survey (　　) two weeks.", ["by", "during", "until", "within"], 3, "「（期間）以内に」＝within。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.758 類題2", "It rained heavily (　　) the entire night.", ["across", "beyond", "throughout", "within"], 2, "「〜の間ずっと（端から端まで）」＝throughout。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.758 類題3", "That question is completely (　　) my understanding.", ["across", "beyond", "through", "within"], 1, "beyond ~「〜の範囲を超えて」。", 3, "adv"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.758 類題4", "The dog ran straight (　　) its owner.", ["beyond", "toward", "within", "during"], 1, "toward ~「〜の方へ（方向）」。", 1, "nov"),

    # 11. 接続詞（once / provided / lest / as if） (4)
    ("接続詞", "In.265 類題1", "(　　) you get used to it, this app is very easy to use.", ["Once", "Unless", "Until", "While"], 0, "Once S+V「いったん〜すると」。", 2, "jan"),
    ("接続詞", "In.265 類題2", "You can go out (　　) that you finish your chores first.", ["although", "provided", "unless", "whereas"], 1, "provided (that) ~「もし〜という条件なら」。", 3, "adv"),
    ("接続詞", "In.265 類題3", "Tom enjoys soccer, (　　) his brother prefers baseball.", ["because", "once", "unless", "whereas"], 3, "whereas「一方で（対比）」（＝while）。", 3, "adv"),
    ("接続詞", "In.265 類題4", "Please hurry up (　　) we miss the opening speech.", ["in case", "so that", "unless", "even though"], 0, "in case S+V「〜するといけないので」。", 2, "jan"),

    # 12. 関係代名詞 that が好まれるケース (4)
    ("関係詞", "In.193 類題1", "This is the best ramen (　　) I have ever eaten.", ["that", "what", "when", "where"], 0, "先行詞に最上級（the best）がつくと関係代名詞 that が好まれる。", 1, "nov"),
    ("関係詞", "In.193 類題2", "She is the only friend (　　) truly understands me.", ["that", "what", "which", "where"], 0, "先行詞に the only がつくと that。", 2, "jan"),
    ("関係詞", "In.193 類題3", "Look at the boy and his dog (　　) are running in the park.", ["that", "what", "which", "who"], 0, "先行詞が「人＋動物（モノ）」→ 関係代名詞 that。", 2, "jan"),
    ("関係詞", "In.193 類題4", "This is the very book (　　) I was looking for.", ["that", "what", "when", "who"], 0, "the very（まさにその）がつく先行詞 → that。", 2, "jan"),

    # 13. 提案・要求動詞 + that S (should) 原形 (4)
    ("仮定法", "In.095 類題1", "The teacher insisted that every student (　　) the report by Monday.", ["finish", "finished", "finishes", "will finish"], 0, "要求・主張の insist that S (should) 原形 → finish。", 3, "adv"),
    ("仮定法", "In.095 類題2", "It is essential that he (　　) present at the meeting.", ["are", "be", "is", "was"], 1, "It is essential/necessary/important that S (should) 原形 → be。", 3, "adv"),
    ("仮定法", "In.095 類題3", "My coach recommended that I (　　) more water during practice.", ["drink", "drank", "drinks", "drinking"], 0, "recommend that S (should) 原形。", 3, "adv"),
    ("仮定法", "In.095 類題4", "They demanded that the road (　　) repaired immediately.", ["be", "is", "was", "were"], 0, "demand that S (should) be p.p. → be repaired。", 3, "adv"),

    # 14. 句動詞②（take after / come across / look up to / bring about） (4)
    ("熟語・その他", "In.960 類題1", "I came (　　) an old photo while cleaning my desk.", ["across", "after", "for", "over"], 0, "come across ~「〜に偶然出くわす／見つける」。", 2, "jan"),
    ("熟語・その他", "In.960 類題2", "Everyone in our town looks up (　　) Dr. Sato.", ["at", "for", "in", "to"], 3, "look up to ~「〜を尊敬する」。", 2, "jan"),
    ("熟語・その他", "In.960 類題3", "Ken really takes (　　) his mother in his kindness.", ["after", "for", "off", "over"], 0, "take after ~「（親などに）似ている」。", 2, "jan"),
    ("熟語・その他", "In.960 類題4", "New technology has brought (　　) big changes in education.", ["about", "down", "off", "up"], 0, "bring about ~「（変化・結果などを）引き起こす」。", 3, "adv"),

    # 15. 無生物主語構文 (4)
    ("動詞の語法", "In.620 類題1", "This app allows users (　　) foreign news easily.", ["read", "reading", "to read", "reads"], 2, "allow + O + to V「Oが〜できるようにする」。", 2, "jan"),
    ("動詞の語法", "In.620 類題2", "Heavy fog caused the flight (　　) delayed.", ["be", "being", "to be", "was"], 2, "cause + O + to be p.p.「Oが〜される原因になる」。", 3, "adv"),
    ("動詞の語法", "In.620 類題3", "The new bridge will enable us (　　) the island in 15 minutes.", ["reach", "reaching", "reached", "to reach"], 3, "2022年11月問4型：enable + O + to V。", 2, "jan"),
    ("動詞の語法", "In.620 類題4", "Bad weather forced them (　　) the outdoor event.", ["cancel", "canceling", "canceled", "to cancel"], 3, "force + O + to V「Oに〜することを余儀なくさせる」。", 2, "jan"),
]

assert len(BATCH_6_TWINS) == 60, f"Expected 60, got {len(BATCH_6_TWINS)}"
