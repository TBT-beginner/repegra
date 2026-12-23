# -*- coding: utf-8 -*-
"""Batch 19: 15 distinct core patterns x 4 fresh twin questions = 60 Qs."""

BATCH_19_TWINS = [
    # 1. 時制（進行形・完了・過去の一点） (4)
    ("時制・完了形", "In.023 類題1", "Listen! Someone (　　) at the front door.", ["knocks", "is knocking", "has knocked", "knocked"], 1, "Listen! の合図＝今進行中 → is knocking。", 1, "nov"),
    ("時制・完了形", "In.023 類題2", "My grandfather (　　) in this village all his life.", ["lives", "lived", "has lived", "is living"], 2, "過去から現在までの継続（all his life）→ 現在完了 has lived。", 2, "jan"),
    ("時制・完了形", "In.023 類題3", "I (　　) my grandmother in Sendai last weekend.", ["visit", "visited", "have visited", "had visited"], 1, "last weekend（明確な過去）→ 単純過去形 visited。", 1, "nov"),
    ("時制・完了形", "In.023 類題4", "We (　　) lunch by the time Ken arrived.", ["finish", "finished", "have finished", "had finished"], 3, "arrived（過去）より前の完了 → 過去完了 had finished。", 2, "jan"),

    # 2. 受動態（助動詞・群動詞・進行） (4)
    ("受動態", "In.043 類題1", "This form must be (　　) in black ink.", ["fill", "filled", "filling", "to fill"], 1, "助動詞＋受動態 must be filled。", 1, "nov"),
    ("受動態", "In.043 類題2", "The stray cat was taken care (　　) by our neighbor.", ["at", "for", "of", "with"], 2, "群動詞 take care of の受動態。", 2, "jan"),
    ("受動態", "In.043 類題3", "A new hospital is (　　) built near the park.", ["be", "been", "being", "to be"], 2, "進行形の受動態 is being built。", 2, "jan"),
    ("受動態", "In.043 類題4", "Everyone was (　　) by his courage.", ["inspire", "inspired", "inspiring", "to inspire"], 1, "人は「感動・鼓舞させられる」側 → inspired。", 2, "jan"),

    # 3. 助動詞（推定・許可・習慣） (4)
    ("助動詞", "In.065 類題1", "She (　　) be busy; she didn’t reply to any messages today.", ["can’t", "must", "needn’t", "shouldn’t"], 1, "根拠に基づく推量「〜に違いない」＝must。", 1, "nov"),
    ("助動詞", "In.065 類題2", "Could I (　　) your phone for a quick call?", ["borrow", "borrowed", "borrowing", "to borrow"], 0, "Could I + 動詞の原形。", 1, "nov"),
    ("助動詞", "In.065 類題3", "My brother used to (　　) soccer every day after school.", ["play", "played", "playing", "plays"], 0, "used to + 原形。", 1, "nov"),
    ("助動詞", "In.065 類題4", "You (　　) better check the train times before leaving.", ["had", "have", "should", "would"], 0, "had better + 原形。", 1, "nov"),

    # 4. 仮定法（もし〜なら／〜だったら） (4)
    ("仮定法", "In.096 類題1", "If I (　　) a million yen, I would buy a new camera.", ["had", "have", "will have", "would have"], 0, "仮定法過去：If I had ...。", 1, "jan"),
    ("仮定法", "In.096 類題2", "If he (　　) left earlier, he wouldn’t have missed the bus.", ["has", "had", "was", "would"], 1, "仮定法過去完了：If he had left ...。", 2, "adv"),
    ("仮定法", "In.096 類題3", "I wish I (　　) more time to visit Kyoto.", ["had", "have", "will have", "would have"], 0, "現在の願望 I wish I had ...。", 1, "jan"),
    ("仮定法", "In.096 類題4", "She smiled as if nothing (　　) wrong.", ["is", "was been", "were", "will be"], 2, "as if + 仮定法過去 were。", 2, "jan"),

    # 5. 不定詞（形容詞用法・名詞用法） (4)
    ("不定詞", "In.116 類題1", "I have a lot of homework (　　) tonight.", ["do", "doing", "to do", "done"], 2, "不定詞の形容詞的用法「今夜すべき宿題」。", 1, "nov"),
    ("不定詞", "In.116 類題2", "Her dream is (　　) a veterinarian.", ["become", "became", "to become", "becoming to"], 2, "補語になる名詞的用法 to become。", 1, "nov"),
    ("不定詞", "In.116 類題3", "He decided (　　) the evening flight.", ["take", "taking", "to take", "took"], 2, "decide は不定詞のみ目的語にとる。", 1, "nov"),
    ("不定詞", "In.116 類題4", "I need a quiet chair (　　) on while reading.", ["sit", "sitting", "to sit", "sat"], 2, "chair to sit on（前置詞 on あり）。", 2, "jan"),

    # 6. 動名詞（目的語・前置詞の後ろ） (4)
    ("動名詞", "In.142 類題1", "We really enjoyed (　　) in the clear river.", ["swim", "swimming", "swam", "to swim"], 1, "enjoy は動名詞のみ目的語にとる。", 1, "nov"),
    ("動名詞", "In.142 類題2", "He is proud of (　　) the marathon.", ["finish", "finished", "finishing", "to finish"], 2, "前置詞 of の後ろは動名詞 finishing。", 1, "nov"),
    ("動名詞", "In.142 類題3", "Thank you for (　　) so quickly.", ["reply", "replied", "replying", "to reply"], 2, "前置詞 for の後ろは動名詞 replying。", 1, "nov"),
    ("動名詞", "In.142 類題4", "I keep (　　) my password on that website.", ["forget", "forgetting", "forgot", "to forget"], 1, "keep -ing「〜し続ける」。", 1, "nov"),

    # 7. 分詞・知覚・使役 (4)
    ("分詞・分詞構文", "In.176 類題1", "I heard someone (　　) the piano upstairs.", ["play", "played", "to play", "plays"], 0, "知覚動詞 hear + O + 原形（または -ing）。", 1, "nov"),
    ("分詞・分詞構文", "In.176 類題2", "She had her nails (　　) before the wedding.", ["paint", "painted", "painting", "to paint"], 1, "have + モノ + p.p.。", 2, "jan"),
    ("分詞・分詞構文", "In.176 類題3", "The movie was really (　　); I almost fell asleep.", ["bore", "bored", "boring", "bores"], 2, "映画は人を「退屈させる」側 → boring。", 1, "nov"),
    ("分詞・分詞構文", "In.176 類題4", "(　　) from the hill, the bay looks huge.", ["See", "Seeing", "Seen", "To see"], 2, "受動の分詞構文 Seen from ~。", 2, "jan"),

    # 8. 関係詞（基本〜応用） (4)
    ("関係詞", "In.203 類題1", "The woman (　　) called you is waiting outside.", ["what", "which", "who", "whose"], 2, "先行詞が人（The woman）で主格の関係代名詞 → who。", 1, "nov"),
    ("関係詞", "In.203 類題2", "This is the restaurant (　　) we had ramen last week.", ["that", "what", "where", "which"], 2, "場所＋完全文 → where。", 1, "nov"),
    ("関係詞", "In.203 類題3", "He showed me (　　) he drew in art class.", ["that", "what", "which", "who"], 1, "先行詞なし＋drew の目的語なし → what。", 2, "jan"),
    ("関係詞", "In.203 類題4", "I visited Kyoto, (　　) is famous for its temples.", ["that", "what", "which", "who"], 2, "カンマあり＋モノ → , which。", 1, "nov"),

    # 9. 接続詞（基本〜応用） (4)
    ("接続詞", "In.255 類題1", "I’ll call you (　　) I arrive at the airport.", ["because", "despite", "during", "when"], 3, "時の副詞節 when（現在形）。", 1, "nov"),
    ("接続詞", "In.255 類題2", "(　　) the bad weather, we enjoyed the trip.", ["Although", "Because", "Despite", "Unless"], 2, "後ろが名詞句 → Despite。", 2, "jan"),
    ("接続詞", "In.255 類題3", "Bring an umbrella (　　) it starts to rain.", ["in case", "despite", "during", "while"], 0, "in case S+V「〜するといけないので」。", 2, "jan"),
    ("接続詞", "In.255 類題4", "You’ll miss the bus (　　) you hurry.", ["if", "since", "unless", "when"], 2, "unless「〜しない限り」。", 1, "nov"),

    # 10. 比較（基本〜応用） (4)
    ("比較", "In.305 類題1", "This exercise is (　　) easier than the last one.", ["many", "more", "much", "very"], 2, "比較級強調＝much。", 1, "nov"),
    ("比較", "In.305 類題2", "Ken is as (　　) as his father now.", ["tall", "taller", "tallest", "more tall"], 0, "as + 原級 + as。", 1, "nov"),
    ("比較", "In.305 類題3", "Tokyo is the (　　) city in Japan.", ["large", "larger", "largest", "most large"], 2, "最上級 the largest。", 1, "nov"),
    ("比較", "In.305 類題4", "She speaks English better (　　) anyone else in her class.", ["as", "from", "than", "to"], 2, "比較級 better に呼応する接続詞 → than（他の誰よりも上手に）。", 1, "nov"),

    # 11. 動詞の語法（前置詞セット） (4)
    ("動詞の語法", "In.630 類題1", "We must prepare (　　) the winter exam.", ["at", "for", "of", "with"], 1, "prepare for ~「〜に備える」。", 1, "nov"),
    ("動詞の語法", "In.630 類題2", "He apologized (　　) being late to the meeting.", ["at", "for", "of", "to"], 1, "apologize for ~。", 1, "nov"),
    ("動詞の語法", "In.630 類題3", "Please concentrate (　　) your own work.", ["at", "for", "in", "on"], 3, "concentrate on ~「〜に集中する」。", 1, "nov"),
    ("動詞の語法", "In.630 類題4", "She participated (　　) the speech contest.", ["at", "for", "in", "on"], 2, "participate in ~「〜に参加する」。", 2, "jan"),

    # 12. 否定・部分否定 (4)
    ("否定", "In.408 類題1", "I don’t think (　　) will rain tonight.", ["it", "that", "there", "this"], 0, "天候の it＋I don’t think（否定繰り上げ）。", 1, "nov"),
    ("否定", "In.408 類題2", "Not (　　) of us agreed with the plan.", ["all", "any", "either", "no"], 0, "部分否定：Not all of us。", 2, "jan"),
    ("否定", "In.408 類題3", "We have (　　) time to waste; hurry up!", ["a few", "a little", "few", "no"], 3, "no time「時間がない」。", 1, "nov"),
    ("否定", "In.408 類題4", "He (　　) ever gets angry with his students.", ["always", "nearly", "seldom", "usually"], 2, "seldom ever「めったに〜ない」。", 2, "jan"),

    # 13. 前置詞（時間・場所） (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.774 類題1", "My birthday is (　　) October 15th.", ["at", "in", "on", "to"], 2, "特定の日付の前＝on。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.774 類題2", "The store opens (　　) 10 a.m. every day.", ["at", "in", "on", "to"], 0, "特定の時刻（10 a.m.）の前には前置詞 at を使う。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.774 類題3", "We usually go skiing (　　) winter.", ["at", "in", "on", "to"], 1, "季節・月・年の前＝in。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.774 類題4", "The cat jumped (　　) the box to hide.", ["among", "between", "into", "through"], 2, "中へ入る動き＝into。", 1, "nov"),

    # 14. 冠詞・数量・名詞 (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.708 類題1", "Can I have a (　　) of water, please?", ["glass", "pair", "piece", "slice"], 0, "水1杯＝a glass of water。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.708 類題2", "He plays (　　) soccer after school every day.", ["a", "an", "the", "（無冠詞）"], 3, "スポーツ名の前は無冠詞。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.708 類題3", "We bought a (　　) of bread from the bakery.", ["cup", "loaf", "pair", "sheet"], 1, "パン1斤＝a loaf of bread。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.708 類題4", "There is a lot of (　　) on the desk.", ["book", "paper", "pencil", "students"], 1, "a lot of + 不可算名詞 paper（紙）。", 2, "jan"),

    # 15. 熟語（頻出フレーズ総仕上げ） (4)
    ("熟語・その他", "In.997 類題1", "First of (　　), let’s review yesterday’s vocabulary.", ["all", "both", "one", "time"], 0, "First of all「まず最初に」。", 1, "nov"),
    ("熟語・その他", "In.997 類題2", "By the (　　), have you seen my glasses?", ["end", "time", "turn", "way"], 3, "By the way「ところで」。", 1, "nov"),
    ("熟語・その他", "In.997 類題3", "Thank you (　　) advance for your quick help.", ["at", "by", "for", "in"], 3, "in advance「前もって／あらかじめ」。", 2, "jan"),
    ("熟語・その他", "In.997 類題4", "We walked slowly side (　　) side.", ["at", "by", "in", "on"], 1, "side by side「並んで」。", 2, "jan"),
]

assert len(BATCH_19_TWINS) == 60, f"Expected 60, got {len(BATCH_19_TWINS)}"
