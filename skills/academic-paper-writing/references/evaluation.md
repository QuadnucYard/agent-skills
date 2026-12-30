# Research questions, experimental setup and results

Adapt the evaluation to the actual study design. Some papers have no baselines, benchmarks or ground truth. Tie each empirical claim to the version and configuration that produced its evidence. If the formal method and evaluated variant differ, use [the method comparison](method-and-formalization.md) to bound the conclusions.

## Research questions (RQs)

- Frame an RQ around what is to be established about the studied method or phenomenon: e.g., effectiveness, usefulness, efficiency, robustness, scalability, or a clearly defined performance property. An RQ should not merely describe the experiment's intent or activity.
- Example: prefer “How accurately does the proposed method identify relevant cases?” to “Can we evaluate the proposed method on the dataset?” Make comparisons explicit when central to the question.
- Build a mapping: `RQ → claim → comparison/control → metric → data/oracle → evidence → qualified conclusion`. Check that the resulting study can actually answer the question.
- Prefer organizing RQs by distinct scientific claims (e.g., overall effectiveness, then cost, then component effects) when this yields meaningful shared comparisons. A scenario-, benchmark-, or task-oriented split is acceptable when different settings require different methods or evidence. Explain the distinction and avoid forced aggregation.
- Explain why each task tests the claim and what the tasks cover together. For two tasks, explain why both are needed, whether for complementary coverage or replication. Flag missing rationale for the author.
- Audit redundant metrics both within and across RQs. Keep complementary metrics when they expose different error modes or tradeoffs. Do not multiply experiments that answer the same question without adding evidence. Distinguish computational efficiency from other performance dimensions rather than treating them as interchangeable.

## Experimental setup

Present comparable experiments in a consistent sequence, such as task, dataset, metric, then result. Keep the order of datasets and metrics consistent across experiments. Present shared details once and use the same sequence for task-specific differences.

### Shared setup

Put common, stable setup information in a shared section; defer RQ-specific choices to their RQ. State what differs rather than repeating common settings.

- Describe datasets/benchmarks, provenance, selection criteria, splits, versions, relevant variants, scope, and which experiments use them. Distinguish benchmark contents from the subset, labels, or oracle actually used in the study.
- Explain compared methods, versions/configurations, and proposed-method variants, including internal alternatives or ablations when actually evaluated. A compact itemized list is often clearer than a long paragraph. Distinguish external baselines, proposed variants, and controls.
- State shared environment, execution protocol, budgets, tuning policy and other relevant controls. Explain how comparability is maintained; disclose unavoidable asymmetries.
- When a method needs extra resources, specify what it requires beyond the baselines. Explain how readily users can obtain those resources in the intended setting or report sensitivity to their quantity or quality. For example, give the cost and availability of expert labels or show how accuracy changes with fewer or noisier labels. If evidence is missing, flag the gap and qualify claims about practical use.
- If metrics vary by RQ, say where they are defined. Describe common metrics once if truly identical. For each RQ, explain the required ground truth and which dataset fields, annotations, or procedures supply it.
- After defining the objects of comparison and their shared conditions, describe the comparison protocol: what is held fixed, what varies, which units are compared, and how results will be interpreted.

### RQ-specific methods and metrics

Separate metric definitions/calculation from results, using a short dedicated subsection or clearly labeled paragraph where complexity warrants it. Specify:

- Units of analysis; inputs, outputs, metric formulas, direction of improvement, denominator, inclusion/exclusion rules and aggregation (e.g., micro vs. macro average or per-run vs. pooled statistics), as applicable.
- Reference values or oracle construction, labeling and matching rules, what is treated as unknown/ambiguous, and whether the benchmark-provided oracle differs from the study's oracle. If there is no defensible ground truth, describe the proxy and its limitations rather than relabeling it as truth.
- Repetitions, random seeds, uncertainty, statistical summaries/tests, failure/timeout and missing-data handling as appropriate to the design. State definitions for undefined cases such as a zero denominator; do not silently discard failures.
- Fairness of baseline comparisons, resources and tuning. Keep changes to multiple factors distinct when attributing an effect. Use ablations or controls when needed to support a component-level claim, not automatically for every method.

## Results and interpretation

- Open each substantive result paragraph with the direct answer or comparison outcome, then give the key quantitative evidence, table/figure reference, relevant exceptions, and bounded interpretation. Do not open with repeated setup, motivation, or an inventory of table cells.
- Make the takeaway explicit: in what dimension does the proposed method differ from the alternatives, by how much, and under what conditions? Report ties, losses, uncertainty and costs as well as improvements. Do not force a superiority claim when the data do not support one.
- Distinguish an observation from an explanation of it; identify hypotheses as such. Avoid claiming significance without an appropriate statistical basis. Distinguish percentage-point differences from relative percentages, and identify the reference value for relative change or speedup.
- Explain only the numbers needed for the argument; let tables supply supporting detail. Answer the RQ at its end when useful, without mechanically repeating every preceding paragraph. Put broader implications and renewed motivation in discussion, not results.
- Before finalizing, check that each reported number matches the data, each conclusion follows from the comparison, and every experiment either supports a claim or is clearly labeled exploratory.
