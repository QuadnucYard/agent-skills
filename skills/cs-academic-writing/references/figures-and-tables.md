# Figures and tables

*Layer: Academic requirement (CS/technical papers). Caption phrasing, table-note placement, and layout polish live in [Style and presentation](style-and-presentation.md).*

Before building a table or figure, identify the intended reader takeaway, comparison axis, appropriate unit of analysis, necessary context, and supporting data. Choose columns/rows to expose the contribution and its tradeoffs, not to maximize the number of favorable numbers.

| Intended claim | Candidate table fields (select as relevant) |
| --- | --- |
| Effectiveness | Method, dataset/task, quality metric, change from reference, uncertainty, sample size |
| Efficiency | Method, workload, elapsed time or resources, speedup, failure/timeout count |
| Component contribution | Variant, changed component, primary metric, cost or secondary metric |
| Coverage / robustness | Setting, method, number evaluated, coverage or failure rate, relevant quality metric |
| Qualitative comparison | Method, scope, assumptions, capabilities, evidence or source |

- Highlight results using a consistent rule (e.g., best value, ties, or prespecified reference), not automatically the proposed method. Preserve unfavorable outcomes. Distinguish zero, missing, not applicable, and timeout. Use readable encoding that does not rely on color alone.
- Use a table for precise comparisons, a chart for patterns or trends, and a diagram for structure or process when appropriate. Avoid presenting the same evidence twice without a distinct purpose.
- Align overview diagrams with the chosen design. Label diagrams of the prototype separately when its behavior differs.
- Make units, conditions, and special encodings interpretable from the display, caption, or notes.
- Reference every included table and figure from the prose, and give it an argumentative role.
- Ensure rendered displays have legible labels, accurate arrow directions, clean alignment, and no clipping (see `$paper-writing-workflow` for when to run targeted figure checks).
