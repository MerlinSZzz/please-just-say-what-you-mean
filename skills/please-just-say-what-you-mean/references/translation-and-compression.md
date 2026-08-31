# Translation and compression

Use this reference when translating, compressing, or doing both.

## Translation is semantic reconstruction

Work in four passes:

1. Extract the propositions and their relationships.
2. Classify the words that must remain exact and the words that merely package the source's rhetoric.
3. Rebuild the passage in the target language's normal syntax and information order.
4. Compare the result with the propositions, including negation, modality, and scope.

Do not translate headings or labels until you know what function they serve.

## Classify terminology

### Freeze exactly

- proper names, model names, code identifiers, equations, configuration keys, and citations;
- values and units unless the user requests a unit conversion;
- standardized abbreviations whose spelling is part of the technical record.

### Translate with the established domain term

Use the accepted target-language term for a recognized concept. If several translations exist, follow the surrounding project or publication convention.

### Translate by function

General professional words such as `scope`, `gate`, `authority`, `landscape`, `shipped`, `stands`, or `blocker` may be domain terms in one context and rhetorical packaging in another. Determine what the system actually does, then name that operation. Do not preserve a metaphor merely because it is repeated.

### Rewrite, do not translate

Rewrite slogans, verdict fragments, decorative contrast, and report-navigation prose when a direct translation would sound invented or hide the logic.

## Restore what compressed source prose omits

English noun stacks may need explicit relationships in Chinese. Chinese topic chains may need an explicit subject in English. Either language may omit the antecedent of “this,” “it,” or “the issue.” Restore only what the context supports.

Example source:

> Scope, stated once and enforced throughout. The recording contains no live actuator and no operator response to one. Every control result is the controller interpreting a stored trajectory.

Faithful Chinese rewrite:

> 实验范围：本报告只分析预先录制的操作轨迹，尚未进行执行器与操作员之间的实时闭环实验，因此没有操作员针对执行器动作作出反应的数据。当前结果只能说明控制算法如何处理这些轨迹，不能说明真实交互中的效果。

The rewrite adds no experiment. It makes the omitted causal chain explicit.

Example Chinese source, with surrounding evidence that the system cannot determine whether its sensor is occluded:

> 本轮已完成对接闭环的初步跑通，关键链路整体站稳，但可观测性门仍构成硬阻塞。

Faithful English rewrite:

> The first end-to-end integration run completed successfully. The main data path worked in that run, but the system still cannot reliably determine when the sensor is occluded, so deployment remains blocked.

The specific observation behind “observability” comes from the stated context, not from the label itself. If that context is unavailable, say that the blocker is not explained clearly enough instead of filling it in.

## Preserve logical force

Check these explicitly across languages:

- `is` versus `may be`;
- `caused` versus `is consistent with`;
- `validated` versus `worked in this dataset`;
- `no` versus `not yet measured`;
- `all`, `most`, `some`, and exact proportions;
- comparisons, ranges, thresholds, and exception conditions;
- whether a recommendation is current, provisional, or superseded.

## Compression removes duplication, not reasoning

### First, find repetition

Agent reports often repeat the same claim in an executive summary, result box, body paragraph, figure caption, conclusion, and handoff list. Choose one canonical explanation. Let other locations point to it or state only the local implication.

### Then, protect the causal skeleton

For each retained conclusion, keep enough material to answer:

- What happened?
- What evidence supports it?
- Why does that evidence justify this conclusion?
- Under what conditions does it hold?
- What remains unknown?

### Finally, choose the destination for detail

- Keep decision-relevant evidence in the main text.
- Move reproducibility detail and complete tables to an appendix.
- Remove obsolete analysis only when its history is not part of the requested record.
- Preserve the original or a versioned copy when the user requests reversibility.

Do not measure compression quality only by word count. A shorter document that makes the reader reconstruct the logic is not successfully compressed.
