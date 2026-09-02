# Language notes

Read only the section for the target language. These are diagnostic signals, not banned-word lists.

## English

- Prefer an explicit actor followed by the action when passive voice hides responsibility or sequence.
- Break noun stacks when the relationship between nouns is not immediately clear.
- Use ordinary verbs in place of nominalizations when precision is unchanged: “we measured” instead of “a measurement was conducted.”
- Avoid headline fragments that manufacture drama: “Decisive negative result,” “The configuration stands,” or “Blocker closed.” State the result and why.
- Avoid cinematic report labels such as “the money plot,” “the alignment saga,” “the hero run,” or “the honest edge.” Use a literal description of the comparison, error, run, or limitation.
- Use `scope`, `gate`, `authority`, `landscape`, `valid`, and similar words only when they have a defined technical meaning in the document. Otherwise name the actual limit, condition, gain, map, or test.
- Do not use `honest`, `verbatim`, `exact`, or `not hidden` to certify the writer's own evidence. State the independent reference, observed failure, source, or limit.
- Give `implemented`, `verified`, `validated`, `trustworthy`, `ground truth`, and `deployed` an explicit object and scope. They should not appear as free-standing status badges.
- Unpack compound phrases such as “warm-instance offline-near-line gate” into separate statements about what ran, where it ran, and what use is currently permitted.
- Do not remove necessary hedging. “May,” “suggests,” and “has not been tested” can carry scientific meaning.
- Necessary hedging should calibrate a claim, not postpone a decision indefinitely. When a method failed a stated requirement, write the current rejection or freeze condition plainly.
- Vary sentence shape only when it helps the argument. Human-sounding rhythm cannot repair missing logic.

Useful headings are concrete and searchable: `Experimental scope`, `Main result`, `Why this happened`, `Limitations`, `Remaining work`.

## Chinese / 中文

- 优先使用完整的主谓结构。读者不应当猜测“谁做了什么”。
- 不要照搬英文名词串、破折号式口号或状态标签。先确定实际动作，再用中文重新组织。
- 不要照搬“英雄实验、关键一击、诚实边界、决定性图表”一类戏剧化标签。直接写“主要实验、对比结果、实验限制”等具体含义。
- 不要为了显得专业而临时创造二字或四字术语。`scope` 通常可以根据语境写成“实验范围”“适用范围”或“本文讨论的内容”，而不是生造“阅读边界”。
- 少用斜杠堆叠抽象名词，例如“感知/表示/控制回放验证”。说明具体检查了哪些环节，以及每个结果能支持什么。
- “站稳”“关闭问题”“硬阻塞”“权限塑形”“裁决保持”等表达只有在团队已经明确定义时才使用；否则改成可观察的状态和后果。
- 科学术语不需要口语化。保留“闭环控制、逆运动学、置信区间、死区”等准确概念，并在目标读者需要时解释。
- 明确区分“没有发生”“尚未测试”“没有观察到”和“数据不足以判断”。它们不是同一个结论。
- “已实现、已验证、已部署、真值、可靠”等词必须说明对象、环境和判定标准，不能只作为状态徽章。
- 不要用“如实、诚实、原样、绝不隐藏”等自我评价替代证据。直接写独立标注、反例、版本和实验限制。
- 科学上的保留意见不等于回避决定。如果方法没有达到预先要求，应明确写“本轮不采用”或“冻结至满足某条件”，而不是只写“未来可能继续探索”。

- 不要把常用词截断成单字或临时缩写。中文需要完整的词：写“测量”“计算”，不写“量”；写“录制片段”或“时间段”，不写“段”；写“整段录制”，不写“全段”；写“近似计算”，不写“粗算”。这类截断通常是从英文单词直接映射过来的，中文读者会读成另一个意思，或者读不通。
- 指示代词和数量词必须带上所指的名词。“那三个”“这两条”“上面说的那个”在写的时候是清楚的，读到的时候往往已经超出读者的记忆范围。写“那三个已写保护的报告文件夹”，不写“那三个”。
- 动词不能丢掉宾语。“你要是希望重算，我就重算”没有说明重算的对象，读者无法判断是重新计算数字、重写文档，还是重跑实验。补全为“如果你希望重新计算 hm02 的有效帧数，我就重新计算”。
- 精确的数字后面不要接模糊的动词。“只有 1.4% 会动”既没说明什么在变，也没说明变化的方向。写“有 62 帧（占 4445 帧的 1.4%）会从被排除改为计入有效帧”。
- 不要把身体动作或物理碰撞的比喻用在技术操作上。“这个过滤器有没有咬到参与者”应当写成“这个过滤器有没有把参与者本人的手误判为无效”。
- 请求对方做决定时必须写清三件事：决定的对象是什么、有哪些选项、每个选项下具体会发生什么变化。只写“需要你拍板的比原先说的小得多”，读者无法判断涉及的是代码、数据集还是实验范围。
- 区分“近似计算”和“正式流程算出来的结果”。要写明哪个数字来自哪一种，以及近似计算省略了哪些步骤。

适合作为标题的正常表达包括：“实验范围”“主要结果”“原因分析”“目前不能说明什么”“尚未完成的工作”。

## Other languages

Reconstruct the meaning first, then use the target language's established technical register and ordinary syntax. Do not apply English or Chinese surface rules as universal grammar. When unsure about a specialized translation, preserve the source term once and explain it rather than inventing a target-language term.
