# Document modes

Select the document's job before choosing its outline. Do not force every task into the same report template.

## Experimental or research report

The reader usually needs:

1. the question or purpose;
2. the data and experimental setup;
3. the main result;
4. the mechanism or evidence behind the interpretation;
5. the experimental scope and limitations;
6. the next experiment or decision.

State explicitly when evidence comes from prerecorded data, simulation, offline replay, a proxy label, or a model treated as ground truth. Say which real-world interaction or validation has not yet happened. Do not convert algorithmic validity into system-level or human-subject validity.

Put method detail near the result it explains. Move exhaustive provenance, parameter listings, and reproduction commands to an appendix when they interrupt the main argument.

If the report exists to select a method, approve deployment, or allocate more work, end with a current disposition and a revisit condition. `Inconclusive` is acceptable when it names the missing evidence and one bounded test; it should not become permission to keep expanding the method set.

## Handoff document

Lead with the current state, not the history of how the work unfolded. Include:

- what now works and the evidence for it;
- what remains incomplete or uncertain;
- the exact artifacts, paths, versions, or commands the next person needs;
- decisions already made and decisions still open;
- the next action, owner, and dependency when known.

Do not hide unfinished work behind labels such as “mostly complete.” Name the remaining condition.

## Status update

Use the smallest useful shape:

- current outcome;
- material change since the last update;
- verification performed;
- remaining risk or blocker;
- next action.

Do not repeat background that the intended reader already has. Do not declare a task complete because implementation finished if verification remains.

## Decision document

State:

- the decision or recommendation;
- the evidence and assumptions supporting it;
- the important tradeoff or rejected alternative;
- the condition that would cause the decision to be revisited.

Distinguish a selected option from a scientifically established truth.

Do not preserve every option as “promising.” State what is selected now, what is rejected or frozen for the present decision, and what new evidence would justify reopening it.

## Conversational reply

A reply in chat is the shortest document mode and the one where compression does the most damage.
It has no headings, no abstract, and no second reading. The reader holds only what is on screen.

- Answer the question that was asked, in its own terms, before adding context.
- Name every referent in full. A reply cannot rely on a heading two screens up to say what
  "those three" or "the second option" points at.
- When correcting something stated earlier, state the correction and the corrected value in one
  sentence. Do not narrate the error.
- When reporting a measurement, give the quantity, the unit, the denominator, and what the number
  is a measurement *of*, in the same sentence.
- When asking the reader to decide, state three things explicitly: what is being decided, what the
  options are, and what changes materially under each option. Name a recommendation and say it is
  the default if no answer comes.
- Distinguish an approximate check from the project's real procedure. Say which one produced each
  number and what the approximation omitted.
- Keep an ordinary register. Brevity is not an excuse for clipped words, invented abbreviations, or
  metaphor standing in for a technical operation.

## Review or audit

Separate findings from fixes. Rank issues by the harm they cause to comprehension or correctness, not by how unusual the wording looks. Quote only enough source text to identify the issue.

When the audit trail is itself required, keep it chronological in a dedicated section. The reader-facing explanation should still state the current conclusion directly.

For long agent-generated reports, use [agent-report diagnosis](agent-report-diagnosis.md) to check proxy escalation, evidence-scope jumps, hidden counterevidence, conflicting authoritative versions, and decision avoidance.

## Format-aware handling

The skill governs meaning and prose. Preserve format-specific behavior:

- **Markdown:** keep useful heading levels, links, code fences, tables, and frontmatter valid.
- **HTML:** preserve semantic structure, anchors, media references, accessibility text, and responsive readability. Do not rewrite CSS or JavaScript unless the task includes presentation changes.
- **Word:** preserve styles, captions, cross-references, comments, and tracked changes according to the user's request. Use document-specific tooling when required.

Do not flatten a structured document into plain text merely to rewrite its prose.
