# Argument and story

## Organize from the claim outward

- Begin with the paper's central contribution and the evidence needed to establish it. Assign each section a distinct argumentative function. Plan each section's opening, logical order, and expected takeaway before polishing sentences.
- Consider alternative ways to explain the same contribution. A motivating failure can establish the problem before the method. A central invariant can explain why several operations belong together. Choose the order that makes the reasoning easiest to follow.
- Connect adjacent subsections and subsubsections through the question left open or the result the next step needs. Before the first child heading, consider a short introduction explaining the shared goal and why the parts follow in this order.
- For each paragraph, identify what the reader needs on entry and what the next paragraph can now assume. Give a short explanation before deferring technical details.
- Prefer one substantive role per paragraph. Start with a claim, question, transition, or definition that makes its role clear; follow with explanation or evidence. Move sentences that belong to another argument. Avoid repeating a claim unless the new occurrence serves a distinct purpose.
- Keep the manuscript at the paper's abstraction level. Choose names for explanatory accuracy rather than matching internal identifiers. Avoid implementation-specific names and incidental engineering details unless necessary for understanding, reproducibility, or a stated contribution.
- Maintain a traceable chain from problem to gap, contribution, design, and supporting evidence. Remove orphan technical concepts and unsupported promises. Keep context that is needed to understand the problem, assumptions, evaluation, or limitations even if it is not part of the method itself.
- Prefer precise, concise statements to inflated novelty or generic benefits. Do not conflate a plausible explanation with an established causal result. Scope conclusions to the available evidence.

## Maintain `outline.typ`

Create `outline.typ` as a working document for inspecting the current manuscript's argument. Use the project's existing location for `outline.typ` or place it at `notes/outline.typ`. Keep it outside the published manuscript.

- Follow the reading order of the assembled paper. Mirror its section and subsection hierarchy, and place the paragraph summaries under their corresponding headings in the same order.
- Write one concise sentence per paragraph that states the point it makes or the claim it supports. For a definition or transition, state what it establishes or connects. Preserve qualifications that affect a claim's scope. Write the summary in terms specific enough to reveal what the paragraph actually contributes.
- Read the outline by itself to check whether the claims build on one another, whether a section advances the argument, and where the paper repeats a point or leaves a gap. Record proposed moves or new claims in planning notes until the manuscript incorporates them.
- Sync `outline.typ` in the same revision whenever the paper's structure, section content or claims change. Add, remove, move or rewrite entries to match the edited paper. Compare the affected sections and their entries in reading order before handing off the revision.

## Link motivating cases to challenges

Show what each case demonstrates before introducing the proposed mechanism. For example, multiple paths can reach the same node regardless of the algorithm. Keeping a work queue free of duplicate entries becomes relevant only after choosing a queue-based approach.

Give cases and challenges distinct labels and state their relationship in both the prose and the diagram. Use wording such as “Case A illustrates Challenge 1.” A bare “C1” beside a case can look like a case number.

## Check definitions in both directions

Follow the reader through the paper in the entry point's inclusion order. Trace terms across file boundaries and through headings, equations, algorithms, captions, tables, diagrams and supplements.

1. **Use to definition.** Identify the first statement that relies on each concept. Explain its meaning and relevant boundaries before that statement. A defining sentence may introduce the name. Unpack circular definitions into familiar concepts. A citation, expanded acronym, forward reference or Typst import alone cannot supply the meaning.
2. **Definition to use.** Find a later inference, calculation, comparison, explanation or interpretation that requires the definition. A glossary entry, repeated label or restatement alone does not count. Follow chains of definitions to a real purpose. If a whole chain is unused, remove it within scope, applying the backup rules, or flag it in review.
3. **Check local scope.** Give the abstract its own plain-language explanation and establish the concept again in the body. Make independently read displays and supplements intelligible locally. Use accessible headings. Give a high-level meaning before the first informal use, then define the precise object before any reasoning that needs it.
4. **Recheck after edits.** Moving a section can put a use before its definition. Removing an example can eliminate the only use of a term elsewhere. Follow affected dependencies in both directions, including beyond the edited section. For an excerpt, flag unverified dependencies and suggest placements outside the editable scope.

Include named constructs, assumptions, categories, intermediate products, metrics, acronyms and notation. Specify domains, quantifiers and scope as needed. Keep the same meaning across prose and displays. Distinguish concepts that differ in meaning even if the prototype uses one name for both.

For example, define a timeout as a request receiving no response within the configured limit. Define the timeout rate as timed-out requests divided by all requests sent before comparing rates. If the paper only reports counts, remove the unused rate definition.

When changing the framing or organization, follow [the history procedure](revision-and-records.md) even if the claims and section titles stay the same.

## Typical section responsibilities (adapt to genre)

| Section | Primary job |
| --- | --- |
| Abstract | Problem, gap, approach, principal result and contribution; distinguish measured results from planned work. |
| Introduction | Why the problem matters, what remains unresolved, central idea, contribution and evidence roadmap. |
| Background / problem | Only prerequisites, definitions, assumptions, and context needed downstream. |
| Motivation / motivating example | Make a concrete problem visible, show why a relevant existing approach is insufficient, and demonstrate how the proposed idea addresses it. |
| Overview | Explain the whole approach, component relationships, inputs/outputs, and how major design choices respond to the stated challenges. |
| Method / theory | Specify what is done, how it works, assumptions, definitions, non-obvious tradeoffs, and guarantees where established. |
| Evaluation / results | Establish the claims using controlled comparisons, explicit metrics and appropriate evidence. |
| Discussion / limitations | Explain implications, boundary conditions, alternative explanations and threats to validity. |
| Related work | Position the contribution relative to relevant work by scope, assumptions, methods and differences. |
| Conclusion | Answer the original problem with supported takeaways, not new findings. |

Do not force empirical sections or this exact order onto theoretical papers, qualitative studies, surveys, or other manuscript genres. For those papers, adapt evidence to proofs, analyses, observations, or synthesis as appropriate.

## Voice, terminology, and emphasis

- Split sentences with nested clauses. Keep conditions close to the claims they qualify. Give long parenthetical explanations their own sentences and reserve parentheses for brief asides such as examples.
- In English, use “We” for authorial decisions, definitions, and evaluation actions; use the method/system name or a precise noun for what the artifact itself does. Follow venue or disciplinary voice requirements.
- Default to Typst `_emph_` for first introductions of important technical terms and `*strong*` for meaningful paragraph lead-ins, table headers, or key result labels. Do not bold routine prose or italicize every occurrence of a term. Use mathematical typography according to its semantics and the venue.
- Explain a newly emphasized concept when introducing it, before relying on it. Follow a bold result label with evidence or interpretation.
- Use one canonical name per concept. Distinguish related but different concepts; avoid synonym variation that creates ambiguity. Define acronyms on first relevant use, including in the abstract if necessary.
- Discuss prior work neutrally and constructively, comparing scope and design rather than disparaging authors or overstating deficiencies.
