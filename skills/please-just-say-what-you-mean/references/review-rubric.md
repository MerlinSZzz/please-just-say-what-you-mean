# Review rubric

Use this rubric before delivering a substantial draft, rewrite, translation, or compression.

## 1. Factual fidelity

- Are all decision-relevant values, units, identifiers, conditions, and comparisons correct?
- Did any negation, uncertainty, limitation, or exception disappear?
- Did the rewrite add intent, causality, validation, or generality that the source does not support?
- Are old and current conclusions clearly distinguished?

Any unsupported scientific or operational claim is a release-blocking error.

## 2. Logical path

- Does each major conclusion have enough evidence and explanation nearby?
- Are cause, correlation, interpretation, and recommendation kept distinct?
- Does the order follow the reader's questions rather than the chronology of the agent's work?
- Can the reader identify what was done, what was not done, and why that matters?

## 3. Reader fit

- Is the intended reader clear from the level of explanation?
- Are unfamiliar terms defined without explaining concepts the reader already knows?
- Are headings concrete enough to predict the section's content?
- Is the main outcome visible before secondary detail?

## 4. Natural target-language prose

- Does the text follow the target language's normal syntax and information order?
- Are actors and actions explicit where ambiguity is possible?
- Did source-language metaphors or noun stacks survive as awkward calques?
- Does the document remain appropriately formal rather than becoming artificially chatty?

## 5. Useful compression

- Is each conclusion explained fully in one canonical place?
- Did summary, body, caption, and conclusion stop repeating one another?
- Were causal links preserved?
- Could detail move to an appendix instead of disappearing?

## 6. Format integrity

- Do headings, tables, lists, links, captions, code, equations, and references still work?
- For HTML, do anchors and media paths resolve and does the page remain readable at intended widths?
- For Word, are styles, tracked changes, comments, and cross-references preserved as requested?
- For Markdown, are frontmatter and fences still valid?

## Reader test

Without looking back at the source, a representative reader should be able to answer:

1. What is the main point?
2. What evidence supports it?
3. Why does that evidence lead to this interpretation?
4. What can the result not establish?
5. What decision or next action follows?

Not every document needs all five answers, but every omitted answer should be irrelevant rather than merely hard to find.

## Mechanical fact check

When source and rewrite are local files, optionally run:

```text
python scripts/fact_guard.py SOURCE REWRITE
```

Use `--strict` only when every detected number, URL, and code token must be retained. Compression often removes nonessential details deliberately. The checker finds possible omissions and inventions; it cannot judge scientific equivalence or translation quality.

Stop editing when the document is accurate, logically complete, natural for its reader, and no longer repetitive. Do not polish it into a new generic house style.
