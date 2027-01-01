# Style and presentation

*Layer: Style and presentation requirement (CS/technical papers). These rules improve readability, clarity, and consistency. Unlike academic requirements, reviewers should report violations as **optional refinements** unless they cause ambiguity, hide assumptions, or risk misinterpretation.*

## Paragraph and section flow

- Give every paragraph one readily identifiable topic sentence, usually at the start. Group the explanation and evidence for that point together. Split paragraphs when the point changes. Read the topic sentences in sequence to check whether the argument is clear, and keep transitions that show how each point follows.
- Keep the subject stable while tracing an entity through a process. When the subject changes, show how the next step uses the preceding result. Split sentences that jump between several actors or stages.
- Connect adjacent subsections and subsubsections through the question left open or the result the next step needs. If the headings hide the relationship, especially when the second part fixes a limitation of the first, consider a short lead-in before the first subsubsection explaining the sequence. If the first part sets up everything that follows, consider moving it into the subsection opening without its own heading.
- Decide up front which details can be omitted. Avoid tangents that might lead readers outside the field to infer unrelated claims. Keep implementation details only where they serve understanding, reproducibility, or a stated contribution. Choose names for explanatory accuracy.
- **Method examples placement:** Put all method examples together at the end of the subsection they illustrate, after all its steps and subsubsections. Introduce the concepts earlier and make the specification understandable without the examples. Keep a separate motivating example in the motivation.
- **Comparable experiments order:** Present comparable experiments in a consistent sequence, such as task, dataset, metric, then result. Keep the order of datasets and metrics consistent across experiments. Present shared details once and use the same sequence for task-specific differences. Use a compact itemized list for compared methods/variants when clearer than a long paragraph.
- **Result paragraph opening:** Open each substantive result paragraph with the direct answer or comparison outcome, then give the key quantitative evidence, table/figure reference, relevant exceptions, and bounded interpretation. Do not open with repeated setup, motivation, or an inventory of table cells.
- Put broader implications and renewed motivation in Discussion, not Results.

## Prose, voice, and tone

- Prefer precise, concise prose to vague filler or generic phrasing.
- Use adjectives sparingly. Prefer a clause that states what a property means, when it holds, or how it was measured. Use an adjective only after the text has explained the property and its basis.
- Keep conditions that determine correctness close to their claims. State the general behavior first and introduce special cases where they arise. Drop defensive qualifiers that make a general rule sound narrower than it is. Split deeply nested clauses and give long parenthetical explanations their own sentences.
- In English, use "We" for authorial decisions, definitions, and evaluation actions; use the method/system name or a precise noun for what the artifact itself does. Follow venue or disciplinary voice requirements.
- Discuss prior work neutrally and constructively, comparing scope and design rather than disparaging authors or overstating deficiencies.

## Terminology, acronyms, and emphasis

- Use one canonical name per concept across headings, prose, formulas, captions, and diagram labels. Define a short form before alternating it with the full name. Check that dropping a qualifier cannot confuse the proposed concept with an existing one. Define acronyms on first relevant use, including in the abstract if necessary.
- Use italics sparingly for first introductions of important technical terms and bold text for meaningful paragraph lead-ins, table headers, or key result labels. Do not bold routine prose or italicize every occurrence of a term. Follow format and venue typography conventions.
- Explain a newly emphasized concept when introducing it, before relying on it. Follow a bold result label with evidence or interpretation.

## Formulas, notation, and display presentation

- Prefer prose for simple conditions and interpretations. Use formulas when readers need to inspect dependencies, reproduce calculations, or reuse relations. Explain what each formula means.
- Keep recurring notation short, unambiguous, and consistent within scope. Use indices to distinguish source and destination when their values can differ. Reuse the same symbol to show that a rule preserves identity. Avoid crowded subscripts and superscripts when a distinct shorthand clarifies a fixed-index quantity.
- Choose table row/column orientation and ordering to make central comparisons easy. Keep paired values close, group comparable metrics, use consistent precision and units, and show improvement direction when not obvious. Define abbreviations and special marks. Avoid excessively wide tables; split only if it improves the argument.
- Keep captions concise while identifying what is compared and the setting or metric when needed. Prefer `Runtime comparison across workloads` to `Performance results`; do not turn the caption into a full results paragraph.
- Set table notes in smaller, legible text directly below the table and keep them grouped with it. Keep symbol explanations, exceptions, and footnote definitions out of the caption.
- Add textual descriptions or accessible alternatives for displays as appropriate to the medium and venue.
