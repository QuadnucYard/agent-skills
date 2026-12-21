# Figures and tables

Before building a table or figure, identify the intended reader takeaway, comparison axis, appropriate unit of analysis, necessary context, and supporting data. Choose columns/rows to expose the contribution and its tradeoffs, not to maximize the number of favorable numbers.

| Intended claim | Candidate table fields (select as relevant) |
| --- | --- |
| Effectiveness | Method, dataset/task, quality metric, change from reference, uncertainty, sample size |
| Efficiency | Method, workload, elapsed time or resources, speedup, failure/timeout count |
| Component contribution | Variant, changed component, primary metric, cost or secondary metric |
| Coverage / robustness | Setting, method, number evaluated, coverage or failure rate, relevant quality metric |
| Qualitative comparison | Method, scope, assumptions, capabilities, evidence or source |

- Choose row/column orientation and ordering to make the central comparisons easy. Keep paired values close, group comparable metrics, use consistent precision and units, and show improvement direction when not obvious. Define abbreviations and special marks. Avoid excessively wide tables; split only if it improves the argument.
- Highlight results using a consistent rule (e.g., best value, ties, or prespecified reference), not automatically the proposed method. Preserve unfavorable outcomes. Distinguish zero, missing, not applicable, and timeout. Use readable encoding that does not rely on color alone.
- Use a table for precise comparisons, a chart for patterns or trends, and a diagram for structure or process when appropriate. Avoid presenting the same evidence twice without a distinct purpose. Align overview diagrams with the chosen design. Label diagrams of the prototype separately when its behavior differs.
- Captions should be concise but identify what is compared, and the setting or metric when needed. Make units, conditions, and special encodings interpretable from the display, caption, or notes. Prefer `Runtime comparison across workloads` to `Performance results`; do not turn the caption into a full results paragraph.
- Set table notes in smaller, legible text directly below the table and keep them grouped with it. Keep symbol explanations, exceptions and footnote definitions out of the caption.
- Reference every included table and figure from the prose, and give it an argumentative role. Add textual descriptions or accessible alternatives as appropriate to the medium and venue.

## Targeted figure checks

When checking a figure's visual correctness, inspect only the relevant rendered figure or crop. Check label legibility, arrow direction, alignment and clipping within the figure. Leave placement on the page and manuscript-wide overflow checks for the stable paper in its final template. For edits confined to prose, references or captions, use the source and compiler diagnostics.
