# -*- coding: utf-8 -*-
"""Batch 13: 15 verb semantics & syntax contrasts x 4 distinct questions = 60 Qs."""

BATCH_13_TWINS = [
    # 1. affect / effect / influence / impact (4)
    ("動詞の語法", "In.520 類題1", "Lack of sleep can seriously (　　) your concentration in class.", ["affect", "effect", "affect to", "effect on"], 0, "affect は他動詞「〜に影響を与える」（前置詞不要）。", 2, "jan"),
    ("動詞の語法", "In.520 類題2", "The new law had a positive (　　) on local businesses.", ["affect", "effect", "affected", "effective"], 1, "have an effect on ~「〜に影響を与える」（名詞 effect）。", 2, "jan"),
    ("動詞の語法", "In.520 類題3", "Her teachers strongly (　　) her decision to study medicine.", ["affected to", "effected", "influenced", "impact"], 2, "influence は他動詞「〜に影響を及ぼす」。", 2, "jan"),
    ("動詞の語法", "In.520 類題4", "Climate change has a huge impact (　　) marine ecosystems.", ["at", "in", "of", "on"], 3, "have an impact on ~「〜に大きな影響を与える」。", 2, "jan"),

    # 2. attend / enter / reach / visit (4)
    ("動詞の語法", "In.485 類題1", "Over 300 students (　　) the science lecture yesterday.", ["attended", "attended to", "attended at", "attended on"], 0, "attend は他動詞「〜に出席する」（前置詞不要）。", 2, "jan"),
    ("動詞の語法", "In.485 類題2", "We finally (　　) the summit just before sunset.", ["reached", "reached at", "reached to", "arrived"], 0, "reach は他動詞「〜に到着する」（at/to 不要）。", 1, "nov"),
    ("動詞の語法", "In.485 類題3", "Please knock before you (　　) the teacher’s office.", ["enter", "enter in", "enter into", "enter to"], 0, "部屋など物理的空間に「入る」は他動詞 enter（into 不要）。", 1, "nov"),
    ("動詞の語法", "In.485 類題4", "The nurse carefully attended (　　) the injured runner.", ["at", "for", "in", "to"], 3, "attend to ~「〜の世話をする／〜に対処する」。", 3, "adv"),

    # 3. consist / compose / make up (4)
    ("動詞の語法", "In.525 類題1", "Our solar system is (　　) of the sun and eight planets.", ["consisted", "composed", "consists", "composing"], 1, "be composed of ~「〜から構成されている」。", 3, "adv"),
    ("動詞の語法", "In.525 類題2", "The committee (　　) of ten experienced members.", ["composes", "consists", "is consisted", "is composed"], 1, "consist of ~（自動詞・受動態不可）。", 2, "jan"),
    ("動詞の語法", "In.525 類題3", "Women make (　　) more than half of the club’s members.", ["for", "from", "of", "up"], 3, "make up ~「〜を構成する／占める」。", 2, "jan"),
    ("動詞の語法", "In.525 類題4", "The exam is made (　　) of three reading passages.", ["for", "from", "of", "up"], 3, "be made up of ~「〜から成り立っている」。", 2, "jan"),

    # 4. look / sound / smell / taste / feel (SVC) (4)
    ("動詞の語法", "In.479 類題1", "Your travel plan sounds (　　)!", ["wonder", "wonderful", "wonderfully", "to wonder"], 1, "sound の補語（C）は形容詞 wonderful（副詞不可）。", 1, "nov"),
    ("動詞の語法", "In.479 類題2", "That fresh bread smells (　　).", ["delicious", "deliciously", "delight", "well"], 0, "smell + 形容詞「〜の香りがする」。", 1, "nov"),
    ("動詞の語法", "In.479 類題3", "I feel (　　) about forgetting your birthday.", ["terrible", "terribly", "terror", "terrify"], 0, "feel + 形容詞「〜と感じる」。", 1, "nov"),
    ("動詞の語法", "In.479 類題4", "She looks (　　) her grandmother in old photos.", ["alike", "like", "likely", "as"], 1, "look like + 名詞「〜に似ている」（look + 形容詞と対比）。", 1, "nov"),

    # 5. seem / appear / happen / turn out (4)
    ("不定詞", "In.132 類題1", "He happened (　　) my old classmate on the train.", ["meet", "meeting", "to meet", "met"], 2, "happen to V「たまたま〜する」。", 2, "jan"),
    ("不定詞", "In.132 類題2", "The rumor turned out (　　) completely false.", ["be", "being", "to be", "been"], 2, "turn out to be ~「結局〜だとわかる」。", 2, "jan"),
    ("不定詞", "In.132 類題3", "It appears (　　) the train will be delayed ten minutes.", ["as", "that", "what", "which"], 1, "It appears that S+V「〜のようだ」。", 2, "jan"),
    ("不定詞", "In.132 類題4", "She seems to (　　) well on the entrance exam last week.", ["do", "did", "have done", "doing"], 2, "last week（過去）→ 完了不定詞 to have done。", 3, "adv"),

    # 6. wish / hope / expect / wait (4)
    ("動詞の語法", "In.530 類題1", "I (　　) that tomorrow will be sunny for the picnic.", ["wish", "hope", "expect to", "wait"], 1, "実現可能な未来の望み＝hope（wish は反事実）。", 1, "nov"),
    ("動詞の語法", "In.530 類題2", "We (　　) the bus to arrive in five minutes.", ["hope", "expect", "wish", "wait"], 1, "expect + O + to V「Oが〜するのを予期・期待する」。", 2, "jan"),
    ("動詞の語法", "In.530 類題3", "I’m looking forward to (　　) your reply soon.", ["hear", "receive", "receiving", "wait"], 2, "look forward to -ing「〜を楽しみに待つ」。", 1, "nov"),
    ("動詞の語法", "In.530 類題4", "We waited (　　) the rain to stop before going out.", ["at", "for", "of", "to"], 1, "wait for O to V「Oが〜するのを待つ」。", 1, "nov"),

    # 7. charge / accuse / suspect / warn (4)
    ("動詞の語法", "In.548 類題1", "The store charged me 2,000 yen (　　) the repair.", ["at", "for", "of", "with"], 1, "charge 人 金額 for モノ「人に〜の料金を請求する」。", 3, "adv"),
    ("動詞の語法", "In.548 類題2", "They suspected the clerk (　　) taking money from the register.", ["at", "for", "of", "with"], 2, "suspect 人 of ~「人に〜の疑いをかける」。", 3, "adv"),
    ("動詞の語法", "In.548 類題3", "The sign warns hikers (　　) the danger of bears.", ["at", "for", "of", "to"], 2, "warn 人 of 危険「人に〜を警告する」。", 2, "jan"),
    ("動詞の語法", "In.548 類題4", "The officer charged him (　　) reckless driving.", ["for", "from", "of", "with"], 3, "charge 人 with 罪「人を〜の罪で告訴する」。", 3, "adv"),

    # 8. rise / arise / raise / arouse (4)
    ("動詞の語法", "In.483 類題1", "Several unexpected problems (　　) during the project.", ["arose", "raised", "rose", "aroused"], 0, "arise（問題・困難が生じる）の過去形は arose。", 3, "adv"),
    ("動詞の語法", "In.483 類題2", "Prices have (　　) sharply over the last year.", ["raised", "risen", "rose", "aroused"], 1, "自動詞 rise の過去分詞＝risen。", 2, "jan"),
    ("動詞の語法", "In.483 類題3", "They held a concert to (　　) money for charity.", ["arise", "raise", "rise", "arouse"], 1, "raise money「資金を集める」（他動詞）。", 2, "jan"),
    ("動詞の語法", "In.483 類題4", "The mysterious photo (　　) everyone’s curiosity.", ["arose", "aroused", "raised", "rose"], 1, "arouse（感情・好奇心などを）呼び起こす。", 3, "adv"),

    # 9. stop / ban / prohibit / prevent (4)
    ("動詞の語法", "In.558 類題1", "The park banned visitors (　　) feeding the wild birds.", ["at", "for", "from", "with"], 2, "ban O from -ing「Oが〜するのを禁じる」。", 2, "jan"),
    ("動詞の語法", "In.558 類題2", "A sudden storm prevented the ferry (　　) sailing.", ["by", "from", "of", "to"], 1, "prevent O from -ing。", 2, "jan"),
    ("動詞の語法", "In.558 類題3", "You should stop (　　) late at night if you want to wake up early.", ["eat", "eating", "to eat", "ate"], 1, "stop -ing「〜するのをやめる」（stop to V は立ち止まる）。", 1, "nov"),
    ("動詞の語法", "In.558 類題4", "Nothing can keep him (　　) trying his best.", ["at", "for", "from", "to"], 2, "keep O from -ing。", 2, "jan"),

    # 10. allow / permit / enable / forbid (4)
    ("不定詞", "In.120 類題1", "My boss doesn’t permit (　　) personal emails at work.", ["send", "sending", "sent", "to send"], 1, "目的語に人がないとき：permit -ing（人があれば permit O to V）。", 3, "adv"),
    ("不定詞", "In.120 類題2", "My parents allowed me (　　) to the summer camp.", ["go", "going", "to go", "went"], 2, "allow O to V「Oが〜するのを許す」。", 1, "nov"),
    ("不定詞", "In.120 類題3", "This pass enables visitors (　　) all five museums for free.", ["enter", "entering", "entered", "to enter"], 3, "enable O to V。", 2, "jan"),
    ("不定詞", "In.120 類題4", "Smoking is strictly (　　) inside this building.", ["forbid", "forbidden", "forbidding", "to forbid"], 1, "受動態 be forbidden「禁じられている」。", 2, "jan"),

    # 11. prove / become / grow / turn (4)
    ("動詞の語法", "In.480 類題1", "The rumor proved (　　) true in the end.", ["be", "being", "to be", "been"], 2, "prove (to be) + 形容詞「〜だと判明する」。", 2, "jan"),
    ("動詞の語法", "In.480 類題2", "The leaves are beginning to (　　) red and yellow.", ["become", "get", "make", "turn"], 3, "色の変化「赤や黄色に変わる」＝turn。", 1, "nov"),
    ("動詞の語法", "In.480 類題3", "It is (　　) colder every day as winter approaches.", ["getting", "making", "keeping", "staying"], 0, "漸次的な状態変化「だんだん寒くなってきている」＝get + 比較級。", 1, "nov"),
    ("動詞の語法", "In.480 類題4", "She grew (　　) impatient while waiting in the long line.", ["increasing", "increasingly", "increase", "increased"], 1, "形容詞 impatient を修飾する副詞 increasingly。", 3, "adv"),

    # 12. last / cost / spend / take (4)
    ("動詞の語法", "In.512 類題1", "The concert (　　) for nearly three hours.", ["cost", "lasted", "spent", "took"], 1, "自動詞 last「（期間）続く」。", 2, "jan"),
    ("動詞の語法", "In.512 類題2", "How long does it (　　) to walk from here to school?", ["cost", "last", "spend", "take"], 3, "It takes 時間 to V。", 1, "nov"),
    ("動詞の語法", "In.512 類題3", "The museum ticket (　　) 1,200 yen for adults.", ["costs", "pays", "spends", "takes"], 0, "モノ cost 金額。", 1, "nov"),
    ("動詞の語法", "In.512 類題4", "We spent the whole afternoon (　　) old photos.", ["look at", "looking at", "to look at", "looked at"], 1, "spend 時間 -ing。", 1, "nov"),

    # 13. hear / see / watch / notice（知覚動詞） (4)
    ("分詞・分詞構文", "In.175 類題1", "I noticed someone (　　) at me from across the street.", ["look", "looking", "to look", "looks"], 1, "知覚動詞 notice + O + -ing（または原形）。", 2, "jan"),
    ("分詞・分詞構文", "In.175 類題2", "We watched the sun (　　) slowly behind the mountains.", ["set", "to set", "sets", "sat"], 0, "知覚動詞 watch + O + 原形（または -ing）。", 2, "jan"),
    ("分詞・分詞構文", "In.175 類題3", "I heard a song (　　) on the radio that I used to love.", ["play", "played", "playing", "to play"], 1, "歌は「流される」側 → 過去分詞 played。", 2, "jan"),
    ("分詞・分詞構文", "In.175 類題4", "She saw the boy (　　) the street safely.", ["cross", "crossed", "to cross", "crosses"], 0, "少年が通りを「渡る（能動）」→ 原形 cross。", 1, "nov"),

    # 14. make / have / let / get（使役総整理） (4)
    ("不定詞", "In.134 類題1", "I’ll get my brother (　　) me move the heavy sofa.", ["help", "helped", "helping", "to help"], 3, "get + 人 + to V（to が必要！）。", 2, "jan"),
    ("不定詞", "In.134 類題2", "Let me (　　) you as soon as I finish the task.", ["call", "called", "calling", "to call"], 0, "let + 人 + 原形不定詞。", 1, "nov"),
    ("不定詞", "In.134 類題3", "My coach made us (　　) around the field three times.", ["run", "running", "to run", "ran"], 0, "make + 人 + 原形不定詞。", 1, "nov"),
    ("不定詞", "In.134 類題4", "I need to get my car (　　) before the long road trip.", ["check", "checked", "checking", "to check"], 1, "get + モノ + p.p.「〜を点検してもらう」。", 2, "jan"),

    # 15. remember / forget / regret / try（最終確認） (4)
    ("動名詞", "In.147 類題1", "I’ll never forget (　　) the northern lights in Iceland.", ["see", "seeing", "to see", "saw"], 1, "過去の経験「見たことを忘れない」＝forget -ing。", 2, "jan"),
    ("動名詞", "In.147 類題2", "Why don’t you try (　　) the computer to fix the error?", ["restart", "restarted", "restarting", "to restart"], 2, "「試しに〜してみる」＝try -ing。", 2, "jan"),
    ("動名詞", "In.147 類題3", "He forgot (　　) his passport and had to go back home.", ["bring", "bringing", "to bring", "brought"], 2, "これからすべきことを忘れた＝forget to V。", 1, "nov"),
    ("動名詞", "In.147 類題4", "Please try (　　) here by 8:30 tomorrow morning.", ["be", "being", "to be", "been"], 2, "「〜しようと努力する」＝try to V。", 1, "nov"),
]

assert len(BATCH_13_TWINS) == 60, f"Expected 60, got {len(BATCH_13_TWINS)}"
