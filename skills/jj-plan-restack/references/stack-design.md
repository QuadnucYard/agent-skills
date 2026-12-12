# Stack Design

## Inventory and semantic timeline

Execute `recognize-stack-features` and discuss its map with the user as required
by the entrypoint. Use the resulting feature ownership and dependency evidence
to build the views below; do not infer features from source commit boundaries.
Feature boundaries do not dictate one commit per feature: preserve meaningful
incremental milestones and shared prerequisite order.

Read every source change's full description, parent diff, and milestone tree,
oldest first, including changes proposed for the retained prefix. Read bodies
and trailers without truncation; subjects alone lose intent and rationale.
Trust descriptions only when behavior, scope, and rationale are substantive;
verify against code and consumers. A `refactor` may add a feature: classify actual
effects and flag contradictions or gaps. Use the
[analysis helpers](dependency-analysis.md) for advisory lineage and conflict data.

Do not strip substantive details to shorten descriptions. Carry still-valid
behavior, rationale, design decisions, constraints, tradeoffs, compatibility
notes, and relevant provenance or required trailers into the owning target
descriptions. Splitting or combining changes redistributes those details with
their semantic owners. Consolidate repetition and correct stale claims only
with evidence; record why any substantive detail is superseded, unsupported,
or intentionally omitted. Do not silently replace a detailed body with a
subject-only summary.

For descriptions intended to land, keep findings and measurements that support
the resulting behavior or design. Keep provisional plans, progress, blockers,
and exploration evidence unrelated to the result in the preserved source history
or the planning record. Attribute any retained measurement to the revision and
conditions actually measured.

Classify source changes as coherent intent, incremental feature, migration,
removal, exact or distributed fixup, mixed purpose, dependency correction, noise,
or description cleanup. For each state, identify what becomes true, whether later
changes revise or erase it, why it is meaningful or disposable, and where its
behavior will be represented and validated in the clean stack.

Present all three views; a final-tree partition cannot replace history analysis:

1. **Original inventory.** Every source commit, including the retained prefix:
   short change ID, description, behavior/state introduced or removed,
   dependencies, and later revisions of that state. Include the recognition
   inventory's explicit later-code-fate, consumer-status, and development-line
   fields for each commit, with affected hunks/symbols and revision evidence.
   Show which code is later refactored or replaced, which lacks consumers at
   introduction or the tip, and where adoption first occurs or is lost. Use
   explicit none/not-applicable/unverified findings rather than silent blanks.
   Define stable development-line labels and their purposes; map mixed commits
   to every relevant line without confusing lines with branches or features.
2. **Redistribution map.** Every source change, meaningful hunk, and state:
   destination label(s), disposition (retain, reconstruct, duplicate, split,
   squash, absorb, reorder, or omit), and evidence-backed reason. Enumerate all
   owners for distributed fixups. Explain omissions as noise, invalid partial
   work, or explicitly scoped feature exclusions rather than silently dropping
   a reviewable milestone. For another destination base, also map fully/partially
   ported and superseded work to evidenced destination contracts; skip only the
   supplied or obsolete portion and assign remaining hunks to clean owners.
   In extraction, map excluded hunks and dependency
   adaptations as fully as retained work; follow [extraction scope](feature-extraction.md).
   Carry development-line labels into destinations so regrouping remains
   traceable; justify any consolidation of later refactors or delayed adoption
   against the meaningful intermediate states in the source inventory.
3. **Target sequence.** Entire clean stack including the retained prefix:
   ordered label, final description, purpose, source changes/hunks, parent and
   semantic dependencies, intended state, and behavioral validation. Show where
   justified future extensions attach without inventing speculative commits.

Map proposed fixes by stable labels before execution creates their top commits.
Separate recommendations or unresolved behavior choices from authorized fixes.
Do not mark a plan executable while required sources, destinations, dependencies,
states, behavior decisions, or validation remain unaccounted for. If execution
disproves an assumption, revise and re-present affected scope before continuing.

## Coherent slices

Prefer one capability across layers or crates, including its integration,
callers, tests, and documentation. File boundaries and convenient patch
application do not establish independently valid commits. For an upstream API
used by downstream behavior, keep the feature coherent across both unless the
upstream change already has a real use at an independently valid earlier
boundary. Record the use and the evidence for that boundary.

Map late fixup hunks to their semantic owners, including corrections across
moved or extracted code. Line provenance does not decide ownership. Preserve
meaningful introduction and removal states even when both vanish at the tip.

When the source is one foundational commit followed by many fixups, inspect the
aggregate diff from the pinned base to the pinned tip as a read-only squashed
view. Use the net change to identify independent work buried across the source
commits, such as a refactor that can run on the base with existing callers.
Verify each candidate against the source diffs, dependencies, and semantic
timeline. Extract the independently valid slices and place them as early as
their dependencies allow.

## Boundaries and order

For partial feature picking, sequence only the selected dependency-closed work;
defer unrelated work blocked by unported prerequisites. For a full focused
rebuild, place out-of-focus features last, splitting mixed source commits by
contribution. Dependency order takes precedence: a focused prerequisite cannot
remain only in the suffix. Carry any explicit presence-only verification waiver
with the suffix's owners; do not infer a waiver from low priority alone.

When complexity affects boundaries or proposed preparation, distinguish inherent
feature rules and interactions from integration difficulty imposed by the existing
architecture. Cite contracts and source paths; record mixed causes or uncertainty
and distinguish avoidable complexity added within the stack. Do not merge distinct
features merely because the architecture entangles them. Preserve actual
dependencies and compare bounded structural preparation with direct integration;
a history-only restack does not authorize an architectural redesign.

Reject fixture-only commits unless they add new fixtures to establish baseline
behavior or contain a large test change with several new test modules. Harness
or test-execution changes are not fixture-only. Otherwise, keep fixtures with
the implementation they test.

Reject documentation-only commits at every boundary, especially at the tip,
unless the documentation has an independent purpose and can land separately.
Put documentation for a feature, fix, or refactor in the commit that owns it.
Require each new item to have its intended use in the commit that introduces
it. If its first real consumer appears later, move the item and its wiring to
that commit or combine the changes into one coherent boundary.

Respect semantic dependencies first. Among independent units, put the most
confident, well-understood changes first, using demonstrated correctness and
adoption rather than size or clean patch application.

- Fold implementation, corrections, adoption, and tests into a coherent owner
  when separate commits would be incomplete or misleading. Keep independently
  useful changes and required migration boundaries distinct; shared files alone
  do not justify squashing.
- Keep risky performance changes separate; do not squash or absorb them into
  earlier commits. Trivial, low-risk optimizations and clear fixes for evident
  performance problems, such as accidentally excessive algorithmic complexity,
  may be absorbed into their semantic owners when correctness and benefit are
  clear. Otherwise, split optimization hunks from mixed fixes or refactors so
  the preceding commits remain independently valid. When correctness or
  performance benefit is uncertain, put the optimizations in a final suffix
  ordered by dependency. If other changes depend on them, expose that dependency
  and revise the boundaries rather than silently folding the optimization
  earlier. Record the affected workload, comparison baseline, and outstanding
  checks for later verification. Deferral does not waive required correctness
  checks; distinguish evident complexity improvements from measured speedups,
  and mark unmeasured speedup claims unverified.
- Move independent structural preparation ahead of features that would otherwise
  be rewritten by it. If preparation depends on the feature, extract the
  independent part or plan their final intent together.
- Add code at its final location with wiring and callers. If code was added in
  one place and moved later, including within the same file, place it at the
  final location in the introducing commit. Keep an intermediate location only
  when a required migration or compatibility stage needs it.
- Preserve meaningful migration, compatibility, and removal stages. Net-zero
  content does not prove that intermediate behavior is disposable.
- Retain the longest initial prefix whose content, descriptions, and order fit
  the plan and whose ancestry satisfies the requested destination base. Keep
  the planned reconstruction in the suffix. For a different base, follow the
  destination/prefix contract in `plan-contract.md`.
  A later correction targeting a prefix owner moves that owner and
  subsequent changes into the rebuilt suffix. Never retain scattered originals
  after divergence.

Choose sources per milestone. Prefer original diffs, meaningful trees, and
explicit reconstruction. Duplication is only for a named small minority of
manually inspected, mostly reusable commits, never the whole range or suffix.
A final-state partition requires a commit-by-commit audit proving it loses no
meaningful intermediate state. Plan their sequencing so no content is applied
both by restoration and duplication. Leave command selection and mutations to
the executor.

## Cleanup during a restack

Correct stale documentation and claims against the code and behavior at the
owning commit. Remove claims that the evidence cannot support. Undo incidental
diff churn, including by restoring comments and blank lines that were removed
without a purpose. Read the original and surrounding diffs to distinguish churn
from intentional removals and necessary layout changes.

Fold each correction into its semantic owner. If a cleanup affects a retained
prefix commit, start the rebuilt suffix at the first affected owner. Record the
affected paths or claims, evidence, intended correction, and destination in the
redistribution map. Include the resulting content deltas in the final comparison
even when they differ from the source or prepared target tree. This cleanup is
within a restack request. Changes to runtime behavior, compatibility, or feature
scope still need their own authorization.
