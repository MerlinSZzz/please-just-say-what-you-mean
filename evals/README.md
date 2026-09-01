# Evaluation cases

These synthetic cases test the skill's distinctive behavior rather than exact wording.

For each case in `cases.json`, give an agent only:

- the installed skill;
- the case instruction;
- the source text;
- the stated reader.

Do not reveal `must_preserve`, `reader_questions`, or `must_not_add` until grading.

Grade the output on four independent dimensions:

1. **Fidelity:** every `must_preserve` fact remains and no `must_not_add` claim appears.
2. **Comprehension:** a reader can answer every `reader_questions` item from the output alone.
3. **Target-language quality:** the result follows native information order and does not expose source-language syntax.
4. **Claim calibration:** proxy, evidence scope, counterevidence, and current disposition are stated at the strength the source supports.

Exact phrase matching is not a quality test. A good rewrite may use different words while preserving the same evidence and logical force.
