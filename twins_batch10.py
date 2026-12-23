# -*- coding: utf-8 -*-
"""Batch 10: 15 High-1->High-2 grammar bridge & mixed review items x 4 Qs = 60 Qs.
Covers Adverb clause tenses, Past vs Perfect, Advanced passive, Modal certainty,
Inverted/mixed subjunctive, Infinitives, Preposition+gerund, Participle clauses,
Relative contrast, Non-restrictive relatives, Purpose/Result conjunctions,
Comparison rewrites, Pronoun references, Inversion, and Exclamations."""

BATCH_10_TWINS = [
    # 1. 副詞節（時・条件）の現在形 vs 名詞節のwill (4)
    ("時制・完了形", "In.010 類題1", "I’ll text you as soon as the train (　　) at Kyoto.", ["arrives", "arrived", "will arrive", "is arrive"], 0, "as soon as節（時の副詞節）は現在形。", 1, "nov"),
    ("時制・完了形", "In.010 類題2", "Nobody knows when the next big earthquake (　　).", ["happens", "happened", "will happen", "has happened"], 2, "動詞 knows の目的語（名詞節）なので未来は will happen！", 3, "adv"),
    ("時制・完了形", "In.010 類題3", "Unless you (　　) now, you’ll miss the opening ceremony.", ["leave", "left", "will leave", "are leaving"], 0, "unless節（条件の副詞節）は現在形。", 2, "jan"),
    ("時制・完了形", "In.010 類題4", "Please let me know if he (　　) able to come tomorrow.", ["is", "was", "will be", "has been"], 2, "let me know の目的語（〜かどうか：名詞節）→ will be。", 3, "adv"),

    # 2. 完了形と過去形の識別強化 (4)
    ("時制・完了形", "In.018 類題1", "My brother (　　) his leg while skiing last winter.", ["breaks", "broke", "has broken", "had broken"], 1, "last winter（過去の一点）→ 単純過去形 broke。", 1, "nov"),
    ("時制・完了形", "In.018 類題2", "I (　　) three cups of coffee so far today.", ["drink", "drank", "have drunk", "had drunk"], 2, "so far today（今のところまで）→ 現在完了 have drunk。", 2, "jan"),
    ("時制・完了形", "In.018 類題3", "She realized that she (　　) her notebook at home.", ["leaves", "left", "has left", "had left"], 3, "realized（過去）よりさらに前の出来事 → 過去完了 had left。", 2, "jan"),
    ("時制・完了形", "In.018 類題4", "It has been two weeks (　　) I last saw him.", ["after", "before", "for", "since"], 3, "It has been + 期間 + since S+V過去。", 1, "nov"),

    # 3. 受動態の総合識別 (4)
    ("受動態", "In.045 類題1", "The Mona Lisa (　　) by Leonardo da Vinci.", ["painted", "was painted", "has painted", "is painting"], 1, "過去の受動態 was painted by。", 1, "nov"),
    ("受動態", "In.045 類題2", "This room smells fresh because it (　　) just been painted.", ["has", "have", "is", "was"], 0, "現在完了受動態：has just been painted。", 2, "jan"),
    ("受動態", "In.045 類題3", "Students are not allowed (　　) smartphones during tests.", ["use", "using", "to use", "used"], 2, "allow O to V の受動態 → be allowed to V。", 2, "jan"),
    ("受動態", "In.045 類題4", "The loud noise (　　) heard from two miles away.", ["can", "can be", "is", "be"], 1, "助動詞＋受動態：can be heard。", 1, "nov"),

    # 4. 助動詞（推量の確信度） (4)
    ("助動詞", "In.066 類題1", "She hasn’t slept for 24 hours. She (　　) be exhausted.", ["can’t", "may", "must", "needn’t"], 2, "根拠に基づく強い推量「〜に違いない」＝must。", 1, "nov"),
    ("助動詞", "In.066 類題2", "Take a jacket. It (　　) get chilly later tonight.", ["might", "mustn’t", "needn’t", "shouldn’t"], 0, "弱い推量「〜かもしれない」＝might / may。", 1, "nov"),
    ("助動詞", "In.066 類題3", "That guy (　　) be Ken; Ken is studying in Australia right now.", ["can’t", "must", "might", "should"], 0, "否定の強い推量「〜のはずがない」＝can’t。", 1, "nov"),
    ("助動詞", "In.066 類題4", "The parcel (　　) arrive by tomorrow morning.", ["had better", "should", "need", "used to"], 1, "当然・見込み「〜のはずだ」＝should。", 2, "jan"),

    # 5. 仮定法（倒置・混合） (4)
    ("仮定法", "In.090 類題1", "(　　) I in your shoes, I would accept the offer.", ["Am", "Had", "Should", "Were"], 3, "If I were in your shoes の倒置 → Were I ~。", 3, "adv"),
    ("仮定法", "In.090 類題2", "(　　) you need any further help, please contact our office.", ["Had", "Should", "Were", "Would"], 1, "If you should need ~ の倒置 → Should you need ~。", 3, "adv"),
    ("仮定法", "In.090 類題3", "If we had taken the map, we (　　) lost right now.", ["aren’t", "weren’t", "wouldn’t be", "wouldn’t have been"], 2, "混合仮定法：過去の原因→現在の結果（right now → wouldn’t be）。", 3, "adv"),
    ("仮定法", "In.090 類題4", "Without clean water, living things (　　) survive.", ["cannot", "could not", "will not", "did not"], 1, "Without ~ を使った仮定法過去の帰結節 → could not survive。", 2, "jan"),

    # 6. 不定詞の総合チェック (4)
    ("不定詞", "In.130 類題1", "I have nothing interesting (　　) you today.", ["tell", "telling", "to tell", "told"], 2, "代名詞＋形容詞＋to不定詞の語順：nothing interesting to tell。", 2, "jan"),
    ("不定詞", "In.130 類題2", "It is necessary (　　) him to arrive ten minutes early.", ["by", "for", "of", "with"], 1, "necessary（客観判断）の意味上の主語は for him。", 1, "nov"),
    ("不定詞", "In.130 類題3", "She pretended not (　　) me when I waved.", ["see", "seeing", "to see", "saw"], 2, "不定詞の否定：not to see。", 2, "jan"),
    ("不定詞", "In.130 類題4", "He seems (　　) a wonderful time at the camp.", ["have", "having", "to be having", "has"], 2, "進行不定詞：seems to be having「楽しんでいる最中のようだ」。", 3, "adv"),

    # 7. 前置詞＋動名詞 (4)
    ("動名詞", "In.150 類題1", "She left the party without (　　) goodbye.", ["say", "saying", "to say", "said"], 1, "前置詞 without の後ろは動名詞 saying。", 1, "nov"),
    ("動名詞", "In.150 類題2", "I’m thinking of (　　) a new laptop this winter.", ["buy", "buying", "to buy", "bought"], 1, "think of -ing「〜しようと考えている」。", 1, "nov"),
    ("動名詞", "In.150 類題3", "He is good at (　　) complicated ideas simply.", ["explain", "explained", "explaining", "to explain"], 2, "前置詞 at の後ろは動名詞 explaining。", 1, "nov"),
    ("動名詞", "In.150 類題4", "Instead of (　　) a taxi, we decided to walk.", ["take", "taking", "to take", "took"], 1, "instead of -ing「〜する代わりに」。", 1, "nov"),

    # 8. 分詞構文の総合 (4)
    ("分詞・分詞構文", "In.186 類題1", "(　　) the email, he immediately called his boss.", ["Read", "Reading", "To read", "Reads"], 1, "能動の分詞構文「メールを読んで」。", 2, "jan"),
    ("分詞・分詞構文", "In.186 類題2", "(　　) with the old version, the new app is much faster.", ["Compare", "Compared", "Comparing", "To compare"], 1, "主節の主語 the new app は「比較される」側 → Compared。", 2, "jan"),
    ("分詞・分詞構文", "In.186 類題3", "He walked along the river, (　　) softly to himself.", ["sing", "sang", "singing", "sung"], 2, "付帯状況「歌いながら」→ singing。", 1, "nov"),
    ("分詞・分詞構文", "In.186 類題4", "(　　) born in Hokkaido, she loves skiing.", ["Be", "Being", "Been", "To be"], 1, "理由の受動分詞構文（Being を明示した形）→ Being born。", 2, "jan"),

    # 9. 関係詞 which / where / what 総合識別 (4)
    ("関係詞", "In.205 類題1", "That’s the exact library (　　) I studied for my exams.", ["that", "what", "where", "which"], 2, "場所＋完全文 → where。", 2, "jan"),
    ("関係詞", "In.205 類題2", "That’s the library (　　) was built over 100 years ago.", ["what", "when", "where", "which"], 3, "後ろの動詞 was の主語が欠けている → which。", 2, "jan"),
    ("関係詞", "In.205 類題3", "I couldn’t believe (　　) he told me yesterday.", ["that", "what", "which", "who"], 1, "先行詞なし＋told の目的語が欠けている → what。", 2, "jan"),
    ("関係詞", "In.205 類題4", "I know the reason (　　) he refused the invitation.", ["what", "which", "who", "why"], 3, "理由の先行詞 reason＋完全文 → why。", 1, "nov"),

    # 10. 非制限用法・前置詞＋which 総合 (4)
    ("関係詞", "In.214 類題1", "He bought two cameras, both of (　　) are waterproof.", ["them", "that", "which", "what"], 2, "2つの文をつなぐ both of + 関係代名詞 → which。", 3, "adv"),
    ("関係詞", "In.214 類題2", "She missed the train, (　　) made her late for class.", ["that", "what", "which", "who"], 2, "前の文全体を受ける , which（that 不可）。", 2, "jan"),
    ("関係詞", "In.214 類題3", "Mr. Suzuki, (　　) lives next door, is a retired pilot.", ["that", "what", "which", "who"], 3, "人の非制限用法は , who。", 1, "nov"),
    ("関係詞", "In.214 類題4", "This is the song to (　　) I often listen when studying.", ["that", "what", "which", "whom"], 2, "前置詞 to の直後で先行詞モノ → which。", 2, "jan"),

    # 11. 目的・結果の接続詞 (4)
    ("接続詞", "In.263 類題1", "The movie was (　　) boring that I fell asleep halfway.", ["so", "such", "too", "very"], 0, "so + 形容詞 + that。", 1, "nov"),
    ("接続詞", "In.263 類題2", "He is (　　) a kind teacher that every student likes him.", ["so", "such", "too", "very"], 1, "such + a + 形容詞 + 名詞 + that。", 2, "jan"),
    ("接続詞", "In.263 類題3", "Save your money now (　　) that you can travel next year.", ["as", "for", "so", "such"], 2, "so that S can ~「〜できるように」。", 1, "nov"),
    ("接続詞", "In.263 類題4", "Speak louder (　　) everyone at the back can hear you.", ["so that", "such that", "despite", "unless"], 0, "後ろが S+can+V の節なので so that。", 2, "jan"),

    # 12. 比較の書き換え (4)
    ("比較", "In.295 類題1", "No other river in Japan is as (　　) as the Shinano River.", ["long", "longer", "longest", "more long"], 0, "as + 原級 + as（最上級の意味）。", 1, "nov"),
    ("比較", "In.295 類題2", "The Shinano River is longer than any (　　) river in Japan.", ["all", "each", "other", "others"], 2, "than any other + 単数名詞。", 2, "jan"),
    ("比較", "In.295 類題3", "This tablet is (　　) lighter than the old model.", ["many", "more", "much", "very"], 2, "比較級を強める副詞＝much。", 1, "nov"),
    ("比較", "In.295 類題4", "The older I get, the (　　) important family becomes.", ["more", "most", "much", "very"], 0, "the + 比較級, the + 比較級。", 2, "jan"),

    # 13. 代名詞の総合 (4)
    ("代名詞", "In.360 類題1", "I need a warm coat. Do you have (　　) I can borrow?", ["it", "one", "that", "those"], 1, "不特定の同種単数名詞＝one。", 1, "nov"),
    ("代名詞", "In.360 類題2", "The population of China is larger than (　　) of Japan.", ["it", "one", "that", "those"], 2, "単数名詞 population の代用＝that。", 3, "adv"),
    ("代名詞", "In.360 類題3", "These apples are sweeter than (　　) we bought last week.", ["it", "one", "that", "those"], 3, "複数名詞 apples の代用＝those。", 2, "jan"),
    ("代名詞", "In.360 類題4", "Can I have (　　) look at the brochure?", ["another", "other", "others", "the others"], 0, "単数名詞 look の前「もう一度」＝another。", 1, "nov"),

    # 14. 倒置の総合 (4)
    ("省略・倒置・強調", "In.432 類題1", "Here (　　) the bus! Let’s hurry.", ["come", "comes", "is come", "coming"], 1, "Here + V + S（名詞主語 the bus：単数）→ comes。", 1, "nov"),
    ("省略・倒置・強調", "In.432 類題2", "Never (　　) forgotten her kindness.", ["I have", "have I", "I did", "did I"], 1, "否定語文頭倒置：Never have I forgotten。", 3, "adv"),
    ("省略・倒置・強調", "In.432 類題3", "Only when I moved out (　　) understand my parents.", ["I did", "did I", "I do", "do I"], 1, "Only + 副詞節が文頭 → 倒置 did I。", 3, "adv"),
    ("省略・倒置・強調", "In.432 類題4", "Seldom (　　) it snow heavily in this southern city.", ["do", "does", "is", "has"], 1, "否定副詞 Seldom が文頭＋一般動詞 snow → does。", 3, "adv"),

    # 15. 感嘆文・疑問文 (4)
    ("疑問文", "In.475 類題1", "(　　) a beautiful sunset that is!", ["How", "So", "Such", "What"], 3, "What + a + 形容詞 + 単数名詞 + S + V!。", 1, "nov"),
    ("疑問文", "In.475 類題2", "(　　) fast the new train runs!", ["How", "So", "Such", "What"], 0, "How + 形容詞/副詞 + S + V!。", 1, "nov"),
    ("疑問文", "In.475 類題3", "How (　　) do you go to the gym every week?", ["far", "long", "much", "often"], 3, "頻度を尋ねる疑問表現＝How often。", 1, "nov"),
    ("疑問文", "In.475 類題4", "How (　　) is it from your house to the station?", ["far", "long", "many", "often"], 0, "距離を尋ねる疑問表現＝How far。", 1, "nov"),
]

assert len(BATCH_10_TWINS) == 60, f"Expected 60, got {len(BATCH_10_TWINS)}"
