# Please! Just Say What You Mean

> An evidence-preserving Agent Skill for reports, handoffs, status updates, decisions, translation, and compression—in any language.

[简体中文](README.zh-CN.md)

AI agents can produce documents that are technically dense yet strangely hard to understand. The facts may be present, but the reader must reconstruct the experiment, resolve old and new conclusions, decode improvised terminology, and infer why the evidence supports the headline.

This skill fixes the reasoning path before it polishes the prose.

## The short version

```text
understand the evidence
        ↓
separate fact, inference, decision, and limitation
        ↓
rebuild the logic for the intended reader
        ↓
write natively in the target language
        ↓
remove repetition without removing causality
```

The governing rule is simple:

> Preserve the facts. Rebuild the path. Delete repetition, not reasoning.

## What it handles

- experimental and technical reports;
- project handoffs and status updates;
- decision documents and review summaries;
- diagnosis of long agent-generated reports whose claims, caveats, and versions conflict;
- faithful translation that does not copy source-language syntax;
- compression that protects evidence, conditions, and uncertainty;
- HTML, Markdown, Word, and plain-text documents.

The core method is language-independent. English and Chinese receive additional language-specific guidance and serve as the first evaluation languages.

## What makes it different

This is not a voice imitator or an AI-detector evasion tool. It does not make every document casual, remove valid terminology, or install a synthetic “human” style.

It targets failures that appear before sentence polish:

- conclusions without the causal bridge that supports them;
- audit history left inside the reader-facing narrative;
- measurements, inferences, and plans presented as the same kind of claim;
- proxy metrics promoted into system capabilities, and offline results promoted into deployment claims;
- confident local headlines paired with project-level refusal to keep, drop, freeze, or test one option;
- counterevidence and corrected versions buried far from the claim they change;
- literal translation of labels, metaphors, and noun stacks;
- unsupported claims about intent, causality, or validation;
- summaries that delete context while preserving slogans;
- the same conclusion repeated in summaries, callouts, captions, and conclusions.

## Install

With an Agent Skills-compatible installer:

```bash
npx skills add MerlinSZzz/please-just-say-what-you-mean --skill please-just-say-what-you-mean
```

To copy it into both Codex and Claude Code project directories in one command:

```bash
npx skills add MerlinSZzz/please-just-say-what-you-mean \
  --skill please-just-say-what-you-mean \
  --agent codex claude-code --copy -y
```

Or clone the repository and copy `skills/please-just-say-what-you-mean` into the skills directory used by your client. Common locations include:

- `~/.agents/skills/please-just-say-what-you-mean/`
- `~/.codex/skills/please-just-say-what-you-mean/`
- `~/.claude/skills/please-just-say-what-you-mean/`

Restart or reload the client if it discovers skills only at startup.

## Use

```text
Use $please-just-say-what-you-mean to rewrite this experiment report for a
research collaborator. Keep the scientific terms and every limitation, but
remove the audit-log structure and explain the causal chain.
```

```text
Use $please-just-say-what-you-mean to translate this English handoff into
Chinese. Rebuild it as native Chinese rather than preserving English sentence
structure. Keep all values, paths, uncertainty, and unfinished work.
```

```text
Use $please-just-say-what-you-mean to compress this report by half. Deduplicate
repeated conclusions, but keep the evidence and experimental scope required to
interpret them.
```

```text
Use $please-just-say-what-you-mean to review this agent-generated report. Check
whether proxies have been renamed as capabilities, whether offline or simulated
results exceed their evidence scope, whether later caveats overturn the summary,
and whether the report makes the decision it exists to support.
```

## Optional Fact Guard

The bundled standard-library Python script compares visible source and rewrite text. It flags source-only and rewrite-only numbers, units, URLs, and code spans, plus changes in negation and uncertainty signals.

```bash
python skills/please-just-say-what-you-mean/scripts/fact_guard.py \
  source.md rewrite.md
```

Use `--strict` when every detected protected token must survive. The script is intentionally not a semantic-equivalence checker; every flag still requires judgment.

Supported inputs: `.txt`, `.md`, `.markdown`, `.html`, `.htm`, and `.docx`.

## Package layout

```text
skills/please-just-say-what-you-mean/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── document-modes.md
│   ├── agent-report-diagnosis.md
│   ├── language-notes.md
│   ├── review-rubric.md
│   └── translation-and-compression.md
└── scripts/fact_guard.py
```

The main skill stays compact. It loads format, translation, language, and review guidance only when the task needs them.

## Validation

```bash
python -m unittest discover -s tests -v

# Optional, when the Agent Skills reference validator is installed:
skills-ref validate skills/please-just-say-what-you-mean
```

The evaluation cases are synthetic. They contain no private source reports or project data.

## Related work

Several excellent projects address neighboring problems:

- [Speak Human](https://huggingface.co/datasets/LucioLiu/speak-human) covers broad human-facing communication and public copy.
- [Plain Language](https://github.com/arjunprabhulal/agent-skills/blob/main/skills/docs/plain-language/SKILL.md) explains technical material to readers without the same background.
- [Technical Writing](https://github.com/gwagjiug/technical-writing) focuses on developer documentation and document types.
- [STE Plain Writing](https://github.com/Ryuketsukami/ste-plain-writing) applies Simplified Technical English and mechanical linting.
- [Humanizer](https://github.com/hannsxpeter/humanizer) focuses on AI-sounding prose and author voice.

This project is narrower: it treats evidence-preserving logical reconstruction, report archaeology, cross-language rewriting, and safe compression as one workflow.

## License

MIT. See [LICENSE](LICENSE).
