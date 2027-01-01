# Method and formalization

*Layer: Academic requirement (CS/technical papers). Style guidance on prose vs. formulas, notation crowding, and grouping method examples at subsection ends lives in [Style and presentation](style-and-presentation.md).*

## Reconcile the available accounts

For each disputed operation, assumption or guarantee, compare the available sources independently. Mark missing or uncertain information explicitly.

| Source | What to establish |
| --- | --- |
| Proposed design, notes and proofs | Intended semantics, assumptions, invariants and justification |
| Working manuscript | What readers would infer from the prose, equations, examples, pseudocode and diagrams |
| Implementation and run records | What the relevant version and configuration actually compute and what the experiments measured |

1. Test each formulation against the problem, assumptions, examples and proof obligations. Check boundary cases and counterexamples. Agreement between two sources does not establish correctness.
2. Prefer a sound formulation calibrated to the target venue and paper positioning (not unnecessary theoretical completeness). Among defensible formulations, choose the one that explains the contribution most clearly. Never derive the specification by mechanically copying the code. If no account is defensible, explain the unresolved problem and propose a correction separately. Obtain agreement before changing the author's design or claims.
3. Distinguish an equivalent reformulation from a semantic change. Reordering the explanation can preserve the algorithm. Changing an update rule, stopping condition or assumption can change the result. Explain the correspondence where necessary for reproducibility.
4. Classify discrepancies. Correct misleading prose within scope. Document an intentional prototype restriction as a restriction. Treat behavior that violates the intended semantics as a possible implementation defect. Record the evidence, chosen formulation, rationale, affected guarantees and any necessary fixes or reruns in working notes. A paper edit does not authorize a code change.
5. Keep proposed behavior, proven guarantees, implemented capabilities and measured results strictly distinct. Trace consequences through the abstract, overview, formal statements, examples, diagrams, evaluation and limitations. Flag unsupported claims and apply agreed qualifications at their point of use. Identify which results remain valid for the tested variant and which need new evidence. Follow [Evaluation reporting](evaluation-reporting.md) when results are affected.

For example, a reachability algorithm starts at the source and extends the reached set by one edge per round until unchanged. A prototype that stops after two rounds misses the last node of a three-edge path. Present the convergence argument for the intended algorithm, flag the cap as a potential defect, and attribute measured runtimes only to the capped variant. A performance claim about convergence needs evidence from runs to convergence.

## Explain the chosen design

- Lead with what the design enables. When introducing a representation, name the distinction it preserves or the query it makes possible. Explain the method well enough for another team to adapt or improve it. Move prototype-specific details to the implementation section unless they affect the method's semantics or guarantees.
- Keep the overview focused on the central idea. Trace one input from its origin through the steps that transform it into an output. Map key abstractions to the input as they appear. Explain what each phase does and which problem it solves before using its name as a signpost.
- Introduce constraints created by a design choice after explaining that choice. If a special case looks like a patch, show what would fail without it and derive the handling from a shared rule where possible. State the rationale and limits of genuine heuristics. Flag exceptions with no defensible explanation.
- Check that the overview alone explains why the steps fit together and what the subsequent method subsections will cover. Group supporting operations under the step they serve and keep reproducibility details in the detailed method or supplement.
- In detailed method sections, focus on mechanism and formal specification. Do not repeat motivations, challenge-to-step mappings, or obvious benefits already established in the overview. Explain locally when rationale is needed for an otherwise unclear definition or assumption.
- For non-obvious design choices, explain why a meaningful alternative was not selected, under which assumptions, and what tradeoff follows. Do not invent alternative designs or imply measured superiority without evidence. Not every routine step needs justification.
- Audit entities, intermediate products, and steps introduced in background, overview, or diagrams against the chosen design. Remove unused details unless they serve another explicit role. Ensure every promised component is specified or clearly scoped out.
- Cite selectively in methods: support a specific non-obvious design choice, acknowledge borrowed/adapted methods, or establish a necessary known fact. Attribute borrowed material even if it is routine. Avoid unrelated citation surveys inside algorithm descriptions.

## Explain iteration and convergence

Describe one update before describing repetition. Identify the initial state, what the update reads and changes, and which results feed the next update. Distinguish observations recorded for later use from feedback that changes the current computation.

For a fixed point, say which state components have stopped changing under which rules. Explain why repeated updates converge under the stated assumptions, including what prevents oscillation when relevant. Distinguish a stopping cap from convergence. Show how the final state yields each reported output and what carries over or resets if a new pass starts.

## Derive specific cases from a common rule

- Give the general rule before its specializations, including the baseline behavior that the contribution changes. At each step, make the inputs, applicability conditions, outputs, and preserved properties clear enough to follow the model from one subsection to the next. Use an equation or pseudocode where a missing operation would otherwise leave a gap.
- Group cases by their effect. State which inputs the rule applies to, what changes, and what stays invariant. Explain how each specialization follows from the rule.
- Introduce a named function when it captures a consequential choice or a reusable operation. Explain the difficulty it resolves, what determines its result, and why each parameter matters. Choose parameters that capture the properties that actually govern behavior. If the construction comes later, state its contract before use and give the construction before relying on its details.
- When several policies implement one rule, consider a table pairing each policy with its selection condition and effect. Keep the shared mechanism in the text and explain exceptions where they affect the result.

## Choose the level of formalism

Use formalization to simplify the problem. State the central idea in plain language, then express it with just the relations, objectives or invariants needed to capture it. Keep assumptions that affect the claim visible. Develop refinements beneath the relevant formal statement. For each mechanism, identify the rule it implements or the property it preserves.

Calibrate formalism and corner-case coverage to the target venue and ROI (see the skill's calibration rules); cut hard-to-explain, low-importance corner cases rather than elaborating them.

In the [edge insertion example](argument-and-definitions.md#link-motivating-cases-to-challenges), the target is the difference between the sets of nodes reachable from a fixed source after and before insertion. Start with the old reachable set. If the edge starts in that set, consider its destination. Add each unseen node to the set as soon as it enters the queue, then examine its successors when it leaves. This rule expands each new node once, even when several paths lead to it.
