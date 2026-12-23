# -*- coding: utf-8 -*-
"""Batch 5: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers Sequence of tenses, Future forms, Advanced passive, Basic modals,
of/for with infinitives, Bare infinitives, Participle modifiers, what idioms,
Conjunction 'as', as soon/long/far as, Special 'it', Negation idioms,
Tag questions, Confusing prepositions, and A as B / result in-from."""

BATCH_5_TWINS = [
    # 1. 時制の一致・話法 (4)
    ("時制・完了形", "In.025 類題1", "The teacher taught us that water (　　) at 100 degrees Celsius.", ["boil", "boiled", "boils", "will boil"], 2, "不変の真理は主節が過去でも現在形（時制の一致の例外）。", 2, "jan"),
    ("時制・完了形", "In.025 類題2", "Ken told me that he (　　) to Kyoto the day before.", ["go", "goes", "had gone", "will go"], 2, "過去（told）よりさらに前の出来事 → 過去完了 had gone。", 2, "jan"),
    ("時制・完了形", "In.025 類題3", "She said that she (　　) call me the next morning.", ["can", "will", "would", "is going to"], 2, "時制の一致：will → would。", 1, "nov"),
    ("時制・完了形", "In.025 類題4", "My father reminded me that honesty (　　) the best policy.", ["are", "is", "was", "will be"], 1, "ことわざ・一般的真理は現在形 is。", 2, "jan"),

    # 2. 未来表現の識別 (4)
    ("時制・完了形", "In.011 類題1", "Hurry up! The train is about (　　).", ["leave", "leaving", "left", "to leave"], 3, "be about to 原形「今まさに〜しようとしている」。", 2, "jan"),
    ("時制・完了形", "In.011 類題2", "The plane to London (　　) at 9:30 tomorrow morning.", ["departs", "departed", "will be depart", "has departed"], 0, "時刻表・確定予定は現在形 departs でも表せる。", 2, "jan"),
    ("時制・完了形", "In.011 類題3", "Look at those dark clouds. It (　　) rain soon.", ["is going to", "is going", "shall", "would"], 0, "目の前の兆候から予測する未来 → be going to。", 1, "nov"),
    ("時制・完了形", "In.011 類題4", "By next March, I (　　) at this school for three years.", ["study", "studied", "will have studied", "am studying"], 2, "未来のある時点（By next March）までの継続 → 未来完了 will have p.p.。", 3, "adv"),

    # 3. 受動態の応用（be said to / be supposed to / get p.p.） (4)
    ("受動態", "In.042 類題1", "He is said (　　) a brilliant scientist in his youth.", ["be", "to be", "to have been", "being"], 2, "現在言われていること（is said）より前の過去（in his youth）→ 完了不定詞 to have been。", 3, "adv"),
    ("受動態", "In.042 類題2", "You are supposed (　　) your seatbelt in the car.", ["wear", "wearing", "wore", "to wear"], 3, "be supposed to 原形「〜することになっている／〜すべき」。", 2, "jan"),
    ("受動態", "In.042 類題3", "Be careful, or you will get (　　) on the icy road.", ["hurt", "hurting", "to hurt", "hurts"], 0, "get + p.p. で状態変化・被害の受動態（hurt は過去分詞も hurt）。", 2, "jan"),
    ("受動態", "In.042 類題4", "The trophy was given (　　) the winner of the speech contest.", ["at", "for", "of", "to"], 3, "第4文型 give 人 モノ の受動態でモノが主語 → to がつく。", 1, "nov"),

    # 4. 助動詞の基本（mustn't / don't have to / used to / ought to） (4)
    ("助動詞", "In.052 類題1", "You (　　) take photos inside the art museum. It’s against the rules.", ["don’t have to", "mustn’t", "needn’t", "wouldn’t"], 1, "規則による禁止「〜してはいけない」＝mustn’t。", 1, "nov"),
    ("助動詞", "In.052 類題2", "Tomorrow is a holiday, so we (　　) get up early.", ["cannot", "don’t have to", "mustn’t", "shouldn’t"], 1, "不必要「〜する必要はない」＝don’t have to（＝needn’t）。", 1, "nov"),
    ("助動詞", "In.052 類題3", "You (　　) apologize to her for being late.", ["had", "might to", "ought to", "should to"], 2, "ought to + 原形（＝should「〜すべきだ」）。", 2, "jan"),
    ("助動詞", "In.052 類題4", "When I was a child, I (　　) often go fishing with my grandpa.", ["am used to", "may", "ought", "would"], 3, "過去の不規則な習慣「よく〜したものだった」＝would（often と好相性）。", 2, "jan"),

    # 5. 不定詞の意味上の主語（for vs of） (4)
    ("不定詞", "In.105 類題1", "It is very kind (　　) you to help me carry these bags.", ["by", "for", "of", "to"], 2, "人の性質を表す形容詞（kind / nice / careless）＋of 人 to V。", 1, "nov"),
    ("不定詞", "In.105 類題2", "It is important (　　) students to review new words every day.", ["at", "for", "of", "with"], 1, "客観的判断の形容詞（important / easy / hard）＋for 人 to V。", 1, "nov"),
    ("不定詞", "In.105 類題3", "It was careless (　　) Ken to leave his wallet on the train.", ["by", "for", "of", "to"], 2, "careless は「人の性質」なので of Ken。", 2, "jan"),
    ("不定詞", "In.105 類題4", "This book is easy enough (　　) a beginner to read.", ["by", "for", "of", "to"], 1, "easy の後ろの意味上の主語 → for a beginner。", 1, "nov"),

    # 6. 原形不定詞・使役動詞（let / make / have / help） (4)
    ("不定詞", "In.128 類題1", "My parents didn’t let me (　　) out late on weekdays.", ["go", "going", "to go", "went"], 0, "許可の使役 let + O + 原形不定詞（to は不要）。", 1, "nov"),
    ("不定詞", "In.128 類題2", "Music always helps (　　) our stress after a long day.", ["reduce", "reduced", "reducing", "reduces"], 0, "2025年11月B1型：help + (to) + 原形不定詞。", 1, "nov"),
    ("不定詞", "In.128 類題3", "The funny movie made everyone in the room (　　).", ["laugh", "laughed", "laughing", "to laugh"], 0, "使役 make + O + 原形不定詞。", 1, "nov"),
    ("不定詞", "In.128 類題4", "Could you have the receptionist (　　) me a taxi?", ["call", "called", "calling", "to call"], 0, "人が動作主の使役 have + 人 + 原形不定詞。", 2, "jan"),

    # 7. 分詞の限定用法・後置修飾 (4)
    ("分詞・分詞構文", "In.165 類題1", "Look at the (　　) leaves floating on the river.", ["fall", "fallen", "falling", "to fall"], 1, "すでに落ちてしまった葉（完了・結果）＝fallen leaves。", 2, "jan"),
    ("分詞・分詞構文", "In.165 類題2", "The girl (　　) near the window is my cousin.", ["sit", "sat", "sitting", "to sit"], 2, "「窓の近くに座っている少女」能動の後置修飾 → sitting。", 1, "nov"),
    ("分詞・分詞構文", "In.165 類題3", "The emails (　　) by our team were answered quickly.", ["send", "sending", "sent", "to send"], 2, "「送られたメール」受動の後置修飾 → sent。", 1, "nov"),
    ("分詞・分詞構文", "In.165 類題4", "Don’t wake the (　　) baby in the next room.", ["sleep", "sleeping", "slept", "to sleep"], 1, "「眠っている最中の赤ちゃん」能動・進行 → sleeping。", 1, "nov"),

    # 8. 関係代名詞 what 慣用表現 (4)
    ("関係詞", "In.210 類題1", "He is (　　) is called a self-taught pianist.", ["that", "what", "which", "who"], 1, "what is called ~「いわゆる〜」。", 2, "jan"),
    ("関係詞", "In.210 類題2", "The hotel was clean, and what is (　　), the price was reasonable.", ["best", "good", "more", "most"], 2, "what is more「さらにその上／おまけに」。", 3, "adv"),
    ("関係詞", "In.210 類題3", "She has become a completely different person from (　　) she used to be.", ["that", "what", "which", "who"], 1, "what S used to be「かつてのS（過去の姿）」。", 3, "adv"),
    ("関係詞", "In.210 類題4", "Reading is to the mind (　　) food is to the body.", ["as", "that", "what", "which"], 2, "A is to B what C is to D「AのBに対する関係はCのDに対するのと同じ」。", 3, "adv"),

    # 9. 接続詞 as の識別 (4)
    ("接続詞", "In.268 類題1", "(　　) I grew older, I began to appreciate classical music.", ["As", "If", "Unless", "Until"], 0, "比例を表す As「〜するにつれて」。", 2, "jan"),
    ("接続詞", "In.268 類題2", "Tired (　　) she was, she stayed up to finish the report.", ["although", "as", "even", "while"], 1, "譲歩の倒置：形容詞 + as + S + V「〜だけれども」。", 3, "adv"),
    ("接続詞", "In.268 類題3", "(　　) he was ill, he couldn’t attend the school festival.", ["As", "Though", "Unless", "Whether"], 0, "理由を表す As「〜なので」（＝because / since）。", 1, "nov"),
    ("接続詞", "In.268 類題4", "When in Rome, do (　　) the Romans do.", ["as", "like", "so", "than"], 0, "様態を表す接続詞 as「〜のように」。", 1, "nov"),

    # 10. as soon as / as long as / as far as / even if (4)
    ("接続詞", "In.258 類題1", "You can borrow my bike as (　　) as you return it by Sunday.", ["far", "long", "many", "soon"], 1, "as long as S+V「〜しさえすれば（条件）」。", 2, "jan"),
    ("接続詞", "In.258 類題2", "As (　　) as I know, the museum is closed on Mondays.", ["far", "long", "soon", "well"], 0, "2020年1月問5型：as far as I know「私の知る限り」。", 1, "jan"),
    ("接続詞", "In.258 類題3", "Please send me a message as (　　) as you get home.", ["far", "long", "much", "soon"], 3, "as soon as S+V「〜するとすぐに」。", 1, "nov"),
    ("接続詞", "In.258 類題4", "(　　) if it rains tomorrow, we will still hold the meeting.", ["As", "Even", "Only", "Unless"], 1, "even if「たとえ〜だとしても」。", 2, "jan"),

    # 11. 代名詞 it の特別用法 (4)
    ("代名詞", "In.335 類題1", "Most people take (　　) for granted that clean water is always available.", ["it", "that", "this", "what"], 0, "take it for granted that ~「〜を当然のことと思う」。", 3, "adv"),
    ("代名詞", "In.335 類題2", "We ran as fast as we could, but we couldn’t make (　　) in time.", ["it", "one", "that", "them"], 0, "make it「間に合う／うまくやる」。", 2, "jan"),
    ("代名詞", "In.335 類題3", "(　　) seems that Ken forgot about today’s rehearsal.", ["It", "That", "There", "This"], 0, "It seems that S+V「〜のようだ」。", 1, "nov"),
    ("代名詞", "In.335 類題4", "I owe (　　) to your advice that I passed the interview.", ["it", "one", "that", "this"], 0, "owe it to A that ~「〜なのはAのおかげだ」。", 3, "adv"),

    # 12. 否定の重要表現 (4)
    ("否定", "In.410 類題1", "Your answer is far (　　) correct. Please check it again.", ["at", "from", "of", "to"], 1, "far from ~「決して〜ではない（〜からほど遠い）」。", 2, "jan"),
    ("否定", "In.410 類題2", "She wanted nothing (　　) a quiet place to rest.", ["and", "but", "or", "than"], 1, "nothing but ~「〜にすぎない／ただ〜だけ」。", 3, "adv"),
    ("否定", "In.410 類題3", "It was not (　　) midnight that he finally returned home.", ["before", "by", "since", "until"], 3, "It was not until A that B「Aになって初めてBした」。", 3, "adv"),
    ("否定", "In.410 類題4", "He is no (　　) a high school student; he graduated in March.", ["longer", "more", "farther", "sooner"], 0, "no longer「もはや〜ない」。", 2, "jan"),

    # 13. 付加疑問・否定疑問 (4)
    ("疑問文", "In.461 類題1", "Let’s take a short break now, (　　)?", ["do we", "don’t we", "shall we", "will you"], 2, "Let’s ~ の付加疑問文は必ず shall we?。", 2, "jan"),
    ("疑問文", "In.461 類題2", "Open the window, (　　)?", ["do you", "don’t you", "shall we", "will you"], 3, "命令文の付加疑問は will you?。", 2, "jan"),
    ("疑問文", "In.461 類題3", "Ken speaks French very well, (　　)?", ["does he", "doesn’t he", "is he", "isn’t he"], 1, "一般動詞肯定文の付加疑問 → doesn’t he?。", 1, "nov"),
    ("疑問文", "In.461 類題4", "“Don’t you like spicy food?” “Yes, I (　　). I love curry!”", ["do", "don’t", "am", "like"], 0, "否定疑問でも答えが肯定（好き）なら Yes, I do。", 1, "nov"),

    # 14. 前置詞の微妙な違い (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.740 類題1", "She divided the cake (　　) her four younger brothers.", ["among", "between", "through", "with"], 0, "3人以上の間は among（2人の間は between）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.740 類題2", "We walked (　　) the dark tunnel to reach the other side.", ["across", "along", "through", "over"], 2, "立体的な空間の中を通り抜ける → through。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.740 類題3", "(　　) English, she can also speak German and French.", ["Beside", "Besides", "Between", "Beyond"], 1, "besides「〜に加えて（ほかにも）」（beside は「〜のそばに」）。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.740 類題4", "Every store is open today (　　) the bakery on the corner.", ["besides", "beyond", "except", "without"], 2, "except「〜を除いて」。", 2, "jan"),

    # 15. regard A as B / result in・from / associate A with B (4)
    ("動詞の語法", "In.580 類題1", "Most people regard him (　　) the best player on the team.", ["as", "for", "of", "to"], 0, "regard A as B「AをBとみなす」。", 2, "jan"),
    ("動詞の語法", "In.580 類題2", "His careless driving resulted (　　) a serious accident.", ["at", "from", "in", "with"], 2, "原因 result in 結果「（結果）を引き起こす」。", 2, "jan"),
    ("動詞の語法", "In.580 類題3", "The flood resulted (　　) days of heavy rain.", ["by", "from", "in", "to"], 1, "結果 result from 原因「（原因）から生じる」。", 3, "adv"),
    ("動詞の語法", "In.580 類題4", "People often associate summer (　　) beaches and fireworks.", ["as", "for", "to", "with"], 3, "associate A with B「AをBと結びつける」。", 2, "jan"),
]

assert len(BATCH_5_TWINS) == 60, f"Expected 60, got {len(BATCH_5_TWINS)}"
