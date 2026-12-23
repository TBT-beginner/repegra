# -*- coding: utf-8 -*-
"""Batch 2: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers Subjunctive, Comparison, Negation, Pronouns, Indirect Qs, Adverb clauses,
Causatives/Perception, Agreement, Cleft sentences, and Gerund/Verb idioms."""

BATCH_2_TWINS = [
    # 1. 仮定法過去 (4)
    ("仮定法", "In.079 類題1", "If I (　　) your address, I would send you a New Year’s card.", ["had", "have", "will have", "would have"], 0, "現在の事実に反する仮定法過去：If S 過去形, S would 原形。", 1, "jan"),
    ("仮定法", "In.079 類題2", "If it (　　) not so cold today, we could eat lunch in the park.", ["is", "was been", "were", "will be"], 2, "仮定法過去の be動詞は原則 were。", 1, "jan"),
    ("仮定法", "In.079 類題3", "I wish we (　　) more time to talk before your train leaves.", ["had", "have", "will have", "would have"], 0, "現在の願望 I wish S + 過去形「〜ならいいのに」。", 2, "jan"),
    ("仮定法", "In.079 類題4", "He speaks to me as if he (　　) my boss.", ["is", "were", "will be", "has been"], 1, "as if + 仮定法過去「まるで〜であるかのように」。", 2, "adv"),

    # 2. 仮定法過去完了 & Without/But for (4)
    ("仮定法", "In.085 類題1", "If she (　　) earlier, she wouldn’t have missed the flight.", ["has left", "had left", "left", "would leave"], 1, "仮定法過去完了：If S had p.p., S would have p.p.。", 2, "adv"),
    ("仮定法", "In.085 類題2", "If I hadn’t stayed up late last night, I (　　) sleepy now.", ["am not", "was not", "wouldn’t be", "wouldn’t have been"], 2, "混合仮定法：過去の原因（hadn’t stayed up）→ 現在の結果（now → wouldn’t be）。", 3, "adv"),
    ("仮定法", "In.085 類題3", "(　　) your advice, I would have made a big mistake.", ["Because of", "Except", "Unless", "Without"], 3, "Without ~「もし〜がなかったら」（= But for ~）。", 2, "adv"),
    ("仮定法", "In.085 類題4", "I wish I (　　) that expensive jacket last month.", ["didn’t buy", "hadn’t bought", "haven’t bought", "wouldn’t buy"], 1, "過去の後悔：I wish S + hadn’t + p.p.。", 2, "adv"),

    # 3. 比較：倍数・原級・強調 (4)
    ("比較", "In.275 類題1", "My new laptop is (　　) faster than my old one.", ["many", "more", "much", "very"], 2, "比較級を強めるのは much / far / even / a lot（very 不可）。", 1, "nov"),
    ("比較", "In.275 類題2", "This building is three times (　　) that tower.", ["as tall as", "tall as", "taller as", "more tall than"], 0, "倍数表現：three times as + 原級 + as。", 1, "jan"),
    ("比較", "In.275 類題3", "The room is not (　　) large as we expected.", ["as", "more", "most", "very"], 0, "not as/so + 原級 + as「〜ほど…でない」。", 1, "nov"),
    ("比較", "In.275 類題4", "The (　　) we start, the sooner we can finish the work.", ["earlier", "earliest", "early", "more early"], 0, "the + 比較級, the + 比較級「〜すればするほど、ますます〜」。", 2, "jan"),

    # 4. 比較：最上級・慣用・代用 that/those (4)
    ("比較", "In.301 類題1", "Of the two plans, the first one is (　　) practical.", ["a more", "more", "the more", "the most"], 2, "of the two（2つのうち）では比較級に the をつける！", 2, "jan"),
    ("比較", "In.301 類題2", "The climate of Okinawa is milder than (　　) of Tokyo.", ["it", "one", "that", "those"], 2, "比較対象の単数名詞 climate の繰り返しを避ける that。", 3, "adv"),
    ("比較", "In.301 類題3", "She prefers tea (　　) coffee in the morning.", ["from", "over", "than", "to"], 3, "prefer A to B「BよりAを好む」（than は使わない）。", 2, "jan"),
    ("比較", "In.301 類題4", "He has (　　) 500 yen left, so he can’t buy that book.", ["no fewer than", "no less than", "no more than", "not less than"], 2, "no more than ~「たった〜しか」（少ないことへの強調）。", 3, "adv"),

    # 5. 否定：部分否定・準否定・倒置 (4)
    ("否定", "In.390 類題1", "Not (　　) of the two twins wears glasses; only the younger one does.", ["all", "both", "either", "none"], 1, "2023年1月問4型：2人の部分否定は not both。", 2, "jan"),
    ("否定", "In.390 類題2", "Not (　　) good ideas are easy to put into practice.", ["all", "any", "either", "no"], 0, "複数名詞に対する部分否定：Not all「すべて〜というわけではない」。", 2, "jan"),
    ("否定", "In.390 類題3", "I (　　) know anyone in this neighborhood since I just moved here.", ["almost", "hardly", "nearly", "usually"], 1, "準否定語 hardly「ほとんど〜ない」。", 1, "nov"),
    ("否定", "In.390 類題4", "Never (　　) such a breathtaking view from a mountain top.", ["I had seen", "I have seen", "have I seen", "seen I have"], 2, "否定語が文頭 → 疑問文の語順（倒置）have I seen。", 3, "adv"),

    # 6. 代名詞：another / other / others / the other(s) (4)
    ("代名詞", "In.326 類題1", "We have to stay here for (　　) three days because of the typhoon.", ["another", "other", "others", "the other"], 0, "2022年1月問4型：another＋数詞＋複数名詞「さらに〜日」。", 2, "jan"),
    ("代名詞", "In.326 類題2", "I have two bags. One is black, and (　　) is brown.", ["another", "other", "others", "the other"], 3, "2つのうち残りの1つ（特定）→ the other。", 1, "nov"),
    ("代名詞", "In.326 類題3", "Some people enjoy loud music, while (　　) prefer quiet places.", ["another", "other", "others", "the other"], 2, "不特定の対比：some ~, others ...。", 2, "jan"),
    ("代名詞", "In.326 類題4", "Five students joined. Three are from Osaka, and (　　) are from Kobe.", ["another", "other", "others", "the others"], 3, "特定された残りの全員（2人）→ the others。", 2, "jan"),

    # 7. 主語と動詞の一致 & 相関接続詞 (4)
    ("主語と動詞の一致", "In.374-1 類題1", "Not only Ken but also his parents (　　) excited about the trip.", ["am", "are", "is", "was"], 1, "Not only A but also B は B（parents：複数）に動詞を一致。", 2, "jan"),
    ("主語と動詞の一致", "In.374-1 類題2", "A number of tourists (　　) visiting this shrine every autumn.", ["am", "are", "is", "was"], 1, "2022年1月問1型：a number of ~（たくさんの）は複数扱い。", 2, "jan"),
    ("主語と動詞の一致", "In.374-1 類題3", "The number of foreign visitors (　　) increasing rapidly these days.", ["am", "are", "is", "were"], 2, "the number of ~（〜の数）は単数扱い → is。", 2, "jan"),
    ("主語と動詞の一致", "In.374-1 類題4", "Tom, as well as his sisters, (　　) going to attend the concert.", ["am", "are", "is", "were"], 2, "2019年1月問3型：A as well as B は A（Tom：単数）に一致。", 3, "jan"),

    # 8. 強調構文 (4)
    ("省略・倒置・強調", "In.437-1 類題1", "It was yesterday morning (　　) I found the lost key.", ["what", "when", "where", "that"], 3, "強調構文の基本形：It is / was 〜 that ...。", 1, "nov"),
    ("省略・倒置・強調", "In.437-1 類題2", "It was my older brother (　　) fixed the broken bicycle.", ["what", "which", "who", "whom"], 2, "強調する対象が人（主語）のときは that 以外に who も可。", 2, "jan"),
    ("省略・倒置・強調", "In.437-1 類題3", "It was in this quiet library (　　) I first met my mentor.", ["that", "what", "which", "whom"], 0, "場所の副詞句を強調するときは that を使う（where は不可）。", 2, "jan"),
    ("省略・倒置・強調", "In.437-1 類題4", "(　　) was it that made her change her mind so suddenly?", ["How", "What", "When", "Where"], 1, "強調構文の疑問詞疑問文：What was it that ~?。", 3, "adv"),

    # 9. 間接疑問文 (4)
    ("疑問文", "In.446 類題1", "Could you tell me how much (　　) to ship this box to Tokyo?", ["does it cost", "it costs", "will it cost", "costs it"], 1, "2023年1月B1型：間接疑問は「疑問詞＋S＋V」の語順。", 2, "jan"),
    ("疑問文", "In.446 類題2", "I wonder (　　) the new restaurant near the station is open today.", ["if", "that", "what", "which"], 0, "「〜かどうか」を表す間接疑問の接続詞は if / whether。", 1, "nov"),
    ("疑問文", "In.446 類題3", "Where do you think (　　) his lost passport?", ["did he drop", "he dropped", "dropped he", "does he drop"], 1, "think/believe を挟む疑問文：Where do you think + S + V。", 3, "adv"),
    ("疑問文", "In.446 類題4", "Once you read this book, you’ll understand (　　) it is.", ["how useful", "so useful", "such useful", "what useful"], 0, "2021年1月問4型：how + 形容詞 + S + V。", 2, "jan"),

    # 10. 時・条件の副詞節 vs 名詞節 (4)
    ("時制・完了形", "In.009 類題1", "We won’t start dinner until Dad (　　) home.", ["comes", "came", "will come", "is come"], 0, "until節（時の副詞節）は未来のことでも現在形。", 1, "nov"),
    ("時制・完了形", "In.009 類題2", "If it (　　) tomorrow, we’ll hold the event indoors.", ["rain", "rains", "will rain", "rained"], 1, "2023年1月問5型：if条件節の中は現在形。", 1, "jan"),
    ("時制・完了形", "In.009 類題3", "I don’t know if it (　　) sunny this weekend.", ["is", "was", "will be", "has been"], 2, "名詞節の if「〜かどうか」は未来のことなら will be！", 3, "adv"),
    ("時制・完了形", "In.009 類題4", "Call me as soon as you (　　) your flight ticket.", ["book", "booked", "will book", "are booking"], 0, "as soon as節（時の副詞節）は現在形。", 1, "jan"),

    # 11. 動名詞の慣用表現（cannot help / feel like / worth / look forward to） (4)
    ("動名詞", "In.155 類題1", "When I saw that funny video, I couldn’t help (　　).", ["laugh", "laughing", "to laugh", "laughed"], 1, "2019年1月問4型：cannot help -ing「〜せずにはいられない」。", 2, "jan"),
    ("動名詞", "In.155 類題2", "I’m looking forward to (　　) you again next spring.", ["see", "seeing", "seen", "saw"], 1, "look forward to の to は前置詞 → 後ろは -ing。", 1, "nov"),
    ("動名詞", "In.155 類題3", "This old temple is well worth (　　).", ["visit", "visited", "visiting", "to visit"], 2, "be worth -ing「〜する価値がある」。", 2, "jan"),
    ("動名詞", "In.155 類題4", "Do you feel like (　　) for a walk along the river?", ["go", "going", "to go", "went"], 1, "2024年1月問4型：feel like -ing「〜したい気がする」。", 1, "jan"),

    # 12. 知覚動詞 + O + 原形 / -ing / p.p. (4)
    ("分詞・分詞構文", "In.174-1 類題1", "I heard my phone (　　) in the next room.", ["ring", "rang", "to ring", "rung"], 0, "知覚動詞 hear + O + 原形（または -ing）：スマホが鳴る（能動）。", 2, "jan"),
    ("分詞・分詞構文", "In.174-1 類題2", "She felt someone (　　) her shoulder gently.", ["tap", "tapped", "to tap", "taps"], 0, "誰かが肩をトントン叩く（能動）→ 原形 tap。", 2, "jan"),
    ("分詞・分詞構文", "In.174-1 類題3", "I saw my bag (　　) out of the room by a staff member.", ["carry", "carried", "carrying", "to carry"], 1, "2025年1月問4型：バッグは「運ばれる」側 → p.p. carried。", 2, "jan"),
    ("分詞・分詞構文", "In.174-1 類題4", "We heard the crowd (　　) loudly when the goal was scored.", ["cheer", "cheered", "to cheer", "cheered by"], 0, "観衆が歓声を上げる（能動）→ 原形 cheer。", 2, "jan"),

    # 13. 使役動詞の受動態 be made to V (4)
    ("受動態", "In.038 類題1", "The students were made (　　) the essay again.", ["rewrite", "rewritten", "rewriting", "to rewrite"], 3, "2022年1月B2型：使役 make の受動態では to が復活する！", 3, "jan"),
    ("受動態", "In.038 類題2", "My sister made me (　　) her room yesterday.", ["clean", "cleaned", "cleaning", "to clean"], 0, "能動態の使役 make + O + 原形（to はつけない）。", 1, "nov"),
    ("受動態", "In.038 類題3", "He was seen (　　) the building around midnight.", ["enter", "entered", "to enter", "enters"], 2, "知覚動詞の受動態でも to が復活：be seen to V。", 3, "adv"),
    ("受動態", "In.038 類題4", "These delicate plants need to be taken care (　　) every day.", ["at", "by", "for", "of"], 3, "2021年1月C1型：群動詞 take care of の受動態では of を落とさない！", 2, "jan"),

    # 14. 感情分詞 (-ing vs -ed) (4)
    ("分詞・分詞構文", "In.790 類題1", "The science lecture was so (　　) that nobody fell asleep.", ["interest", "interested", "interesting", "interests"], 2, "2022年1月問2型：講義は人を「興味づける」側 → interesting。", 1, "nov"),
    ("分詞・分詞構文", "In.790 類題2", "All the children looked very (　　) about the school trip.", ["excite", "excited", "exciting", "excitement"], 1, "子どもたちは「ワクワクさせられる」側 → excited。", 1, "nov"),
    ("分詞・分詞構文", "In.790 類題3", "The movie had a very (　　) ending.", ["surprise", "surprised", "surprising", "surprises"], 2, "結末は人を「驚かせる」側 → surprising。", 2, "jan"),
    ("分詞・分詞構文", "In.790 類題4", "We were completely (　　) with his violin performance.", ["satisfy", "satisfied", "satisfying", "satisfaction"], 1, "2022年11月問2型：人は「満足させられる」→ be satisfied with。", 2, "jan"),

    # 15. 状態動詞・不可算名詞 (4)
    ("動詞の語法", "In.654 類題1", "My brother (　　) to the school photography club.", ["belongs", "is belong", "is belonging", "was belonged"], 0, "2024年1月問3型：belong to は状態動詞（進行形・受動態不可）。", 1, "jan"),
    ("動詞の語法", "In.654 類題2", "The team (　　) of ten players and one coach.", ["consists", "is consisted", "is consisting", "consist"], 0, "consist of「〜から成る」は自動詞・状態動詞。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.654 類題3", "She gave me some helpful (　　) about studying abroad.", ["advice", "advices", "an advice", "many advice"], 0, "advice は不可算名詞（複数形 advices・a/an 不可）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.654 類題4", "There were many endangered (　　) living in that forest.", ["damage", "information", "knowledge", "species"], 3, "2025年1月問5型：単複同形の species が正解（他3語は不可算）。", 2, "jan"),
]

assert len(BATCH_2_TWINS) == 60, f"Expected 60, got {len(BATCH_2_TWINS)}"
