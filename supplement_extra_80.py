# -*- coding: utf-8 -*-
"""80 carefully crafted extra supplement questions (★1-★3 + cross-unit mixed)
for blindspot & low-coverage grammar units targeting Shinken High-1 Jan mock."""

EXTRA_SUPPLEMENTS_80 = [
    # ========== 仮定法ミックス（16問） ==========
    ("仮定法", "追加・仮定法9", "If she (　　) my advice yesterday, she wouldn’t be in trouble now.", ["followed", "had followed", "follows", "would follow"], 1, "混合仮定法：If節＝過去（had p.p.）、主節＝現在（wouldn’t be + now）。", "mcq", 3),
    ("仮定法", "追加・仮定法10", "I wish I (　　) taller so that I could play basketball better.", ["am", "have been", "were", "will be"], 2, "現在の事実に反する願望：I wish S + 過去形（be動詞は原則 were）。", "mcq", 1),
    ("仮定法", "追加・仮定法11", "If it (　　) rain tomorrow, the outdoor concert would be canceled.", ["should", "will", "would", "can"], 0, "実現の可能性が低い未来の仮定：If S should + 原形。", "mcq", 3),
    ("仮定法", "追加・仮定法12", "But (　　) your quick action, the fire would have spread to the next house.", ["by", "for", "from", "with"], 1, "But for ~「もし〜がなかったら」（= Without ~）。", "mcq", 2),
    ("仮定法", "追加・仮定法13", "If I (　　) to win the lottery, I would travel around the world.", ["am", "have", "were", "will"], 2, "If S were to + 原形「万一〜するとしたら」。", "mcq", 3),
    ("仮定法", "追加・仮定法14", "He looked at me as if he (　　) me before, though we had never met.", ["has seen", "had seen", "sees", "saw"], 1, "主節（looked過去）より前の事実に反する：as if S had p.p.。", "mcq", 3),
    ("仮定法", "追加・仮定法15", "What (　　) you do if you lost your smartphone abroad?", ["do", "did", "will", "would"], 3, "仮定法過去の疑問文：What would you do if S 過去形?", "mcq", 1),
    ("仮定法", "追加・仮定法16", "If I had known his phone number, I (　　) him immediately.", ["called", "would call", "would have called", "will have called"], 2, "仮定法過去完了の帰結節：would have + p.p.。", "mcq", 2),
    ("仮定法×助動詞", "追加・仮定法17", "You (　　) have caught the train if you had left ten minutes earlier.", ["can", "could", "may", "will"], 1, "仮定法過去完了で「〜できたのに」は could have p.p.。", "mcq", 2),
    ("仮定法×否定", "追加・仮定法18", "(　　) I known you were busy, I wouldn’t have called so late.", ["Did", "Had", "If", "Should"], 1, "if省略の倒置：Had I known (= If I had known)。", "mcq", 3),
    ("仮定法", "追加・仮定法19", "If only I (　　) enough money to buy that laptop!", ["had", "have", "will have", "would have"], 0, "If only ~「〜でありさえすれば」（= I wish ~）。", "mcq", 2),
    ("仮定法×比較", "追加・仮定法20", "It is time the city (　　) a better solution to traffic congestion.", ["find", "finds", "found", "will find"], 2, "It is time S + 過去形「そろそろ〜する時だ」。", "mcq", 2),
    ("仮定法×関係詞", "追加・仮定法21", "A true friend wouldn’t say something (　　) would hurt your feelings.", ["what", "who", "which", "whom"], 2, "先行詞 something を受ける主格関係代名詞＋仮定法 wouldn’t / would。", "mcq", 2),
    ("仮定法", "追加・仮定法22", "並べかえ：If ( been / had / I / careful / more ), I wouldn’t have made that mistake.", [], -1, "If I had been more careful（仮定法過去完了の条件節）。", "input", "I had been more careful", 2),
    ("仮定法×助動詞", "追加・仮定法23", "並べかえ：Without your help, ( could / have / I / not / passed ) the exam.", [], -1, "I could not have passed（仮定法過去完了）。", "input", "I could not have passed", 3),
    ("仮定法", "追加・仮定法24", "並べかえ：I wish ( known / I / had / truth / the ) earlier.", [], -1, "I had known the truth（過去の後悔）。", "input", "I had known the truth", 2),

    # ========== 比較ミックス（16問） ==========
    ("比較", "追加・比較9", "My smartphone is (　　) expensive than yours.", ["less", "little", "few", "more few"], 0, "劣等比較：less + 原級 + than「〜ほど…でない」。", "mcq", 1),
    ("比較", "追加・比較10", "This lake is twice (　　) that one.", ["as deep as", "deep as", "deeper", "more deep than"], 0, "倍数表現：twice as + 形容詞原級 + as。", "mcq", 1),
    ("比較", "追加・比較11", "Of the two sisters, Yuki is (　　) taller.", ["a", "the", "very", "most"], 1, "of the two（2人のうち）では比較級に the をつける！", "mcq", 2),
    ("比較", "追加・比較12", "She prefers reading books (　　) watching TV.", ["from", "over", "than", "to"], 3, "prefer A to B「BよりAを好む」（than 不可！）。", "mcq", 2),
    ("比較", "追加・比較13", "This model is far superior (　　) the previous one in speed.", ["for", "from", "than", "to"], 3, "ラテン比較級 superior / inferior / senior / junior は to。", "mcq", 2),
    ("比較×否定", "追加・比較14", "A whale is no (　　) a fish than a horse is.", ["less", "more", "most", "much"], 1, "クジラの構文：no more A than B「Bが〜でないのと同様Aも〜でない」。", "mcq", 3),
    ("比較", "追加・比較15", "There were no (　　) than 500 people at the free concert!", ["few", "fewer", "less", "little"], 1, "可算名詞 people なので no fewer than「500人もの（多い強調）」。", "mcq", 3),
    ("比較", "追加・比較16", "He is not (　　) clever as he thinks he is.", ["as", "more", "most", "very"], 0, "not as/so + 原級 + as「〜ほど…ではない」。", "mcq", 1),
    ("比較", "追加・比較17", "Mount Fuji is the (　　) mountain in Japan.", ["high", "higher", "highest", "most high"], 2, "最上級の基本：the + -est。", "mcq", 1),
    ("比較×代名詞", "追加・比較18", "The streets of Kyoto are narrower than (　　) of Tokyo.", ["it", "one", "that", "those"], 3, "複数名詞 streets の代用なので those（単数なら that）。", "mcq", 3),
    ("比較×助動詞", "追加・比較19", "He works much harder than he (　　) to.", ["use", "used", "using", "was used"], 1, "2021年1月型：比較級＋than S used to（昔よりずっと〜）。", "mcq", 2),
    ("比較×不定詞", "追加・比較20", "Please write back as soon as (　　).", ["can", "possible", "possibly", "will"], 1, "as ~ as possible（＝as ~ as S can）。", "mcq", 1),
    ("比較", "追加・比較21", "Nothing is (　　) important than your health.", ["as", "more", "most", "very"], 1, "否定語＋比較級＋than（最上級の意味：健康ほど大切なものはない）。", "mcq", 2),
    ("比較×数量", "追加・比較22", "We have (　　) time left than we expected.", ["few", "fewer", "less", "little"], 2, "不可算名詞 time の比較級は less。", "mcq", 1),
    ("比較", "追加・比較23", "並べかえ：The ( harder / you / the / study / better ) your grade will be.", [], -1, "The harder you study, the better（the＋比較級, the＋比較級）。", "input", "harder you study the better", 2),
    ("比較×不定詞", "追加・比較24", "並べかえ：He tried to read ( as / as / books / many / possible ).", [], -1, "as many books as possible「できるだけ多くの本」。", "input", "as many books as possible", 2),

    # ========== 否定ミックス（14問） ==========
    ("否定", "追加・否定7", "Not (　　) rich people are happy.", ["all", "any", "every", "none"], 0, "複数名詞 rich people への部分否定：Not all。", "mcq", 1),
    ("否定", "追加・否定8", "I don’t (　　) agree with your opinion, though I understand your point.", ["always", "ever", "hardly", "never"], 0, "部分否定：not always「いつも〜とは限らない」。", "mcq", 2),
    ("否定", "追加・否定9", "There are (　　) any mistakes in her English essay.", ["almost", "hardly", "nearly", "usually"], 1, "hardly any「ほとんど〜ない」（not ~ any の仲間）。", "mcq", 2),
    ("否定", "追加・否定10", "Very (　　) students knew the answer to that difficult question.", ["a few", "a little", "few", "little"], 2, "可算名詞 students＋否定「ほとんどいない」→ few。", "mcq", 1),
    ("否定×倒置", "追加・否定11", "Little (　　) that this small town would become famous worldwide.", ["he knew", "did he know", "he knows", "knew he"], 1, "否定副詞 Little が文頭 → 疑問文語順 did he know。", "mcq", 3),
    ("否定×倒置", "追加・否定12", "Hardly (　　) reached the station when the train left.", ["we had", "had we", "we have", "have we"], 1, "Hardly had S p.p. when ~（〜するとすぐに）。", "mcq", 3),
    ("否定×動名詞", "追加・否定13", "We never meet (　　) talking about our high school days.", ["but", "for", "unless", "without"], 3, "二重否定：never ~ without -ing「〜すれば必ず…する」。", "mcq", 3),
    ("否定×接続詞", "追加・否定14", "I can’t lend you the book, and (　　) can my brother.", ["either", "neither", "so", "too"], 1, "否定文への同意：neither + 助動詞 + S。", "mcq", 2),
    ("否定×接続詞", "追加・否定15", "Don’t call me after 10 p.m. (　　) it is an emergency.", ["if", "though", "unless", "when"], 2, "unless「〜しない限り」（＝if ... not）。", "mcq", 1),
    ("否定×比較", "追加・否定16", "He is (　　) lazy; in fact, he works very hard.", ["by no means", "in no time", "no longer", "no more"], 0, "by no means「決して〜ない」（強い否定）。", "mcq", 3),
    ("否定×助動詞", "追加・否定17", "You don’t (　　) to finish all the exercises today.", ["have", "must", "needn’t", "should"], 0, "don’t have to「〜する必要はない」。", "mcq", 1),
    ("否定×代名詞", "追加・否定18", "(　　) of the two answers is correct. Try again.", ["All", "Both", "Neither", "None"], 2, "2つのうち「どちらも〜ない」→ Neither（単数動詞 is）。", "mcq", 2),
    ("否定", "追加・否定19", "並べかえ：It is ( necessarily / not / true ) that expensive things are always good.", [], -1, "not necessarily「必ずしも〜ではない」（部分否定）。", "input", "not necessarily true", 2),
    ("否定×倒置", "追加・否定20", "並べかえ：Not only ( he / did / speak ) English, but he also spoke French.", [], -1, "Not only did he speak（否定語文頭倒置）。", "input", "did he speak", 3),

    # ========== 代名詞・数量ミックス（12問） ==========
    ("代名詞", "追加・代名詞7", "I lost my umbrella, so I have to buy a new (　　).", ["it", "one", "that", "those"], 1, "不特定の同じ種類の単数名詞（a/an/形容詞の後）＝one。", "mcq", 1),
    ("代名詞", "追加・代名詞8", "Your bicycle is old. You should fix (　　) before the race.", ["it", "one", "that", "these"], 0, "すでに特定された「それそのもの（your bicycle）」＝it。", "mcq", 1),
    ("代名詞×数量", "追加・代名詞9", "I’d like (　　) cup of coffee, please.", ["another", "other", "others", "the other"], 0, "単数可算名詞の前「もう1杯」＝another。", "mcq", 1),
    ("代名詞×数量", "追加・代名詞10", "She stayed in Hokkaido for (　　) two weeks to study farming.", ["another", "other", "others", "the other"], 0, "2022年1月型：another＋数詞＋複数名詞。", "mcq", 2),
    ("代名詞×一致", "追加・代名詞11", "(　　) student in this class has a tablet.", ["All", "Both", "Every", "Some"], 2, "Every + 単数名詞 + 単数動詞 has。", "mcq", 1),
    ("代名詞×一致", "追加・代名詞12", "Both of my parents (　　) teachers.", ["am", "are", "is", "was"], 1, "Both of ~ は複数扱い → are。", "mcq", 1),
    ("代名詞×数量", "追加・代名詞13", "(　　) of the water in the bottle was gone.", ["Few", "Many", "Most", "Several"], 2, "不可算名詞 water の大部分 → Most of。", "mcq", 1),
    ("代名詞×数量", "追加・代名詞14", "I need (　　) information about the summer camp.", ["a few", "an", "many", "some"], 3, "information は不可算名詞 → some（a/an/many 不可）。", "mcq", 1),
    ("代名詞×数量", "追加・代名詞15", "He has three cats. One is white, and (　　) are black.", ["another", "other", "others", "the others"], 3, "残りすべて（2匹特定）＝the others。", "mcq", 2),
    ("代名詞×数量", "追加・代名詞16", "Some students walked home, while (　　) took the bus.", ["another", "other", "others", "the other"], 2, "対比：some ~, while others ...（不特定）。", "mcq", 2),
    ("代名詞×受動", "追加・代名詞17", "The police gave me (　　) useful advice.", ["a", "an", "many", "some"], 3, "advice は不可算名詞 → some。", "mcq", 1),
    ("代名詞×整序", "追加・代名詞18", "並べかえ：There are ( the / of / both / trees / on / sides ) street.", [], -1, "trees on both sides of the street。", "input", "trees on both sides of the", 2),

    # ========== 疑問文・間接疑問・時条件の副詞節ミックス（12問） ==========
    ("疑問文", "追加・疑問7", "Can you tell me where (　　) yesterday?", ["did Ken go", "Ken went", "went Ken", "does Ken go"], 1, "間接疑問の語順：疑問詞＋S＋V（過去）。", "mcq", 1),
    ("疑問文", "追加・疑問8", "What time (　　) the movie start tonight?", ["do", "does", "is", "are"], 1, "一般動詞 start の疑問文＋三人称単数。", "mcq", 1),
    ("疑問文", "追加・疑問9", "You haven’t finished your homework yet, (　　)?", ["did you", "didn’t you", "have you", "haven’t you"], 2, "否定文の付加疑問は肯定形（have you?）。", "mcq", 2),
    ("疑問文", "追加・疑問10", "“Didn’t you go to Osaka last week?” “No, I (　　). I stayed home.”", ["did", "didn’t", "have", "wasn’t"], 1, "否定疑問文でも「行かなかった」なら No, I didn’t。", "mcq", 1),
    ("疑問文×動詞", "追加・疑問11", "Where do you think (　　)?", ["does she live", "is she living", "she does live", "she lives"], 3, "think/believe を挟む疑問文：疑問詞＋do you think＋S＋V（she lives）。", "mcq", 3),
    ("疑問文", "追加・疑問12", "How (　　) does it take from here to the station by bus?", ["far", "long", "many", "often"], 1, "所要時間を尋ねる疑問表現＝How long。", "mcq", 1),
    ("時制×副詞節", "追加・副詞節1", "When she (　　) home tonight, I’ll tell her the news.", ["comes", "came", "will come", "is coming"], 0, "時の副詞節（when節）は現在形で未来を表す。", "mcq", 1),
    ("時制×副詞節", "追加・副詞節2", "Please ask him when he (　　) back from Tokyo.", ["comes", "came", "will come", "has come"], 2, "名詞節（〜いつ戻るのか）なので未来は will come！（最重要識別）", "mcq", 3),
    ("時制×副詞節", "追加・副詞節3", "We will start the meeting as soon as everyone (　　).", ["arrive", "arrives", "will arrive", "arrived"], 1, "as soon as 節（時の副詞節）は現在形（三単現s）。", "mcq", 1),
    ("時制×副詞節", "追加・副詞節4", "Don’t leave the room before the bell (　　).", ["ring", "rings", "rang", "will ring"], 1, "before節（時の副詞節）は現在形。", "mcq", 1),
    ("疑問文×不定詞", "追加・疑問13", "並べかえ：I don’t know ( to / bus / which / take ) to the museum.", [], -1, "疑問詞 + 名詞 + to V：which bus to take。", "input", "which bus to take", 2),
    ("疑問文", "追加・疑問14", "並べかえ：Do you know ( like / was / weather / what / the ) in London?", [], -1, "間接疑問 what the weather was like（〜はどんな天気だったか）。", "input", "what the weather was like", 3),

    # ========== 状態動詞・動名詞慣用・無生物主語・総合ミックス（10問） ==========
    ("動詞の語法", "追加・語法7", "I didn’t mean to hurt you. I owe you (　　) apology.", ["a", "an", "the", "some"], 1, "owe 人 an apology（人に謝罪する必要がある）。", "mcq", 2),
    ("動詞の語法", "追加・語法8", "This box (　　) twelve bottles of juice.", ["contains", "is containing", "is contained", "contain"], 0, "contain（含む・入っている）は状態動詞（進行形不可）。", "mcq", 2),
    ("動詞の語法", "追加・語法9", "The wet road (　　) us from arriving on time.", ["kept", "made", "let", "forced"], 0, "keep O from -ing（Oが〜するのを妨げる）。", "mcq", 2),
    ("動詞の語法", "追加・語法10", "The article (　　) that we should reduce plastic waste.", ["says", "speaks", "talks", "tells"], 0, "無生物主語＋say(s)「記事には〜と書いてある」。", "mcq", 1),
    ("動名詞", "追加・動名詞1", "She objected (　　) the new schedule.", ["to change", "to changing", "changing", "change"], 1, "object to -ing（to は前置詞！）。", "mcq", 3),
    ("動名詞", "追加・動名詞2", "I’m sorry, I can’t avoid (　　) him at the party.", ["meet", "meeting", "to meet", "met"], 1, "avoid は動名詞のみ目的語にとる。", "mcq", 1),
    ("動名詞", "追加・動名詞3", "What about (　　) dinner together after class?", ["have", "having", "to have", "had"], 1, "前置詞 about の後ろは動名詞 having。", "mcq", 1),
    ("動名詞×受動", "追加・動名詞4", "He was proud of (　　) chosen as team captain.", ["be", "being", "have", "to be"], 1, "前置詞 of＋受動の動名詞 being p.p.。", "mcq", 3),
    ("動詞×不定詞", "追加・総合1", "並べかえ：The heavy rain ( impossible / for / it / made / to / us ) play outside.", [], -1, "形式目的語：made it impossible for us to play。", "input", "made it impossible for us to", 3),
    ("分詞×語法", "追加・総合2", "並べかえ：I had ( my / checked / eyes / by ) a doctor yesterday.", [], -1, "have + モノ + p.p.：had my eyes checked by。", "input", "my eyes checked by", 2),
]

assert len(EXTRA_SUPPLEMENTS_80) == 80, f"Expected 80, got {len(EXTRA_SUPPLEMENTS_80)}"
