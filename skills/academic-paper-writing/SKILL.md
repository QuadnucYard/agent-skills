---
license: MIT
name: academic-paper-writing
description: Draft, structure, and revise academic papers or individual sections from research notes, evidence, or existing prose. Use when developing a manuscript's argument, placing definitions before first use, or aligning claims with methods, results, and sources.
---

# Academic Paper Writing

Match the author's intended contribution, audience, language, and venue. Use the structure appropriate to the discipline and the requested deliverable.

## First read in a manuscript project

When you first read this skill for a manuscript project, read the project
instructions and add or update a short entry in the applicable `AGENTS.md`.
Direct future manuscript work to `$academic-paper-writing` and summarize the
core rules on definitions, evidence, challenge framing and review notes. If the
project is explicitly read-only, include the proposed entry in the handoff.

## Build the argument from evidence

1. **Identify the contribution.** Establish the research question, the gap that motivates it, the contribution, and the evidence available. Keep each main claim within the scope of that evidence.
2. **Frame the challenges.** Ask which obstacles would arise under any approach. For each method-specific difficulty, name the design choice that creates it. Make the case-to-challenge mapping explicit in the motivating example and its diagram. Write “Case A illustrates Challenge 1” so readers can tell what each label refers to.
3. **Outline in reading order.** For each section, identify the question it answers, the concepts it needs, and the evidence or reasoning it contributes. Use methods and results to support empirical claims, assumptions and proofs to support theoretical claims, and selection criteria and sources to support a synthesis. Connect adjacent subsections and subsubsections through the question left open or the result the next part needs. Consider introducing the shared goal and order before the first child heading at each level.
4. **Draft from the supplied material and verified sources.** Preserve the author's technical meaning when revising. Treat measured results, interpretations, and proposed explanations distinctly. Flag missing evidence, citations, or author decisions in the draft and keep related claims provisional. Never invent findings, methods, or bibliographic details.

## Define every concept before use

Readers must know what each concept means before interpreting any statement that depends on it. Use familiar language to establish the intended meaning of every technical or paper-specific concept in the text. Include named constructs, methods, entities, acronyms, variables, notation, metrics, and categories. Expanding an acronym or citing a source still leaves the paper responsible for explaining the meaning it uses.

- **Order by dependency.** Define the concepts a definition relies on first. The defining sentence can introduce and name the concept. Follow it with claims, comparisons, equations, or instructions that depend on it. Unpack circular definitions into terms the reader already understands.
- **Place the definition where it becomes necessary.** Give central concepts an accessible definition in the introduction before using them to frame the question or contribution. Define a specialized concept only where readers first need it, such as a sampling rule or metric in Methods, or a proof-specific symbol before the statement that uses it. When a high-level meaning is needed early, give that meaning locally and put the formal or operational detail before its first technical use. Keep the meanings consistent across levels of detail.
- **Make the definition precise enough for the use.** Identify what the term denotes and state any boundaries that affect interpretation. For a metric, give the population or denominator, units, and aggregation when relevant. For notation, state what each symbol denotes and its domain where needed. Use the same term or symbol for the same meaning within its scope. Introduce a distinct name or symbol when the meaning changes.
- **Account for independent reading.** Give the abstract its own short definitions, and establish terms again when first needed in the main text. Use accessible wording in the title and headings if a term would otherwise need explanation there. Give figures, tables, and independently read supplements enough local context to interpret their terms, labels, and symbols. Close the gap locally before referring readers to a longer definition elsewhere.

For example, in Methods, explain that a request counts as a timeout when it receives no response within the configured time limit. Then define the timeout rate as the number of timed-out requests divided by the total number of requests sent. Put both definitions before the first comparison that uses that rate. If the abstract needs only the main finding, express it in plain language such as “a smaller share of requests received no response within the time limit.”

## Choose prose and notation

- Split sentences with nested clauses. Keep conditions close to the claims they qualify. Give long parenthetical explanations their own sentences and reserve parentheses for brief asides such as examples.
- Prefer prose for simple conditions and interpretations. Use formulas when readers need to inspect dependencies, reproduce calculations or reuse relations. Explain what each formula means.
- Check frequent expressions for crowded subscripts and superscripts. Consider a short distinct symbol for a recurring quantity with fixed indices. State the shorthand's scope and preserve indices that distinguish varying quantities.

## Present the evaluation

- Explain why each task tests the claim and what the tasks cover together. For two tasks, explain why both are needed, whether for complementary coverage or replication. Flag missing rationale for the author.
- Present comparable experiments in the same order, for example task, dataset, metric, then result. Keep the dataset and metric order consistent across experiments.

## Annotate tables

- Set table notes in smaller, legible text directly below the table and keep them grouped with it. Keep symbol explanations, exceptions and footnote definitions out of the caption.

## Resolve review feedback

Preserve open comments. For each resolution, leave a design comment beside the affected passage stating the problem, why the revision fixes it and which alternative would reintroduce the error. Keep review IDs, checklist numbers and volatile source line numbers out of comments. Preserve the original feedback separately when needed.

## Check the draft in reading order

- Trace each concept from its first use to its definition across prose, headings, equations, captions, tables, and other material in scope. For a long draft, track the term, definition location, first dependent use, and any separately read material that needs a local definition.
- Repair gaps by defining the concept at the appropriate point, moving the dependent passage, or expressing the early point in terms already established. Recheck affected passages after moving or renaming material. If working on an excerpt, use earlier definitions only when the manuscript context establishes them. Flag any unverified dependency and give the author the proposed placement when the necessary edit falls outside the requested scope.
- Verify that each major claim follows from the evidence or reasoning presented, that results and terminology agree across sections, and that limitations qualify the conclusions they affect. Deliver the manuscript or requested passage with any unresolved issues identified separately.
