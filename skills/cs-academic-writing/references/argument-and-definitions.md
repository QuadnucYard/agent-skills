# Argument, challenge framing, and definitions

*Layer: Academic requirement (CS/technical papers). Style and flow guidance lives in [Style and presentation](style-and-presentation.md).*

## Organize from the claim outward

- Begin with the paper's central contribution and the evidence needed to establish it. Assign each section a distinct argumentative function. Plan each section's opening, logical order, and expected takeaway before polishing sentences.
- For a method paper, pinpoint the difference from the closest prior approach. Treat it as the answer and work backward to a question that matters even to readers who have never heard of the method. Check the gap against prior work. A question that presupposes the proposed mechanism still needs reframing.
- Tell the story in the reader's order. Show where an existing approach falls short in a concrete case and what that costs. Let the unresolved question lead to the central idea, then revisit the case to show what that idea enables. If the outline reads like a technical manual, consider other ways to connect the steps. A central invariant can explain why several operations belong together.
- Maintain a traceable chain from problem to gap, contribution, design, and supporting evidence. Preserve necessary assumptions, evaluation context and limitations. Flag unsupported author claims for discussion.
- Avoid inflated novelty claims or generic benefits unsupported by evidence. Do not conflate a plausible explanation with an established causal result. Scope conclusions to the available evidence. Never invent findings, methods, or evidence.

## Link motivating cases to challenges

Separate **problem challenges** (obstacles under any approach) from **method challenges** (difficulties created by specific design choices).

Suppose adding one edge makes just two more nodes reachable from a source. A fresh traversal scans the entire reachable region again. Can we find every newly reachable node without rescanning the old region? Show how starting at the new edge and expanding only newly reached nodes limits the work in this case. Acknowledge that a single edge can also open up a large region.

Use a concrete case to expose a class of problems. Name the property shared by the cases, explain what requirement follows, then show how the design meets it.

Show what each case demonstrates before introducing the proposed mechanism. For example, multiple paths can reach the same node regardless of the algorithm. Keeping a work queue free of duplicate entries becomes relevant only after choosing a queue-based approach.

Give cases and challenges distinct labels and state their relationship in both the prose and the diagram. Use wording such as “Case A illustrates Challenge 1.” A bare “C1” beside a case can look like a case number.

## Check definitions in both directions

Follow the reader through the paper in the entry point's reading or inclusion order. Trace terms across file boundaries and through headings, equations, algorithms, captions, tables, diagrams and supplements.

1. **Use to definition.** Introduce each concept in familiar language when setting up the problem or step it serves. Explain what it denotes and why readers will need it before reaching the detailed treatment. Supply formal definitions, notation and relevant boundaries before the first inference that needs them (including inside other definitions). Unpack circular definitions into familiar concepts. A citation, expanded acronym, forward reference or source import/include alone cannot supply the meaning.
2. **Definition to use.** Find a later inference, calculation, comparison, explanation or interpretation that requires the definition. A glossary entry, repeated label or restatement alone does not count. Follow chains of definitions to a real purpose. If a whole chain is unused—or a concept is hard to explain with little overall importance—remove or flag it for cutting rather than expanding it.
3. **Check local scope.** Give the abstract its own plain-language explanation and establish the concept again in the body. Make independently read displays and supplements intelligible locally. Use accessible headings. Give a high-level meaning before the first informal use, then define the precise object before any reasoning that needs it.
4. **Recheck after edits.** Moving a section can put a use before its definition. Removing an example can eliminate the only use of a term elsewhere. Follow affected dependencies in both directions, including beyond the edited section. For an excerpt, flag unverified dependencies and suggest placements outside the editable scope.

Include named constructs, assumptions, categories, intermediate products, metrics, acronyms and notation. Specify domains, quantifiers, population/denominator, units, aggregation and scope as needed. Keep the same meaning across prose and displays. Distinguish concepts that differ in meaning even if the prototype uses one name for both.

For example, define a timeout as a request receiving no response within the configured limit. Define the timeout rate as timed-out requests divided by all requests sent before comparing rates. If the paper only reports counts, remove the unused rate definition.

## Define what the model represents

- Explain the kinds of elements before combining them into a domain. Define a set's elements or a map's keys and values before explaining how to populate it. Give technical terms precise referents, including in headings. Explain what each abstract index identifies in the problem.
- Separate the information a record contains from the evidence used to compute it. Several sources can determine one field. State which components can vary independently, what is shared across instances, and when two records count as equal if the rules rely on equality. Include only storage details that affect the model.
- Identify which concepts are standard and which the paper extends. When reusing familiar notation with changed semantics, spell out the change at first use. Choose a distinct name or symbol if the conventional reading would mislead readers. If the paper claims to generalize a prior model, show how to recover that model and state any assumptions needed.

## Check what readers must recall

When a passage assumes a concept or motivation without explaining it locally, find where the reader first learned it. Verify that the earlier passage establishes the same meaning, scope, or reason. A definition alone may leave the reason for a choice unexplained.

- **Established earlier.** When editing, add a source comment beside the use identifying the concept or motivation and the specific earlier passage. If readers could miss the connection, include a short reminder or cross-reference in the published prose too. Readers cannot see source comments.
- **Missing or introduced too late.** Treat this as a writing defect even if the intended meaning seems obvious to the author. Identify the first dependent passage and explain what needs to be introduced there or earlier. A bare mention, a later definition, or an explanation confined to comments leaves the gap open.
- **Only an excerpt is available.** Mark the dependency as unverified and state which earlier explanation to check.

## Typical CS section responsibilities (adapt to genre)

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

Do not force empirical sections or this exact order onto theoretical papers, qualitative studies, surveys, or other CS manuscript genres. For those papers, adapt evidence to proofs, analyses, observations, or synthesis as appropriate.
