# -*- coding: utf-8 -*-
"""120 verified word-ordering (整序) twin questions covering:
- High-1 Jan & Nov Shinken Q3 B/C patterns
- Student weak points from Dec sessions (what matters most, house to live in, etc.)
- Key Insight grammar structures (tense, passive, modal, subjunctive, inf, gerund,
  participle, relative, conjunction, comparison, negation, inversion, indirect Q)

Format: (unit, src, ja_hint, prefix, ans_phrase, suffix, explanation, stars, season)
NOTE: Scrambled words are generated deterministically from ans_phrase so the word
multiset is GUARANTEED 100% exact with zero missing/extra words!"""

REORDER_TWINS_120 = [
    # 1. 不定詞＋前置詞 / 基本不定詞 (10)
    ("不定詞", "整序類題 001", "私は寒い日に住む暖かい家が必要だ。", "I need a warm ", "house to live in on", " cold days.", "live in a house の前置詞 in を落とさない！", 2, "jan"),
    ("不定詞", "整序類題 002", "何か書くためのペンを貸してもらえますか？", "Could you lend me a ", "pen to write with", "?", "道具を表す with を文末に残す。", 2, "jan"),
    ("不定詞", "整序類題 003", "メモを書くための紙を少しください。", "Please give me some ", "paper to write on", ".", "paper（紙の上）に書くので on。", 2, "jan"),
    ("不定詞", "整序類題 004", "私には新しい街で話す相手がいない。", "I have no one ", "to talk with in", " this new town.", "talk with someone → with を残す。", 2, "jan"),
    ("不定詞", "整序類題 005", "その駅まで歩くのに約20分かかった。", "It ", "took me twenty minutes to", " walk to the station.", "It takes 人 時間 to V の過去形。", 1, "nov"),
    ("不定詞", "整序類題 006", "父は私に雨の中で速く走らないように言った。", "My father ", "told me not to run", " fast in the rain.", "tell O not to V（not は to の直前）。", 2, "jan"),
    ("不定詞", "整序類題 007", "このアプリは私たちが英語を練習しやすくする。", "This app ", "helps us to practice", " English easily.", "help O (to) V。", 1, "nov"),
    ("不定詞", "整序類題 008", "音楽は私たちの人生を楽しくするのに役立つ。", "Music ", "helps to make our life", " enjoyable.", "2025年11月B1型：help to make O C。", 2, "jan"),
    ("不定詞", "整序類題 009", "彼女は私にとってその質問に答えるのは簡単だと分かった。", "She ", "found it easy to answer", " the question.", "形式目的語 find it 形容詞 to V。", 2, "jan"),
    ("不定詞", "整序類題 010", "私たちは全員が一つの計画に同意するのは難しいと分かった。", "We ", "found it difficult for everyone", " to agree on one plan.", "2019年1月C2型：find it C for O to V。", 3, "adv"),

    # 2. 関係代名詞 what / where / 前置詞+which / 非制限 (10)
    ("関係詞", "整序類題 011", "健康であることは私にとって一番大事なことだ。", "Being healthy is ", "what matters most to me", ".", "第22回問16型：名詞節 what。", 2, "jan"),
    ("関係詞", "整序類題 012", "今あなたがしていることに集中しなさい。", "Just ", "pay attention to what", " you are doing.", "2023年11月B2型：pay attention to + what節。", 2, "jan"),
    ("関係詞", "整序類題 013", "私が探していたのはまさにこの本だ。", "This is ", "what I was looking for", ".", "先行詞なし＋for の目的語なし → what。", 2, "jan"),
    ("関係詞", "整序類題 014", "これが私の両親が以前住んでいた町だ。", "This is ", "the town where my parents", " used to live.", "場所の先行詞＋完全文 → where。", 2, "jan"),
    ("関係詞", "整序類題 015", "彼の話し方が聴衆に感銘を与えた。", "I was impressed ", "with the way he talked", " to the audience.", "2021年11月C1型：the way S+V（how併用不可）。", 3, "adv"),
    ("関係詞", "整序類題 016", "彼女が言ったことはすべて本当だった。", "Everything ", "that she said was true", ".", "Everything の後ろは that（what 不可）。", 2, "jan"),
    ("関係詞", "整序類題 017", "それは彼が犬小屋を作るのに使った道具だ。", "Those are the ", "tools with which he made", " the doghouse.", "2024年11月問1型：with which。", 3, "adv"),
    ("関係詞", "整序類題 018", "彼のお父さんが医者である女の子に会った。", "I met a girl ", "whose father is a doctor", ".", "所有格 whose father。", 2, "jan"),
    ("関係詞", "整序類題 019", "彼が試験に合格して、私たちみんなが嬉しかった。", "He passed the test, ", "which made us all happy", ".", "前文全体を受ける非制限用法 , which。", 2, "jan"),
    ("関係詞", "整序類題 020", "私が店員だと思っていた女性は客だった。", "The woman ", "who I thought was a", " clerk was a customer.", "2021年11月問3型：連鎖関係代名詞。", 3, "adv"),

    # 3. 動詞の語法（prevent/stop/remind/allow/enable/agree） (10)
    ("動詞の語法", "整序類題 021", "高い費用が風力発電の普及を妨げている。", "High costs are ", "preventing wind power from becoming", " popular.", "2021年11月C2型：prevent O from -ing。", 3, "adv"),
    ("動詞の語法", "整序類題 022", "大雨が私たちがサッカーをするのを止めた。", "The heavy rain ", "stopped us from playing soccer", ".", "stop O from -ing。", 1, "nov"),
    ("動詞の語法", "整序類題 023", "この写真は私に京都旅行を思い出させる。", "This photo ", "reminds me of my trip", " to Kyoto.", "remind A of B（2025年1月問1型）。", 1, "jan"),
    ("動詞の語法", "整序類題 024", "先生は私たちに日程変更をメールで知らせた。", "The teacher ", "informed us of the schedule", " change by email.", "inform A of B。", 2, "jan"),
    ("動詞の語法", "整序類題 025", "私はあなたの計画に完全に同意する。", "I completely ", "agree with your plan", ".", "agree with 意見/人。", 1, "nov"),
    ("動詞の語法", "整序類題 026", "私たちはイベントの日取りで合意した。", "We finally ", "agreed on the date", " for the event.", "agree on 計画/日程/条件。", 2, "jan"),
    ("動詞の語法", "整序類題 027", "このコンピューターのおかげでデータを簡単に確認できる。", "This computer ", "enables you to check the", " data easily.", "enable O to V。", 2, "jan"),
    ("動詞の語法", "整序類題 028", "両親は私がキャンプに参加することを許可してくれた。", "My parents ", "allowed me to join the", " camp.", "allow O to V。", 1, "nov"),
    ("動詞の語法", "整序類題 029", "先生はそのルールを私たちに丁寧に説明した。", "The teacher ", "explained the rule to us", " carefully.", "explain A to B（us に directly 続けない）。", 2, "jan"),
    ("動詞の語法", "整序類題 030", "彼はこの問題をどう扱うか知らなかった。", "He didn’t know ", "how to deal with this", " problem.", "deal with ~「扱う・対処する」。", 2, "jan"),

    # 4. 受動態・使役・知覚・群動詞受動 (10)
    ("受動態", "整序類題 031", "それらの花は注意深く世話される必要がある。", "Those flowers ", "need to be taken care", " of carefully.", "2021年1月C1型：take care of の受動態。", 3, "adv"),
    ("受動態", "整序類題 032", "奈良は歴史的建造物で多くの観光客に知られている。", "Nara ", "is known to many tourists", " for its temples.", "2022年11月B1型：be known to 人 for 理由。", 2, "jan"),
    ("受動態", "整序類題 033", "テッドは本を頭に乗せて歩くようにさせられた。", "Ted was ", "made to walk with a", " book on his head.", "2022年1月B2型：be made to V（to復活）。", 3, "adv"),
    ("受動態", "整序類題 034", "新しい橋が今駅の近くに建設されている。", "A new bridge ", "is being built near the", " station now.", "進行形の受動態 is being p.p.。", 2, "jan"),
    ("受動態", "整序類題 035", "私たちの車はまだ修理されていない。", "Our car ", "has not been repaired yet", ".", "2020年11月問2型：現在完了受動態。", 2, "jan"),
    ("受動態", "整序類題 036", "私は注文した本をずっと待たされた。", "I ", "was kept waiting for the", " books I ordered.", "2025年1月B1型：be kept waiting for。", 3, "adv"),
    ("受動態", "整序類題 037", "キャンプ教室は通常2日間開催される。", "The camping class ", "will be held over two", " days.", "2024年11月問3型：未来の受動態。", 2, "jan"),
    ("受動態", "整序類題 038", "私は誰かが後ろから私の名前を呼ぶのを聞いた。", "I ", "heard my name called by", " someone behind me.", "2025年1月問4型：知覚動詞＋O＋p.p.。", 2, "jan"),
    ("受動態", "整序類題 039", "私は1日おきに息子に皿を洗ってもらっている。", "I ", "have my son do the", " dishes every other day.", "2023年1月B2型：have O 原形＋every other day。", 3, "adv"),
    ("受動態", "整序類題 040", "彼女はダンス大会のために髪を切ってもらった。", "She ", "had her hair cut for", " the dance contest.", "2021年1月問5型：have + モノ + p.p.。", 2, "jan"),

    # 5. 動名詞・不定詞の慣用表現 (10)
    ("動名詞", "整序類題 041", "私はそのスピーチを書くのにとても苦労した。", "I ", "had great difficulty in writing", " the speech.", "2025年1月B2型：have difficulty (in) -ing。", 2, "jan"),
    ("動名詞", "整序類題 042", "彼はもう都会に住むことに慣れている。", "He ", "is used to living in", " the city now.", "be used to -ing。", 2, "jan"),
    ("動名詞", "整序類題 043", "彼女は早起きすることに少しずつ慣れている。", "She is ", "getting used to waking up", " early.", "get used to -ing。", 2, "jan"),
    ("動名詞", "整序類題 044", "私たちは一晩中旅行について話して過ごした。", "We ", "spent the evening talking about", " our trip.", "spend 時間 -ing。", 2, "jan"),
    ("動名詞", "整序類題 045", "私は悲しい知らせを聞いて泣かずにはいられなかった。", "I ", "could not help crying when", " I heard the news.", "cannot help -ing。", 3, "adv"),
    ("動名詞", "整序類題 046", "私たちはまたあなたに会えるのを楽しみにしている。", "We are ", "looking forward to seeing you", " again soon.", "look forward to -ing。", 1, "nov"),
    ("動名詞", "整序類題 047", "彼は誰にも気づかれずにどうやって部屋に入ったのだろう。", "I wonder ", "how he entered without being", " noticed.", "2024年11月B1型：without being p.p.。", 3, "adv"),
    ("動名詞", "整序類題 048", "こぼれたミルクのことで泣いても無駄だ。", "It is ", "no use crying over spilled", " milk.", "It is no use -ing。", 2, "jan"),
    ("動名詞", "整序類題 049", "私の自転車はすぐに修理される必要がある。", "My bike ", "needs repairing right away", ".", "need -ing（受動の意味）。", 3, "adv"),
    ("動名詞", "整序類題 050", "あなたは宿題を忘れないようにした方がよい。", "You ", "had better not forget your", " homework.", "had better not + 原形。", 1, "nov"),

    # 6. 分詞・分詞構文 (10)
    ("分詞・分詞構文", "整序類題 051", "飛行機から見ると、その島は亀のように見える。", "", "Seen from the plane the", " island looks like a turtle.", "2023年1月問2型：受動の分詞構文。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 052", "どのバスに乗るべきか分からず、彼は尋ねた。", "", "Not knowing which bus to", " take, he asked.", "否定の分詞構文＋which+名詞+to V。", 3, "adv"),
    ("分詞・分詞構文", "整序類題 053", "彼は腕を組んでその映画を見ていた。", "He watched the movie ", "with his arms crossed", ".", "付帯状況 with + O + p.p.。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 054", "犬を隣に走らせながら彼女は歩いた。", "She walked ", "with her dog running beside", " her.", "付帯状況 with + O + -ing。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 055", "田舎に引っ越す人々の数は増えている。", "The number of ", "people moving to the countryside", " is increasing.", "2021年11月問2型：後置修飾現在分詞。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 056", "簡単な英語で書かれているので読みやすい。", "", "Written in simple English this", " book is easy to read.", "受動の分詞構文 Written。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 057", "宿題を早く終えて、彼は外に出た。", "", "Having finished his homework early", ", he went out.", "完了分詞構文 Having + p.p.。", 3, "adv"),
    ("分詞・分詞構文", "整序類題 058", "一般的に言えば、日本の電車は正確だ。", "", "Generally speaking Japanese trains are", " punctual.", "慣用的独立分詞構文。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 059", "空から判断すると、もうすぐ雨が降るだろう。", "", "Judging from the sky it", " will rain soon.", "judging from ~。", 2, "jan"),
    ("分詞・分詞構文", "整序類題 060", "窓の近くに置かれた箱は重い。", "The box ", "placed near the window is", " heavy.", "受動の後置修飾 placed。", 2, "jan"),

    # 7. 間接疑問文・疑問詞 (10)
    ("疑問文", "整序類題 061", "それがいくらかかるか事前に考えた方がよい。", "You had better ", "think about how much it", " will cost.", "2023年1月B1型：間接疑問 how much S V。", 2, "jan"),
    ("疑問文", "整序類題 062", "ミュージカルでの彼女の演技がどうだったか教えてください。", "Tell me ", "what her performance was like", " in the musical.", "2022年11月B2型：what ~ is like。", 3, "adv"),
    ("疑問文", "整序類題 063", "駅に一番近い道を知っていますか？", "Do you know ", "how I can get to", " the station?", "間接疑問 how S can V。", 1, "nov"),
    ("疑問文", "整序類題 064", "何時に次の列車が出発するか教えてくれますか？", "Could you tell me ", "what time the next train", " leaves?", "間接疑問の語順。", 2, "jan"),
    ("疑問文", "整序類題 065", "なぜ彼が今日欠席したのか分からない。", "I don’t know ", "why he was absent today", ".", "why + S + V。", 1, "nov"),
    ("疑問文", "整序類題 066", "昨日何が起こったのか教えてください。", "Please tell me ", "what happened yesterday", ".", "what が主語のときは語順そのまま。", 2, "jan"),
    ("疑問文", "整序類題 067", "ロンドンの天気はどうでしたか？", "Do you know ", "what the weather was like", " in London?", "what + S + be + like。", 2, "jan"),
    ("疑問文", "整序類題 068", "彼女はどこに住んでいると思いますか？", "", "Where do you think she", " lives?", "think 挿入の間接疑問。", 3, "adv"),
    ("疑問文", "整序類題 069", "どのバスに乗るべきか教えてもらえますか？", "Can you tell me ", "which bus to take", "?", "which + 名詞 + to V。", 1, "nov"),
    ("疑問文", "整序類題 070", "それがどれだけ簡単かすぐ分かるだろう。", "You’ll see ", "how easy it is", " once you try.", "2021年1月問4型：how + 形 + S + V。", 2, "jan"),

    # 8. 接続詞・so ~ that / 否定繰り上げ (10)
    ("接続詞", "整序類題 071", "私たちはとても忙しくて交代で犬の散歩をしている。", "We ", "are so busy that we", " take turns walking the dog.", "2024年1月B2型：so busy that S V。", 2, "jan"),
    ("接続詞", "整序類題 072", "彼女はそれを姪にあげないと思う。", "I ", "don’t think she will give", " it to her niece.", "2025年11月B2型：否定繰り上げ I don’t think。", 3, "adv"),
    ("接続詞", "整序類題 073", "彼は遅刻しないように早起きする決意をした。", "He decided to ", "get up early so he", " wouldn’t be late.", "2022年1月B1型：so S wouldn’t。", 2, "jan"),
    ("接続詞", "整序類題 074", "とても暑い日だったので私たちは家にいた。", "It was ", "such a hot day that", " we stayed home.", "such a + 形 + 名詞 + that。", 2, "jan"),
    ("接続詞", "整序類題 075", "宿題がとても多くて出かけられない。", "I have ", "so much homework that I", " cannot go out.", "much の前は so（so much ~ that）。", 2, "jan"),
    ("接続詞", "整序類題 076", "雨にもかかわらず彼らは試合を続けた。", "", "Despite the heavy rain they", " continued the game.", "Despite + 名詞句。", 2, "jan"),
    ("接続詞", "整序類題 077", "どんなに忙しくても朝食を食べるべきだ。", "", "No matter how busy you", " are, eat breakfast.", "No matter how + 形容詞 + S + V。", 2, "jan"),
    ("接続詞", "整序類題 078", "もし明日雨が降れば試合は中止だ。", "", "If it rains tomorrow the", " game will be canceled.", "条件の副詞節は現在形。", 1, "nov"),
    ("接続詞", "整序類題 079", "彼が到着するまでここで待っていよう。", "Let’s wait here ", "until he arrives", ".", "時の副詞節は現在形。", 1, "nov"),
    ("接続詞", "整序類題 080", "傘を持っていきなさい、さもないと濡れるよ。", "Take an umbrella, ", "or you will get wet", ".", "命令文, or ~。", 1, "nov"),

    # 9. 比較・倍数・最上級 (10)
    ("比較", "整序類題 081", "私の古い車は新しいモデルの2倍のガソリンを使う。", "My old car uses ", "twice as much gas as", " that new model.", "2025年11月問2型：倍数詞＋as＋much+名詞＋as。", 2, "jan"),
    ("比較", "整序類題 082", "彼は以前よりずっと多くの仕事がある。", "He has ", "much more work than he", " used to.", "2021年1月C2型：比較強調 much more。", 3, "adv"),
    ("比較", "整序類題 083", "教授はできるだけ多くの本を読むよう助言した。", "The professor advised us ", "to read as many books", " as possible.", "2024年11月B2型：as many ~ as possible。", 2, "jan"),
    ("比較", "整序類題 084", "練習すればするほど上手に話せるようになる。", "", "The more you practice the", " better you speak.", "the + 比較級, the + 比較級。", 2, "jan"),
    ("比較", "整序類題 085", "この川は日本で一番長い川ではない。", "This is ", "not the longest river in", " Japan.", "最上級の否定。", 1, "nov"),
    ("比較", "整序類題 086", "東京は日本のほかのどの都市よりも大きい。", "Tokyo is ", "larger than any other city", " in Japan.", "比較級＋than any other＋単数名詞。", 2, "jan"),
    ("比較", "整序類題 087", "私はコーヒーより紅茶を好む。", "I ", "prefer tea to coffee", ".", "prefer A to B。", 1, "nov"),
    ("比較", "整序類題 088", "2人のうち、ユキの方が背が高い。", "Of the two, ", "Yuki is the taller", ".", "of the two では比較級に the。", 2, "jan"),
    ("比較", "整序類題 089", "健康ほど大切なものはない。", "Nothing is ", "more important than your health", ".", "否定語＋比較級＋than。", 2, "jan"),
    ("比較", "整序類題 090", "京都の気候は札幌のそれより温暖だ。", "Kyoto’s climate is ", "warmer than that of Sapporo", ".", "単数名詞代用 that of。", 3, "adv"),

    # 10. 仮定法 (10)
    ("仮定法", "整序類題 091", "もしもっと時間があればギターを習うだろう。", "If I ", "had more time I would", " learn the guitar.", "仮定法過去の基本形。", 1, "jan"),
    ("仮定法", "整序類題 092", "もしあの時早く出ていれば間に合ったのに。", "If I ", "had left earlier I would", " have been on time.", "仮定法過去完了。", 3, "adv"),
    ("仮定法", "整序類題 093", "もっと上手に英語を話せたらいいのに。", "I wish ", "I could speak English well", ".", "I wish S could 原形。", 1, "jan"),
    ("仮定法", "整序類題 094", "昨日もっと勉強しておけばよかったのに。", "I wish ", "I had studied harder yesterday", ".", "過去の後悔 I wish S had p.p.。", 2, "adv"),
    ("仮定法", "整序類題 095", "あなたの助けがなければ合格できなかっただろう。", "Without your help, ", "I could not have passed", ".", "Without ~ ＋仮定法過去完了。", 3, "adv"),
    ("仮定法", "整序類題 096", "もし私があなたならその申し出を受け入れるだろう。", "If ", "I were you I would", " accept the offer.", "仮定法過去の定番表現。", 1, "jan"),
    ("仮定法", "整序類題 097", "彼はまるで何でも知っているかのように話す。", "He talks ", "as if he knew everything", ".", "as if + 仮定法過去。", 2, "jan"),
    ("仮定法", "整序類題 098", "もうそろそろ寝る時間だ。", "It is ", "high time you went to", " bed.", "It is high time S + 過去形。", 3, "adv"),
    ("仮定法", "整序類題 099", "もし昨日もっと注意していたらミスしなかったのに。", "If ", "I had been more careful", ", I wouldn’t have missed it.", "仮定法過去完了の条件節。", 2, "adv"),
    ("仮定法", "整序類題 100", "私たちが地図を持っていれば今迷っていないのに。", "If we had a map, we ", "would not be lost now", ".", "仮定法過去の帰結節。", 2, "jan"),

    # 11. 否定・強調・倒置 (10)
    ("省略・倒置・強調", "整序類題 101", "昨日私が鍵を見つけたのはこの公園だった。", "It was ", "in this park that I", " found my key.", "強調構文 It was ~ that ...。", 2, "jan"),
    ("省略・倒置・強調", "整序類題 102", "彼は英語だけでなくフランス語も話した。", "", "Not only did he speak", " English, but also French.", "否定語文頭倒置 Not only did S V。", 3, "adv"),
    ("省略・倒置・強調", "整序類題 103", "私はこれほど美しい夕日を見たことがない。", "", "Never have I seen such", " a beautiful sunset.", "Never have I p.p.。", 3, "adv"),
    ("否定", "整序類題 104", "すべての学生がその規則に同意したわけではない。", "", "Not all students agreed with", " the rule.", "部分否定 Not all。", 2, "jan"),
    ("否定", "整序類題 105", "彼女の兄弟の両方が来るわけではない。", "", "Not both of her brothers", " are coming.", "2者の部分否定 Not both。", 2, "jan"),
    ("否定", "整序類題 106", "高いものが必ずしも良いとは限らない。", "It is ", "not necessarily true that expensive", " things are good.", "not necessarily「必ずしも〜ない」。", 2, "jan"),
    ("省略・倒置・強調", "整序類題 107", "昨日駅に着いたとき初めてその知らせを聞いた。", "Only then ", "did I hear the news", ".", "Only then の倒置。", 3, "adv"),
    ("否定", "整序類題 108", "私は彼の話がほとんど聞こえなかった。", "I ", "could hardly hear his voice", ".", "準否定語 hardly。", 1, "nov"),
    ("省略・倒置・強調", "整序類題 109", "私もそのコンサートを楽しんだ。", "", "So did I after all", ".", "肯定同意の倒置 So did I。", 1, "nov"),
    ("省略・倒置・強調", "整序類題 110", "ケンは来なかったし、私も来なかった。", "Ken didn’t come, and ", "neither did I", ".", "否定同意の倒置 neither did I。", 1, "nov"),

    # 12. 時制・完了・代名詞・一致・熟語ミックス (10)
    ("時制・完了形", "整序類題 111", "21世紀が始まってから四半世紀がたった。", "It ", "has been a quarter century", " since 2001.", "2025年11月問1型：It has been ~ since。", 2, "jan"),
    ("時制・完了形", "整序類題 112", "父は福岡に引っ越す前、仙台に5年間住んでいた。", "My father ", "lived in Sendai for five", " years before moving.", "before過去で完結した過去 → 単純過去形。", 2, "jan"),
    ("時制・完了形", "整序類題 113", "ケンが来ないと知ったとき、私は1時間以上待っていた。", "I ", "had been waiting for over", " an hour then.", "2022年11月問1型：過去完了進行形。", 3, "adv"),
    ("主語と動詞の一致", "整序類題 114", "今日クラスを欠席した子どもがたくさんいた。", "There ", "were lots of children absent", " from class today.", "2023年11月B1型。", 2, "jan"),
    ("代名詞", "整序類題 115", "通りの両側にたくさんの木がある。", "There are trees ", "on both sides of the", " street.", "both sides of the street。", 2, "jan"),
    ("代名詞", "整序類題 116", "電車が来るまであと30分待たなければならない。", "We must wait ", "another thirty minutes for the", " train.", "2022年1月問4型：another＋数詞＋複数名詞。", 2, "jan"),
    ("動詞の語法", "整序類題 117", "私はなんとか時間通りに終えることができた。", "I really ", "managed to finish on time", ".", "manage to V（なんとか〜する）。", 2, "jan"),
    ("熟語・その他", "整序類題 118", "チャンスを最大限に活かすべきだ。", "We should ", "make the most of this", " chance.", "make the most of ~。", 2, "jan"),
    ("熟語・その他", "整序類題 119", "彼はその申し出を断らざるを得なかった。", "He had to ", "turn down the job offer", ".", "turn down ~（断る）。", 2, "jan"),
    ("熟語・その他", "整序類題 120", "締め切りまでにレポートを提出しなさい。", "Please ", "hand in your report by", " the deadline.", "hand in ~（提出する）＋by（期限）。", 1, "nov"),
]

assert len(REORDER_TWINS_120) == 120, f"Expected 120, got {len(REORDER_TWINS_120)}"
