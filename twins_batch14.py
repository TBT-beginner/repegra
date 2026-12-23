# -*- coding: utf-8 -*-
"""Batch 14: 15 discourse markers, adverbs, prepositions, pronoun/clause checks x 4 = 60 Qs."""

BATCH_14_TWINS = [
    # 1. 接続副詞（However / Therefore / Moreover / Otherwise） (4)
    ("接続詞", "In.269 類題1", "Wear a warm coat; (　　), you will catch a cold.", ["however", "moreover", "otherwise", "therefore"], 2, "otherwise「さもなければ」。", 2, "jan"),
    ("接続詞", "In.269 類題2", "It rained all week; (　　), the river overflowed.", ["however", "moreover", "otherwise", "therefore"], 3, "因果関係「したがって」＝therefore。", 2, "jan"),
    ("接続詞", "In.269 類題3", "The hotel is cheap; (　　), it’s right next to the station.", ["however", "moreover", "otherwise", "instead"], 1, "追加「さらにその上」＝moreover。", 2, "jan"),
    ("接続詞", "In.269 類題4", "He tried very hard; (　　), he didn’t win the race.", ["however", "moreover", "therefore", "thus"], 0, "逆接「しかしながら」＝however。", 1, "nov"),

    # 2. 頻出つなぎ表現（In fact / After all / On the other hand / As a result） (4)
    ("熟語・その他", "In.988 類題1", "Many factories closed; as a (　　), fewer people live there.", ["fact", "hand", "matter", "result"], 3, "as a result「その結果」。", 1, "nov"),
    ("熟語・その他", "In.988 類題2", "He looks shy, but in (　　), he loves giving speeches.", ["fact", "hand", "result", "short"], 0, "in fact「実際は」。", 1, "nov"),
    ("熟語・その他", "In.988 類題3", "Cities are convenient; on the other (　　), they are noisy.", ["fact", "hand", "result", "side"], 1, "on the other hand「一方で」。", 1, "nov"),
    ("熟語・その他", "In.988 類題4", "Don’t worry too much; (　　) all, it’s just your first try.", ["above", "after", "at", "in"], 1, "after all「結局のところ／なんといっても」。", 2, "jan"),

    # 3. 副詞（even / still / yet / already） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.840 類題1", "(　　) a child can understand that simple rule.", ["Already", "Even", "Still", "Yet"], 1, "強調「〜でさえ」＝even。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.840 類題2", "Is it (　　) raining outside?", ["already", "ever", "still", "yet"], 2, "継続「まだ〜している」＝still。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.840 類題3", "The train hasn’t arrived (　　).", ["already", "even", "still", "yet"], 3, "否定文の文末「まだ〜ない」＝yet。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.840 類題4", "She had (　　) left when I got to her house.", ["already", "still", "yet", "ever"], 0, "肯定文の完了「すでに」＝already。", 1, "nov"),

    # 4. almost / nearly / mostly / hardly (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.845 類題1", "The audience was (　　) high school students.", ["almost", "hardly", "mostly", "nearly"], 2, "mostly「主に／大部分が」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.845 類題2", "It’s (　　) midnight. Let’s go to sleep.", ["almost", "hardly", "mostly", "rarely"], 0, "almost / nearly「もうすぐ／ほとんど」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.845 類題3", "I can (　　) keep my eyes open after that long flight.", ["almost", "hardly", "mostly", "nearly"], 1, "hardly「ほとんど〜ない」（否定）。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.845 類題4", "Almost (　　) my friends live near this station.", ["all", "every", "of", "all of"], 3, "Almost all of ~（almost of は不可！）。", 2, "jan"),

    # 5. too / either / neither / so (4)
    ("接続詞", "In.238 類題1", "I don’t like bitter coffee, and my sister doesn’t (　　).", ["either", "neither", "so", "too"], 0, "否定文の文末「〜もまたない」＝either。", 1, "nov"),
    ("接続詞", "In.238 類題2", "Ken speaks Spanish, and (　　) does his brother.", ["either", "neither", "so", "too"], 2, "肯定文への同意倒置：so + do/does + S。", 1, "nov"),
    ("接続詞", "In.238 類題3", "I can’t swim well, and (　　) can Yuta.", ["either", "neither", "so", "too"], 1, "否定文への同意倒置：neither + 助動詞 + S。", 1, "nov"),
    ("接続詞", "In.238 類題4", "“She is from Sapporo.” “I am, (　　).”", ["either", "neither", "so", "too"], 3, "肯定文の文末「私もです」＝too。", 1, "nov"),

    # 6. very / much / so / such (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.850 類題1", "I’m (　　) interested in Japanese history.", ["many", "much", "too", "very"], 3, "形容詞化した分詞 interested は very で修飾。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.850 類題2", "She was (　　) surprised by the sudden announcement.", ["many", "much", "so", "such"], 2, "so surprised（so＋形容詞／過去分詞）。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.850 類題3", "We had (　　) great fun at the amusement park!", ["many", "much", "so", "such"], 3, "不可算名詞 fun の前 → such great fun。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.850 類題4", "This dictionary is (　　) more useful than that one.", ["many", "much", "so", "very"], 1, "比較級 more useful を強調＝much（very 不可）。", 1, "nov"),

    # 7. ago / before / since / later (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.735 類題1", "Two weeks (　　), he sent me a postcard from Paris.", ["ago", "before", "later", "since"], 2, "時間＋later「（過去の時点から）〜後に」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.735 類題2", "The movie started ten minutes (　　).", ["ago", "before", "later", "since"], 0, "現在を基準にした過去「〜前に」＝ago。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.735 類題3", "I had met her once (　　) that day.", ["ago", "before", "later", "since"], 1, "過去のある時点より前「〜より前に」＝before。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.735 類題4", "He has lived here (　　) 2019.", ["ago", "before", "for", "since"], 3, "現在完了＋過去の起点年＝since 2019。", 1, "nov"),

    # 8. about / on / over / concerning (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.760 類題1", "Professor Lee gave a lecture (　　) climate change.", ["at", "for", "in", "on"], 3, "専門的・学術的テーマ「〜についての講義」＝on。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.760 類題2", "They argued (　　) who should pay the bill.", ["at", "for", "over", "to"], 2, "argue over ~「〜をめぐって口論する」。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.760 類題3", "I received an email (　　) the upcoming school trip.", ["among", "concerning", "during", "through"], 1, "concerning ~「〜に関して」（＝regarding / about）。", 3, "adv"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.760 類題4", "We talked (　　) our weekend plans over lunch.", ["about", "at", "for", "to"], 0, "talk about ~「〜について話す」。", 1, "nov"),

    # 9. There / It 構文 (4)
    ("代名詞", "In.338 類題1", "(　　) used to be a pond behind this school.", ["It", "That", "There", "This"], 2, "「かつて〜があった」＝There used to be。", 2, "jan"),
    ("代名詞", "In.338 類題2", "(　　) takes about 40 minutes to get there by train.", ["It", "That", "There", "This"], 0, "It takes 時間 to V。", 1, "nov"),
    ("代名詞", "In.338 類題3", "(　　) is about five kilometers from my house to the beach.", ["It", "That", "There", "This"], 0, "距離・天候・時間を表す非人称の It。", 1, "nov"),
    ("代名詞", "In.338 類題4", "There (　　) to be a mistake in this calculation.", ["appear", "appears", "are", "is appear"], 1, "There appears to be + 単数名詞（mistake）→ appears。", 3, "adv"),

    # 10. as ~ as 慣用表現 (4)
    ("比較", "In.285 類題1", "You should eat (　　) many vegetables as possible.", ["as", "more", "so", "very"], 0, "as many ~ as possible「できるだけ多くの」。", 1, "nov"),
    ("比較", "In.285 類題2", "This smartphone is almost as (　　) as a tablet.", ["large", "larger", "largest", "more large"], 0, "as + 原級 + as。", 1, "nov"),
    ("比較", "In.285 類題3", "I’ll send the file as (　　) as I finish editing it.", ["far", "long", "much", "soon"], 3, "as soon as「〜するとすぐに」。", 1, "nov"),
    ("比較", "In.285 類題4", "He is not (　　) much a leader as a careful planner.", ["as", "more", "so", "very"], 2, "not so much A as B「AというよりむしろB」。", 3, "adv"),

    # 11. 関係詞の実践ミックス (4)
    ("関係詞", "In.219 類題1", "I’ll never forget the place (　　) we saw the sunrise.", ["what", "when", "where", "which"], 2, "場所の先行詞＋完全文 → where。", 1, "nov"),
    ("関係詞", "In.219 類題2", "Is this the cake (　　) your mother baked?", ["what", "when", "where", "which"], 3, "baked の目的語が欠けている → which。", 1, "nov"),
    ("関係詞", "In.219 類題3", "That’s (　　) I wanted to tell you all along.", ["that", "what", "which", "who"], 1, "先行詞なし＋tell の目的語なし → what。", 2, "jan"),
    ("関係詞", "In.219 類題4", "My friend Ken, (　　) sister lives in NY, speaks great English.", ["which", "who", "whom", "whose"], 3, "非制限用法の所有格 , whose。", 3, "adv"),

    # 12. 動名詞・不定詞の実践ミックス (4)
    ("不定詞", "In.136 類題1", "It’s too dark (　　) anything without a flashlight.", ["see", "seeing", "to see", "saw"], 2, "too + 形容詞 + to V。", 1, "nov"),
    ("動名詞", "In.136 類題2", "Would you mind (　　) down the air conditioner?", ["turn", "turned", "turning", "to turn"], 2, "mind -ing。", 1, "nov"),
    ("動名詞", "In.136 類題3", "I’m looking forward to (　　) our school festival.", ["enjoy", "enjoyed", "enjoying", "to enjoy"], 2, "look forward to -ing。", 1, "nov"),
    ("不定詞", "In.136 類題4", "He seems (　　) quite satisfied with the result.", ["be", "being", "to be", "been"], 2, "seem to be + 形容詞。", 1, "nov"),

    # 13. 助動詞・仮定法の実践ミックス (4)
    ("仮定法", "In.098 類題1", "If I had studied harder, I (　　) a higher score.", ["get", "got", "would get", "would have gotten"], 3, "仮定法過去完了：would have + p.p.。", 2, "adv"),
    ("助動詞", "In.098 類題2", "She (　　) have taken the wrong bus; she’s very late.", ["can’t", "must", "needn’t", "would"], 1, "過去の強い推量 must have p.p.。", 2, "jan"),
    ("仮定法", "In.098 類題3", "I wish I (　　) speak Korean when I visit Seoul.", ["can", "could", "will", "would have"], 1, "I wish + 助動詞過去形 could。", 1, "jan"),
    ("助動詞", "In.098 類題4", "You had better (　　) forget your student ID tomorrow.", ["don’t", "not", "not to", "to not"], 1, "had better not + 原形。", 1, "nov"),

    # 14. 主語と動詞の一致（相関表現） (4)
    ("主語と動詞の一致", "In.388 類題1", "Either you or Ken (　　) to lock the classroom door.", ["have", "has", "are", "were"], 1, "Either A or B の動詞は近い方 B（Ken）に一致 → has。", 2, "jan"),
    ("主語と動詞の一致", "In.388 類題2", "Neither my parents nor I (　　) ready to leave yet.", ["am", "are", "is", "were"], 0, "Neither A nor B の動詞は近い方 B（I）に一致 → am。", 3, "adv"),
    ("主語と動詞の一致", "In.388 類題3", "Both the coach and the players (　　) proud of the win.", ["am", "are", "is", "was"], 1, "Both A and B は常に複数扱い → are。", 1, "nov"),
    ("主語と動詞の一致", "In.388 類題4", "Half of the apples (　　) already spoiled.", ["are", "is", "was", "has"], 0, "Half of 複数名詞（apples）は複数扱い → are。", 2, "jan"),

    # 15. 前置詞のコロケーション（in / on / at / by） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.772 類題1", "Please pay attention (　　) the safety instructions.", ["at", "for", "on", "to"], 3, "pay attention to ~「〜に注意を払う」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.772 類題2", "He arrived just (　　) time to catch the last ferry.", ["at", "by", "in", "on"], 2, "in time「間に合って」（on time は「時間通りに」）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.772 類題3", "The meeting started right (　　) time at 9:00 a.m.", ["at", "by", "in", "on"], 3, "on time「時間通りに（定刻に）」。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.772 類題4", "The old castle stands (　　) the top of the steep hill.", ["at", "by", "in", "on"], 0, "at the top of ~「〜の頂上に」。", 1, "nov"),
]

assert len(BATCH_14_TWINS) == 60, f"Expected 60, got {len(BATCH_14_TWINS)}"
