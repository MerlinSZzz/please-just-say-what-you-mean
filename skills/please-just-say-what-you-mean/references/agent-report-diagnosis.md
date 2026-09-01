# Diagnosing long agent-generated reports

Use this reference when a report is exhaustive but hard to follow, when its summary and limitations appear to disagree, or when the reader cannot tell what decision follows. The problem is usually not length alone. It is a failure to separate evidence, interpretation, decision, audit history, and future possibilities.

All examples below are synthetic. Names, values, objects, and systems are intentionally generic.

## The central pattern

Many agent reports combine two opposite habits:

- **headline confidence:** local results are called `delivered`, `validated`, `trustworthy`, `fundamental`, or `ground truth`;
- **decision avoidance:** the report keeps every method alive as “promising,” “worth revisiting,” or “an open lever,” and never says what to use, stop, or test next.

This produces a document that sounds certain sentence by sentence while remaining noncommittal at the project level. Scientific caution is not the problem. The problem is failing to convert known limits into a bounded conclusion.

A strong conclusion can be both cautious and decisive:

> The positive recordings show that the signal changes during release, but the dataset contains no stable-hold negatives. Premature-release risk is therefore unknown. Do not connect the detector to automatic opening; collect the missing negative trials first.

## Start with a claim ledger

For each decision-relevant claim, record privately:

| Field | Question |
|---|---|
| Claim | What exactly is the report asking the reader to believe? |
| Evidence | What was directly observed or measured? |
| Scope | Was it code inspection, offline data, replay, simulation, hardware, or live interaction? |
| Metric fit | Does the metric measure the claimed capability, or only a proxy? |
| Ground truth | Is the reference independent of the signal or method being evaluated? |
| Counterevidence | Which failure, negative case, or later correction most weakens the claim? |
| Authority | Which version or artifact is current? Do other pages disagree? |
| Allowed conclusion | What is the strongest wording the evidence supports? |
| Disposition | Keep, drop, freeze, deploy, do not deploy, or run one named test? |

Do not expose this ledger by default. Use it to rebuild the reader-facing report around the current answer.

## Evidence scope ladder

A result may support claims at its own rung or below. It does not automatically climb the ladder.

| Evidence obtained | Usually supports | Does not by itself support |
|---|---|---|
| Code exists | implemented | correct, integrated, or useful |
| Unit or acceptance test | passed the named test in the named environment | real-world validity |
| Offline recorded data | behavior on those recordings | live response or interaction effects |
| Replay of recorded actions | regression or post-hoc checking | candidate prediction before execution |
| Forward simulation | behavior in that simulator and model | real hardware performance |
| Real hardware, no receiver response | hardware execution under tested conditions | human-system interaction quality |
| Live human-system study | behavior for the tested task and participants | broad deployment or population claims |
| Held-out, repeated evaluation | estimated performance under the stated sampling design | conditions outside that design |

Always give status words an object and a scope:

- `implemented`: the code or artifact exists;
- `runs`: it completed in a named environment;
- `verified`: it passed a named check;
- `validated`: it agreed with an independent criterion under stated conditions;
- `deployed`: it runs in the intended live environment.

Bare badges such as `VALIDATED`, `DELIVERED`, or `GROUND TRUTH` hide the exact claim that needs review.

## High-impact failure patterns

### 1. One file is doing five jobs

Symptoms include a single page containing a decision memo, chronological lab notebook, method tutorial, benchmark atlas, audit trail, media gallery, data dictionary, and reproduction manual.

Why it fails: those documents answer different reader questions. More headings and cards do not create hierarchy; they create more entry points with no canonical path.

Repair:

- keep the current result, supporting evidence, counterevidence, and decision in the main narrative;
- move implementation history to a change log;
- move exhaustive methods and provenance to appendices or linked artifacts;
- keep a tutorial separate unless teaching the methods is the report's actual purpose.

### 2. Proxy escalation

The report measures an easy proxy and names the conclusion after the desired capability.

Common leaps include:

- rendered-mask overlap -> accurate 6-DoF pose;
- detector agreement on positive events -> safe automatic action;
- post-hoc replay -> pre-execution validator;
- simulated timing -> hardware speedup;
- posture score -> comfort or injury reduction;
- observed contact location -> general object affordance.

Repair: write the proxy result first, then state the extra link that remains untested. Do not rename the proxy as the final capability.

### 3. Circular or non-independent ground truth

The evaluated signal also defines the event, label, or reference used to score it. A detector can then look perfect because the test asks whether it reproduces its own definition.

Repair: name the circularity and lower the conclusion. Obtain an independent reference such as external video annotation, calibrated geometry, a separate sensor, or a held-out human label before using `validated`.

### 4. Counterevidence is separated from the headline

The summary presents the best result, while a later methodology note reveals missing negatives, a stricter score, a false alarm, or a version conflict that changes the meaning of that result.

Repair: put the strongest counterevidence beside the claim it limits. The most relevant evaluation protocol, not the most flattering one, governs the headline.

### 5. Audit history becomes the narrative

Old and corrected results remain interleaved, or a report tells the entire debugging chronology and asks the reader to infer the current state.

Repair: choose one authoritative current result. Preserve the correction in a short “what changed” note or appendix. If authority cannot be resolved, state the conflict and mark the conclusion inconclusive.

### 6. Version conflict across a report bundle

The master page says a correction landed; a detail page says it is absent. One table uses the corrected referee while another intentionally keeps the old one.

Repair: build every reader-facing page from the same manifest or explicitly label superseded pages. Never make the reader merge incompatible versions mentally.

### 7. Self-certifying rhetoric

Words such as `honest`, `exact`, `verbatim`, `decisive`, `proof`, and `not hidden` are repeated to establish trust.

Why it fails: the writer is rating its own evidence instead of describing it. Repetition can also conceal that the reference is not independent or the scope is narrow.

Repair: delete the self-rating and state the observable fact, provenance, counterexample, or limitation once.

### 8. Cinematic headings and improvised terminology

Examples include `the money plot`, `the alignment saga`, `the honest edge`, `owned surfaces`, `clear runway`, or dense compounds such as `warm-instance offline-near-line gate`.

Why it fails: these phrases are neither established technical terms nor literal explanations. The reader must decode the author's metaphor before reaching the result.

Repair: name the subject and action: `Comparison of the two path strategies`, `Sensor alignment error`, `What the current experiment did not test`, or `The controller can now be modified locally`.

### 9. Causal overreach

Phrases such as `this proves`, `the whole story`, `the law`, `fundamental`, or `exactly why` close off alternatives that the experiment did not eliminate.

Repair: separate three statements:

1. what changed;
2. the mechanism consistent with that change;
3. alternative explanations or the experiment needed to distinguish them.

Use `caused` only when the design supports causality. Otherwise use `is consistent with`, `suggests`, or a concrete ablation result.

### 10. Cheap, free, or one-line integration claims

The report assumes an upstream model, calibrated signal, future trajectory, or accurate derivative already exists and calls the downstream module “free.”

Repair: turn the hidden assumption into a dependency. Include its availability, accuracy, latency, and validation cost. Marginal compute is not total engineering or scientific cost.

### 11. Option hoarding

Every failed method becomes future work. The report recommends more tuning, more data, another model, and another integration path without a stopping condition.

Repair: distinguish current disposition from revisit condition:

- `Keep now because ...`
- `Drop for this release because ...`
- `Freeze; reconsider only if ...`
- `Inconclusive because X is missing; run this one bounded test.`

Do not require `KEEP / DROP / INCONCLUSIVE` in documents that are purely explanatory. Use it when the report exists to choose a method, approve deployment, or allocate further work.

## Calibrate the conclusion

Use the strongest conclusion supported by both the evidence and the counterevidence:

| Evidence state | Decisive but calibrated conclusion |
|---|---|
| Implementation exists, no evaluation | `Implemented; performance is untested.` |
| Positive cases only | `Detects the observed positive events; false-action risk is unknown.` |
| Proxy improved | `The proxy improved; the target capability was not measured.` |
| Offline replay only | `Useful for offline regression; pre-execution use is untested.` |
| Simulation only | `Improved in simulation; hardware effect is unknown.` |
| A critical acceptance criterion failed | `Do not deploy in the current form.` |
| Evidence conflicts across versions | `Inconclusive until one authoritative build is regenerated.` |
| No option meets the requirement | `Drop the current options or revise the requirement explicitly.` |

`Inconclusive` is a conclusion, not an invitation to expand without limit. State the missing fact, the one smallest test that could resolve it, and the stopping rule after that test.

## Editing workflow

1. **Write the current conclusion in one literal sentence.** Include its scope: “On prerecorded data…”, “In simulation…”, or “On the tested hardware…”.
2. **Attach evidence and counterevidence.** Do not make the reader travel from the executive summary to the limitations section to discover a result is unusable.
3. **Resolve authority.** Remove superseded numbers from the main narrative or label them historical.
4. **Separate now from later.** Current disposition comes before optional future directions.
5. **Split document roles.** Keep the report; move the tutorial, gallery, audit log, and reproduction ledger when they interrupt the decision.
6. **Rewrite headings and sentences.** Replace badges, noun stacks, metaphors, slash chains, and parenthetical chains with actors, actions, conditions, and consequences.
7. **Run a contradiction sweep.** Search for `validated`, `delivered`, `ground truth`, `trustworthy`, `safe`, `complete`, and `viable`; compare each occurrence with later failures and limitations.
8. **Run the reader test.** The reader should be able to name the result, evidence, strongest counterexample, current decision, and revisit condition without opening another page.

## Sentence and heading checks

Use these after the claim logic is correct:

- **Actor-action test:** can the reader identify who or what did the action? Replace status fragments with a finite verb.
- **Noun-stack test:** if three or more nouns or compound modifiers can relate in several ways, expand them into a clause. `recorded-path safety replay gate` might mean a gate for recorded paths, a safety gate implemented by replay, or a replay used to test another gate.
- **Dash and parenthesis test:** dashes and parentheses should add detail, not carry the only explanation of cause, contrast, scope, and exception in one sentence. Split competing logical relations.
- **Causal-connector test:** every `because`, `therefore`, `so`, `proves`, and `which is why` must be supported by the experimental design. A plausible story is not a measured mechanism.
- **Heading test:** a reader scanning only headings should see subjects and results, not a sequence of slogans, trust claims, or suspense cues.
- **Badge test:** labels such as `PASS`, `DELIVERED`, or `BLOCKED` need a sentence explaining the tested criterion and the remaining consequence.
- **Acronym and local-term test:** distinguish established terminology from names invented for one report. Define useful local names once; delete decorative ones.

## Anonymized examples

### Positive-only evaluation

Before:

> The release detector is validated end to end: 18/18 releases detected with zero false positives.

After:

> The detector fired in all 18 recorded release episodes. The dataset contains no stable-hold episodes, so it cannot estimate premature-release risk. Do not connect it to automatic opening until negative trials pass a frozen test protocol.

中文：

> 检测器在 18 段最终发生释放的录像中都触发了。不过数据中没有“继续稳定持握、不应释放”的负例，因此目前无法估计误释放风险。在按固定方案补充负例测试之前，不应接入自动开夹。

### Replay presented as prediction

Before:

> The simulator is viable today as a warm-instance near-line execution gate.

After:

> The simulator replayed recorded trajectories offline. It did not simulate candidate trajectories before execution, and it rejected one known-valid event. Use it for offline regression only until candidate simulation and the false rejection are fixed.

中文：

> 目前只验证了对既有轨迹的离线回放，还没有验证执行前的候选轨迹仿真，而且一个已知有效事件被误判。因此它现在只能用于离线回归检查，不能作为在线执行门控。

### Proxy presented as the target capability

Before:

> Position is trustworthy across all items; median rendered-mask overlap is 0.78.

After:

> Median rendered-mask overlap was 0.78. This measures image-overlay agreement, not position error. Position accuracy remains unknown for items without an independent pose reference.

中文：

> 渲染轮廓与图像分割的重合度中位数为 0.78。这个指标只能说明图像上的轮廓一致性，不能直接代表位置误差；没有独立位姿真值的物体仍无法判断位置精度。

### A hidden dependency called free

Before:

> Future reach is already computed upstream, so dynamic ergonomic scoring is effectively free.

After:

> This design is inexpensive only if the deployed pipeline already produces an accurate future reach in time for the decision. This report did not verify that output, its latency, or its error, so reach prediction remains an additional dependency.

中文：

> 只有在现有系统能够及时、准确地输出未来伸手轨迹时，这部分计算才可能便宜。本报告没有验证该输出是否已经可用，也没有测量延迟和误差，因此未来轨迹预测仍是一项额外依赖。

### Improvised metaphor and noun stack

Before:

> The controller stack and simulator are now owned surfaces with clear runway for the hardware-gated policy arm.

After:

> The team can now modify both the controller and simulator. Training and hardware tests remain blocked until the new sensor mount is installed and calibrated.

中文：

> 目前已经可以修改控制器和模拟器，但训练与实机测试仍需等待新传感器支架安装并完成标定。

### Polite indecision

Before:

> Method B remains a promising candidate and could be revisited as more data become available.

After:

> Do not use Method B for the current release: it exceeded the preset latency limit in 9 of 12 trials. Reconsider it only if a new implementation meets the same limit on the frozen test set.

中文：

> 当前版本不采用方法 B：12 次测试中有 9 次超过预先设定的延迟上限。只有新实现能在同一份冻结测试集上达到该上限时，才重新评估。
