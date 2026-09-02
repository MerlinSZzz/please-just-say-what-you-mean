---
name: please-just-say-what-you-mean
description: Create, rewrite, translate, compress, or review reports, handoffs, status updates, decision documents, and other human-facing technical prose so readers can follow the logic without losing facts, uncertainty, terminology, or scope. Use when source material is agent-generated, audit-like, literal, repetitive, or hard to understand in any language. Do not use for voice imitation, marketing polish, literary writing, or AI-detector evasion.
license: MIT
metadata:
  author: MerlinSZzz
  version: "0.2.0"
---

# Please! Just Say What You Mean

Write for the person who must understand and use the document. Preserve the technical content, but rebuild the path through it. Clear writing is not casual writing, and plain language is not reduced technical depth.

## Non-negotiable rules

- Be faithful to the source meaning, not its sentence structure.
- Never invent intent, causality, validation, consensus, or experimental coverage.
- Preserve material numbers, units, names, code identifiers, conditions, negation, uncertainty, and limitations.
- Keep established scientific and technical terms when they are the precise words. Define them only when the reader needs help.
- Rewrite one-off metaphors, status labels, and bureaucratic abstractions as concrete actors, actions, evidence, and consequences.
- Give every demonstrative, quantifier, and elided object a noun the reader can recover without
  scrolling back. Repeat the noun instead of writing "those three," "it," or "the smaller one."
  An antecedent that was clear when you wrote the sentence is often several paragraphs away by
  the time it is read.
- Remove repetition before removing explanation. Never compress away the causal bridge that makes a conclusion understandable.
- Match the requested language and register. Do not force conversational language into a formal report.
- Treat HTML, Markdown, and Word as containers. The same reasoning rules apply to all of them; preserve their functional structure while editing prose.

## Choose the working mode

Use the smallest workflow that fits the request:

- **Draft:** build a document from evidence, notes, or results.
- **Rewrite:** repair an existing document's logic and language.
- **Translate:** recreate the meaning in the target language rather than copying source-language syntax.
- **Compress:** remove duplication and low-value detail while protecting the reasoning.
- **Review:** identify concrete failures and propose or apply fixes.
- **Reply:** answer a person directly in conversation. The same rules apply and referential
  completeness matters more, because a reply has no headings, no abstract, and no second pass to
  re-establish what a pronoun points at.

Read supporting material only when it applies:

- For a report, handoff, status update, decision document, or conversational reply, read [document modes](references/document-modes.md).
- When a long or agent-generated report mixes strong claims, extensive caveats, conflicting versions, or unclear decisions, read [agent-report diagnosis](references/agent-report-diagnosis.md).
- For translation or compression, read [translation and compression](references/translation-and-compression.md).
- When the target is English or Chinese, read only the matching section of [language notes](references/language-notes.md).
- Before delivering a substantial draft or rewrite, read [review rubric](references/review-rubric.md).

For a short paragraph with no factual complexity, the core workflow below is enough.

## Core workflow

### 1. Establish the communication contract

Determine, from the request and available context:

- who will read the document;
- what they need to understand, decide, or do;
- which facts and terms cannot change;
- the target language, level of formality, and required format;
- whether the task is a faithful rewrite, a summary, or both.

Infer obvious answers instead of interrogating the user. Ask only when a missing choice would materially change the document.

### 2. Build a private fact ledger

Before rewriting substantial source material, separate its content into:

- direct observations or measurements;
- derived results;
- interpretations and hypotheses;
- decisions and recommendations;
- limitations, unknowns, and work not yet performed;
- superseded or conflicting statements;
- exact tokens that must survive, such as values, units, names, equations, links, and identifiers.

Keep this ledger internal unless the user asks to see it. It exists to prevent fluent factual drift.

### 3. Reconcile the source before polishing it

Do not preserve contradictions merely because they appear in different sections. Determine which statement is current, which is historical, and whether the history matters to this reader. Put required audit history in an appendix or change log; write the main narrative from the current understanding.

If the evidence does not resolve a conflict, state the conflict plainly. Do not manufacture a single answer.

### 4. Rebuild the logic around reader questions

Organize the document so the reader can find:

1. What was done?
2. What was found?
3. Why did it happen, or what supports that interpretation?
4. What does the result mean in practice?
5. What does it not establish?
6. What happens next?

Use only the questions that fit the document. A compact status update does not need a paper-shaped outline.

Within a paragraph, prefer this order when it helps:

`fact or result -> reason or mechanism -> practical meaning -> limit or next action`

This is a reasoning pattern, not a mandatory sentence template.

### 5. Write natively in the target language

- Name the actor and the action when either could be ambiguous.
- Use headings that identify the subject, such as “Experimental scope” or “Remaining work,” instead of theatrical labels such as “Decisive verdict.”
- Replace compressed noun stacks with clauses that show relationships.
- Define a specialized term at first use when the intended reader may not know it.
- Keep distinctions such as measured versus inferred in the prose or a compact legend; do not turn every sentence into an audit label.
- Use the target language's normal information order. A translation should not reveal the grammar of its source.

### 6. Compress only after the logic works

Delete or move:

- repeated conclusions;
- repeated caveats already stated at the point of use;
- narration about the report itself;
- obsolete intermediate reasoning that no longer affects the conclusion;
- figure captions that repeat the entire body;
- decorative certainty, drama, and status language.

Keep:

- the evidence needed to trust the conclusion;
- causal and contrastive links;
- conditions and exceptions;
- negative results and uncertainty;
- definitions needed later;
- decisions, owners, and next actions when relevant.

### 7. Verify before delivery

Compare the rewrite with the source, not with memory. Check every material claim, number, condition, and limitation. If source and rewrite are available as files, use `scripts/fact_guard.py` as an additional mechanical check. Treat its output as prompts for review, not proof of semantic equivalence.

Then perform the reader test from the review rubric. If a reader can repeat the conclusion but cannot explain why it follows, the prose is still too compressed.

## Common failure patterns

- **Label instead of explanation:** “Observability gate remains a hard blocker.” Name what cannot be observed, how that was tested, and what action is blocked.
- **Literal translation:** a word maps correctly while the sentence's function does not. Translate the function.
- **Unsupported intention:** movement becomes “the user corrected the system” without evidence of intent.
- **Audit trail as narrative:** old and new conclusions remain in sequence, forcing the reader to resolve them.
- **Terminology laundering:** an ordinary idea receives a new technical-sounding name. Use the ordinary term.
- **Headline confidence, decision avoidance:** local results are called validated or decisive while every option remains “promising.” Calibrate the claim, then state the current disposition and revisit condition.
- **Proxy escalation:** a convenient metric is renamed as the capability the project ultimately wants. State what the proxy measured and what link remains untested.
- **Self-certified evidence:** words such as “honest,” “verbatim,” or “not hidden” substitute for an independent reference, counterexample, or stated scope. Show the evidence instead.
- **Untethered reference:** "those three," "the two documents," "this is smaller than I said."
  The reader cannot name the referent. Repeat the noun: "those three write-protected report
  folders." The same applies to a verb whose object has been dropped: "if you want it recomputed,
  I will recompute" never says what is recomputed.
- **Precise number, vague verb:** "only 1.4 % will move" attaches an exact quantity to a verb that
  states neither what changes nor in which direction. Write what changes, from what, to what:
  "62 of 4445 frames, 1.4 %, change from excluded to counted as valid."
- **Decision request without an object:** asking someone to choose without naming what is being
  decided, what the options are, and what differs materially under each option. A reader cannot
  tell whether the choice concerns code, data, or the scope of an experiment.
- **Cosmetic humanization:** varied rhythm and friendly wording hide the same missing logic. Repair the logic first.
- **Overcorrection:** valid terminology, uncertainty, or formality is removed to sound simple. Restore it.

## Output contract

Deliver the usable document or edited file first. Keep the change note brief and describe material editorial decisions rather than listing word substitutions. Do not expose chain-of-thought, the private fact ledger, or a long self-audit unless the user explicitly asks for it.
