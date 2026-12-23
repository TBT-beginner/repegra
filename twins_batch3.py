# -*- coding: utf-8 -*-
"""Batch 3: 15 core Insight items x 4 genuinely distinct twin questions = 60 Qs.
Covers Prep+Relative, whose, Chain relatives, agree with/on/to, Tricky transitive/intransitive
verbs, explain/suggest, Although vs Despite, while/during/for, by/until/in, modal+have p.p.,
need -ing, dummy it, remember/try/stop, and key adjective/adverb/quantifier usage."""

BATCH_3_TWINS = [
    # 1. 前置詞＋関係代名詞 (4)
    ("関係詞", "In.196 類題1", "These are the tools (　　) he repaired the wooden fence.", ["that", "which", "with that", "with which"], 3, "2024年11月問1型：repair A with tools → with which（with that 不可）。", 3, "jan"),
    ("関係詞", "In.196 類題2", "This is the house (　　) my father was born.", ["at which", "in that", "in which", "which"], 2, "be born in a house → in which（＝where）。", 2, "jan"),
    ("関係詞", "In.196 類題3", "The woman (　　) I spoke at the station is my teacher.", ["to that", "to who", "to whom", "whom"], 2, "speak to a person → 前置詞直後の人は whom のみ。", 3, "adv"),
    ("関係詞", "In.196 類題4", "I have a lot of work (　　) I have to deal with today.", ["what", "which", "with which", "where"], 1, "後ろに with がすでに残っている → which（with を重ねない）。", 3, "adv"),

    # 2. 関係代名詞 whose (4)
    ("関係詞", "In.194 類題1", "I met a girl (　　) father is a famous chef in Kyoto.", ["that", "who", "whom", "whose"], 3, "2020年11月問5型：her father → whose father（所有格）。", 2, "jan"),
    ("関係詞", "In.194 類題2", "We stayed at a hotel (　　) roof was covered with snow.", ["its", "which", "who", "whose"], 3, "モノの所有格でも whose が使える（the roof of which）。", 2, "jan"),
    ("関係詞", "In.194 類題3", "Do you know the boy (　　) bike was stolen yesterday?", ["which", "who", "whom", "whose"], 3, "his bike was stolen → 所有格 whose。", 2, "jan"),
    ("関係詞", "In.194 類題4", "I read a book (　　) author won the Nobel Prize.", ["that", "which", "who", "whose"], 3, "後ろが「無冠詞名詞＋動詞」（author won）→ whose。", 2, "jan"),

    # 3. 連鎖関係代名詞 (4)
    ("関係詞", "In.204 類題1", "The man (　　) I thought was a doctor turned out to be a nurse.", ["what", "which", "who", "whom"], 2, "2021年11月問3型：挿入 I thought を隠すと主格 who。", 3, "adv"),
    ("関係詞", "In.204 類題2", "She is a singer (　　) everyone believes will become famous.", ["which", "who", "whom", "whose"], 1, "挿入 everyone believes を隠すと will の主語＝who。", 3, "adv"),
    ("関係詞", "In.204 類題3", "This is the painting (　　) experts say is worth a million dollars.", ["what", "which", "who", "whose"], 1, "先行詞モノ＋挿入 experts say＋is → 主格 which。", 3, "adv"),
    ("関係詞", "In.204 類題4", "Tom is the friend (　　) I’m sure you can trust completely.", ["which", "who", "whose", "where"], 1, "trust の目的語位置＋先行詞人 → who（または whom）。", 3, "adv"),

    # 4. agree with / on / to (4)
    ("動詞の語法", "In.501 類題1", "I completely agree (　　) your opinion about school uniforms.", ["at", "in", "on", "with"], 3, "人・意見に同意する → agree with。", 1, "nov"),
    ("動詞の語法", "In.501 類題2", "The two teams finally agreed (　　) the date for the final match.", ["by", "on", "to", "with"], 1, "条件・計画・日取りで合意する → agree on。", 2, "jan"),
    ("動詞の語法", "In.501 類題3", "After a long discussion, the boss agreed (　　) our new proposal.", ["at", "of", "on", "to"], 3, "提案・申し出・要求を受け入れる → agree to。", 2, "jan"),
    ("動詞の語法", "In.501 類題4", "My father didn’t agree (　　) let me buy a motorcycle.", ["at", "for", "on", "to"], 3, "agree to + 動詞の原形「〜することに同意する」。", 2, "jan"),

    # 5. 自動詞・他動詞の注意動詞 (4)
    ("動詞の語法", "In.477 類題1", "We will (　　) the problem carefully at tomorrow’s meeting.", ["discuss", "discuss about", "discuss on", "discuss with"], 0, "discuss は他動詞なので about を置かない！", 1, "nov"),
    ("動詞の語法", "In.477 類題2", "My cousin is going to (　　) a doctor next spring.", ["marry", "marry to", "marry with", "get marry"], 0, "marry は他動詞「〜と結婚する」（with/to 不要）。", 1, "nov"),
    ("動詞の語法", "In.477 類題3", "We arrived (　　) the airport two hours before the flight.", ["at", "in", "to", "for"], 0, "2020年1月Bア型：arrive は自動詞。空港など狭い地点＝at。", 1, "nov"),
    ("動詞の語法", "In.477 類題4", "As the train (　　) the station, everyone stood up.", ["approached", "approached at", "approached to", "was approached"], 0, "approach は他動詞「〜に近づく」（to 不要）。", 2, "jan"),

    # 6. explain / suggest / say / tell (4)
    ("動詞の語法", "In.490 類題1", "The teacher explained the grammar rule (　　) us clearly.", ["for", "of", "to", "with"], 2, "explain A to B（explain us A の第4文型は不可！）。", 2, "jan"),
    ("動詞の語法", "In.490 類題2", "Ken suggested (　　) a short break before starting the next chapter.", ["take", "taking", "to take", "us to take"], 1, "suggest は動名詞 -ing か that節（suggest O to V は不可）。", 2, "jan"),
    ("動詞の語法", "In.490 類題3", "Can you (　　) me the way to the city hall?", ["say", "speak", "talk", "tell"], 3, "第4文型「tell + 人 + モノ」（say me は不可）。", 1, "nov"),
    ("動詞の語法", "In.490 類題4", "The doctor suggested that my father (　　) more vegetables.", ["eat", "ate", "eats", "eating"], 0, "提案の suggest + that S (should) 原形 → eat。", 3, "adv"),

    # 7. Although vs Despite (4)
    ("接続詞", "In.249 類題1", "(　　) it was raining heavily, they continued the soccer game.", ["Although", "Because of", "Despite", "In spite of"], 0, "2021年1月問1型：後ろが S+V 節 → 接続詞 Although。", 1, "nov"),
    ("接続詞", "In.249 類題2", "(　　) the heavy rain, they continued the soccer game.", ["Although", "Even though", "Despite", "Though"], 2, "後ろが名詞句（the heavy rain）→ 前置詞 Despite（of 不要！）。", 2, "jan"),
    ("接続詞", "In.249 類題3", "(　　) being very tired, she helped me finish my homework.", ["Although", "In spite of", "Though", "Unless"], 1, "動名詞（名詞相当）being tired の前 → 前置詞句 In spite of。", 2, "jan"),
    ("接続詞", "In.249 類題4", "He couldn’t sleep well (　　) the loud noise from the street.", ["because", "because of", "although", "since"], 1, "後ろが名詞句 the loud noise → because of。", 1, "nov"),

    # 8. while / during / for (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.724 類題1", "I fell asleep (　　) the boring lecture yesterday.", ["during", "for", "while", "by"], 0, "特定の期間を表す名詞の前 → 前置詞 during。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.724 類題2", "My phone rang (　　) I was taking a shower.", ["during", "for", "until", "while"], 3, "後ろが S+V 節 → 接続詞 while。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.724 類題3", "Please boil the pasta (　　) eight minutes.", ["by", "during", "for", "while"], 2, "2025年11月問3型：具体的な時間（8分）の前 → for。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.724 類題4", "Some students prefer sports, (　　) others enjoy reading.", ["during", "for", "while", "by"], 2, "対比を表す接続詞 while「一方で」。", 2, "jan"),

    # 9. by / until / in (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.730 類題1", "Please hand in your essay (　　) Friday afternoon.", ["by", "during", "in", "until"], 0, "2021年1月問2型：「〜までに（期限）」＝by。", 1, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.730 類題2", "I’ll stay at the library (　　) six o’clock to finish studying.", ["by", "in", "since", "until"], 3, "「〜までずっと（継続）」＝until。", 1, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.730 類題3", "Don’t worry. The bus will arrive (　　) ten minutes.", ["by", "in", "since", "until"], 1, "2024年1月問5型：「今から〜後に（経過後）」＝in。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.730 類題4", "You must finish cleaning your room (　　) Mom gets back.", ["by", "during", "until", "by the time"], 3, "後ろが S+V 節（Mom gets back）→ 接続詞 by the time。", 3, "adv"),

    # 10. 命令文, and / or & unless (4)
    ("接続詞", "In.223 類題1", "Study harder, (　　) you will pass the entrance exam.", ["and", "but", "or", "unless"], 0, "命令文, and ~「そうすれば〜」。", 1, "nov"),
    ("接続詞", "In.223 類題2", "Hurry up, (　　) you’ll miss the first train.", ["and", "or", "so", "until"], 1, "2024年1月問1型：命令文, or ~「さもないと〜」。", 1, "jan"),
    ("接続詞", "In.223 類題3", "You won’t improve (　　) you practice every day.", ["if", "since", "unless", "when"], 2, "unless「〜しない限り」（＝if you don’t）。", 1, "nov"),
    ("接続詞", "In.223 類題4", "Take a map with you in (　　) you get lost in the city.", ["case", "order", "spite", "time"], 0, "in case S+V「〜するといけないので／〜の場合に備えて」。", 2, "jan"),

    # 11. 助動詞 + have p.p. (4)
    ("助動詞", "In.073 類題1", "The ground is soaking wet. It (　　) last night.", ["can rain", "must rain", "must have rained", "should rain"], 2, "2020年1月問4型：過去に対する強い推量 must have p.p.。", 2, "jan"),
    ("助動詞", "In.073 類題2", "You (　　) have spoken so rudely to your little brother.", ["cannot", "must", "needn’t", "shouldn’t"], 3, "過去への後悔・非難「〜すべきではなかった」→ shouldn’t have p.p.。", 2, "jan"),
    ("助動詞", "In.073 類題3", "Tom was in London yesterday, so he (　　) have attended the party here.", ["cannot", "must", "need", "should"], 0, "過去の否定の推量「〜だったはずがない」→ cannot have p.p.。", 2, "jan"),
    ("助動詞", "In.073 類題4", "We had plenty of time, so you (　　) have rushed like that.", ["can’t", "mustn’t", "needn’t", "should"], 2, "「〜する必要はなかった（のにした）」→ needn’t have p.p.。", 3, "adv"),

    # 12. need / want / require -ing (4)
    ("動名詞", "In.151 類題1", "The living room carpet needs (　　) soon.", ["clean", "cleaned", "cleaning", "to clean"], 2, "2019年1月問5型：need -ing（＝need to be cleaned）。", 3, "jan"),
    ("動名詞", "In.151 類題2", "These garden flowers need (　　) every morning.", ["water", "watered", "watering", "to water"], 2, "「水をやられる必要がある」→ need watering。", 3, "jan"),
    ("動名詞", "In.151 類題3", "Your essay needs (　　) more carefully before you submit it.", ["check", "checked", "checking", "to check"], 2, "受動の意味を表す動名詞 need checking。", 3, "adv"),
    ("動名詞", "In.151 類題4", "This broken chair needs (　　) right away.", ["be repaired", "repair", "repaired", "to be repaired"], 3, "need to be p.p. は need -ing と同じ意味！", 2, "jan"),

    # 13. 形式目的語 find / make it C (for O) to V (4)
    ("不定詞", "In.112 類題1", "I found (　　) easy to solve the math puzzle.", ["it", "that", "this", "what"], 0, "形式目的語：find it + 形容詞 + to V（that/this 不可）。", 2, "jan"),
    ("不定詞", "In.112 類題2", "Smartphones make (　　) convenient for us to stay in touch.", ["it", "that", "them", "this"], 0, "2019年1月C2型：make it C for O to V。", 2, "jan"),
    ("不定詞", "In.112 類題3", "I think (　　) important to sleep at least seven hours.", ["it", "one", "that", "what"], 0, "think it + 形容詞 + to V「〜することが大切だと思う」。", 2, "jan"),
    ("不定詞", "In.112 類題4", "She made it a rule (　　) every morning before school.", ["jog", "jogged", "jogging", "to jog"], 3, "make it a rule to V「〜することにしている」。", 3, "adv"),

    # 14. remember / forget / try / stop (to V vs -ing) (4)
    ("動名詞", "In.145 類題1", "Please remember (　　) the lights when you leave the room.", ["turn off", "turning off", "to turn off", "turned off"], 2, "2024年11月問2型：これからすること＝remember to V。", 1, "nov"),
    ("動名詞", "In.145 類題2", "I clearly remember (　　) her at the station three years ago.", ["meet", "meeting", "met", "to meet"], 1, "過去に実際にしたこと＝remember -ing。", 2, "jan"),
    ("動名詞", "In.145 類題3", "He stopped (　　) a bottle of water on his way home.", ["buy", "buying", "to buy", "bought"], 2, "「〜するために立ち止まった」＝stop to V。", 2, "jan"),
    ("動名詞", "In.145 類題4", "Ken tried (　　) the heavy door, but it wouldn’t move.", ["open", "opened", "opening", "to open"], 3, "2025年1月問3型：「〜しようと努力した」＝try to V。", 2, "jan"),

    # 15. 形容詞・副詞・数量の語法 (4)
    ("名詞・数量・前置詞・形容詞・副詞", "In.777 類題1", "The price of the tickets was so (　　) that I bought two.", ["cheap", "low", "small", "short"], 1, "2021年11月問4型：price は high / low（cheap はモノに使う）。", 2, "jan"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.777 類題2", "The traffic was so (　　) that our bus was delayed.", ["crowded", "full", "heavy", "strong"], 2, "2025年11月問5型：heavy traffic（ひどい渋滞）。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.777 類題3", "I am (　　) to be accepted into the club.", ["enough lucky", "enough to lucky", "lucky enough", "lucky to enough"], 2, "2023年11月問4型：形容詞＋enough＋to V の語順。", 1, "nov"),
    ("名詞・数量・前置詞・形容詞・副詞", "In.777 類題4", "(　　) all the students in the class passed the test.", ["Almost", "Almost of", "Most", "Most of"], 0, "all の直前に置ける「ほとんど」＝Almost（Most は不可）。", 2, "jan"),
]

assert len(BATCH_3_TWINS) == 60, f"Expected 60, got {len(BATCH_3_TWINS)}"
