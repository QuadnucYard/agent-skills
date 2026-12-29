# Argument and story

## Organize from the claim outward

- Begin with the paper's central contribution and the evidence needed to establish it. Assign each section a distinct argumentative function. Plan each section's opening, logical order, and expected takeaway before polishing sentences.
- For a method paper, pinpoint the difference from the closest prior approach. Treat it as the answer and work backward to a question that matters even to readers who have never heard of the method. Check the gap against prior work. A question that presupposes the proposed mechanism still needs reframing.
- Tell the story in the reader's order. Show where an existing approach falls short in a concrete case and what that costs. Let the unresolved question lead to the central idea, then revisit the case to show what that idea enables. If the outline reads like a technical manual, consider other ways to connect the steps. A central invariant can explain why several operations belong together.
- Connect adjacent subsections and subsubsections through the question left open or the result the next step needs. If the headings hide the relationship, especially when the second part fixes a limitation of the first, consider a short lead-in before the first subsubsection explaining the sequence. If the first part sets up everything that follows, consider moving it into the subsection opening without its own heading.
- Give every paragraph one readily identifiable topic sentence, usually at the start. Group the explanation and evidence for that point together. Split paragraphs when the point changes. Read the topic sentences in sequence to check whether the argument is clear and keep transitions that show how each point follows.
- Decide up front which details can be omitted. Avoid tangents that might lead readers outside the field to infer unrelated claims. Keep implementation details only where they serve understanding, reproducibility or a stated contribution. Choose names for explanatory accuracy.
- Maintain a traceable chain from problem to gap, contribution, design, and supporting evidence. Preserve necessary assumptions, evaluation context and limitations. [Cut redundant material](revision-and-records.md#shorten-the-manuscript) and flag unsupported author claims for discussion.
- Prefer precise, concise statements to inflated novelty or generic benefits. Do not conflate a plausible explanation with an established causal result. Scope conclusions to the available evidence.

## Maintain `outline.typ`

Create `outline.typ` as a working document for inspecting the current manuscript's argument. Use the project's existing location for `outline.typ` or place it at `notes/outline.typ`. Keep it outside the published manuscript.

- Follow the reading order of the assembled paper. Mirror its section and subsection hierarchy, and place the paragraph summaries under their corresponding headings in the same order.
- Write one concise sentence per paragraph that states the point it makes or the claim it supports. For a definition or transition, state what it establishes or connects. Preserve qualifications that affect a claim's scope. Write the summary in terms specific enough to reveal what the paragraph actually contributes.
- Read the outline by itself to check whether the claims build on one another, whether a section advances the argument, and where the paper repeats a point or leaves a gap. Record proposed moves or new claims in planning notes until the manuscript incorporates them.
- Sync `outline.typ` in the same revision whenever the paper's structure, section content or claims change. Add, remove, move or rewrite entries to match the edited paper. Compare the affected sections and their entries in reading order before handing off the revision.

## Link motivating cases to challenges

Suppose adding one edge makes just two more nodes reachable from a source. A fresh traversal scans the entire reachable region again. Can we find every newly reachable node without rescanning the old region? Show how starting at the new edge and expanding only newly reached nodes limits the work in this case. Acknowledge that a single edge can also open up a large region.

Show what each case demonstrates before introducing the proposed mechanism. For example, multiple paths can reach the same node regardless of the algorithm. Keeping a work queue free of duplicate entries becomes relevant only after choosing a queue-based approach.

Give cases and challenges distinct labels and state their relationship in both the prose and the diagram. Use wording such as “Case A illustrates Challenge 1.” A bare “C1” beside a case can look like a case number.

## Check definitions in both directions

Follow the reader through the paper in the entry point's inclusion order. Trace terms across file boundaries and through headings, equations, algorithms, captions, tables, diagrams and supplements.

1. **Use to definition.** Introduce each concept in familiar language when setting up the problem or step it serves. Explain what it denotes and why readers will need it before reaching the detailed treatment. Supply formal definitions, notation and relevant boundaries before the first inference that needs them. Unpack circular definitions into familiar concepts. A citation, expanded acronym, forward reference or Typst import alone cannot supply the meaning.
2. **Definition to use.** Find a later inference, calculation, comparison, explanation or interpretation that requires the definition. A glossary entry, repeated label or restatement alone does not count. Follow chains of definitions to a real purpose. If a whole chain is unused, apply the [cutting guidance](revision-and-records.md#shorten-the-manuscript) within scope or flag it in review.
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

- Use adjectives sparingly. Prefer a clause that states what a property means, when it holds or how it was measured. Use an adjective only after the text has explained the property and its basis. Keep conditions close to their claims and split deeply nested clauses. Give long parenthetical explanations their own sentences and reserve parentheses for brief asides.
- In English, use “We” for authorial decisions, definitions, and evaluation actions; use the method/system name or a precise noun for what the artifact itself does. Follow venue or disciplinary voice requirements.
- Default to Typst `_emph_` for first introductions of important technical terms and `*strong*` for meaningful paragraph lead-ins, table headers, or key result labels. Do not bold routine prose or italicize every occurrence of a term. Use mathematical typography according to its semantics and the venue.
- Explain a newly emphasized concept when introducing it, before relying on it. Follow a bold result label with evidence or interpretation.
- Use one canonical name per concept. Distinguish related but different concepts; avoid synonym variation that creates ambiguity. Define acronyms on first relevant use, including in the abstract if necessary.
- Discuss prior work neutrally and constructively, comparing scope and design rather than disparaging authors or overstating deficiencies.
