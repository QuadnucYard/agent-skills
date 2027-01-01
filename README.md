# Agent skills

Reusable workflows for coding and research agents. Requires Bun 1.3.14+ and Git. Node.js is not required.

## Give an agent one skill

Provide [the `skill-router` skill](skills/skill-router/SKILL.md) and read access to
this checkout. The router uses each skill's description to pick what to load for
the task. It reads the selected skills directly from the checkout, so you only
need to register the router with the agent.

To install the router on its own, select `--skill skill-router` using the
installer below. Include the checkout path with the task, for example
`Use $skill-router. The agent-skills checkout is at <path>. Review this PR.`

## Skill catalog

### Skill discovery and delegation

| Skill | Purpose |
| --- | --- |
| `skill-router` | Discover and load the repository skills relevant to the task from a readable checkout. |
| `codex-delegation` | Send tasks and read-only questions to GPT through Codex, then verify and explain the results. |
| `omp-delegation` | Delegate work to Oh My Pi with an explicit model choice and verify the result. |

### Planning and development

| Skill | Purpose |
| --- | --- |
| `development-workflow` | Connect relevant skills from requirements and planning through implementation, review, and verified commits. |
| `requirement-alignment-check` | Restate requests for confirmation and check refinements against original intent, ambiguities, and acknowledged issues. |
| `feature-planning` | Confirm design details and prioritize incremental features with effective tests and evidence-based confidence. |
| `rust-style-guide` | Apply personal Rust conventions for project layout, naming, types, control flow, and error handling. |
| `cargo-cache-pool` | Reserve main's Cargo target and reuse compiled dependencies across jj workspaces through exclusive, disposable cache slots. |
| `pull-upstream-changes` | Merge selected upstream features into a fork or migrate Rust callers to updated crate APIs, with smoke tests at integration checkpoints. |

### Design and code review

| Skill | Purpose |
| --- | --- |
| `feature-plan-review` | Audit feature boundaries, dependencies, complexity, and verifiable delivery; reject structurally unclear plans with a rewrite request. |
| `explain-changes` | Explain the problem, solution, and impact of a change or series of commits. |
| `code-review` | Review requirements, behavior, design quality, and change boundaries. |
| `fix-commit-review` | Audit bug-fix claims, completeness, cost, scope, ownership, and reuse; separate existing defects from commit corrections. |
| `temporal-architecture-review` | Plan or audit how component contracts, feature dependencies, and tests evolve across commits. |
| `recognize-stack-features` | Infer vertical features, real consumers, and dependencies across original commit boundaries. |

### Jujutsu workflows and history

| Skill | Purpose |
| --- | --- |
| `jj-development-workflow` | Develop or fix a stack with additive commits, advance its bookmark, and preserve results before removing agent workspaces. |
| `jj-commit` | Write or refresh Conventional Commit descriptions and commit verified jj changes. |
| `jj-history-recipes` | Handle targeted jj history operations, including difficult rebases, snapshot-preserving edits, patch recovery, and bisection. |
| `jj-patch-stack` | Add fixes without rewriting existing changes, then guide squashing after approval. |
| `jj-split` | Split mixed jj changes into semantic commits, with existing-feature fixes and refactors first. |
| `jj-plan-restack` | Plan restacks and feature extraction, or audit rebuilt behavior, boundaries, and preservation without mutations. |
| `jj-execute-restack` | Execute restack or feature-extraction plans and verify each rebuilt commit against its intended target. |
| `jj-repair-state` | Diagnose and repair damaged Jujutsu metadata. |

### Research and academic writing

| Skill | Purpose |
| --- | --- |
| `cs-academic-writing` | Apply CS/technical research paper standards, separating academic requirements (argument, definitions, formal methods, evaluation reporting, displays, citations) from style and presentation. |
| `paper-writing-workflow` | Collaborate with an agent on academic manuscripts across formats (`AGENTS.md`, author decisions, comments, cuts, outline/citation records, and diff checks). |
| `typst-paper-writing` | Author and compile Typst manuscripts (project layout, modular aliases, math/comment syntax, and builds) alongside `cs-academic-writing` and `paper-writing-workflow`. |
| `experiment-design-and-audit` | Design experiments and audit settings, execution, results, fair comparisons, and anomalous outcomes. |
| `seminar-supervisor` | Critique arguments and designs with a structured review protocol, non-paper lenses, and checklist (defers CS paper standards to `cs-academic-writing`). |
| `weekly-research-mentor` | Rehearse and review weekly research updates with a mentor protocol and checklist (defers shared CS/technical academic standards to `cs-academic-writing`). |

## Install

Select skills interactively:

```sh
bunx --bun skills add https://github.com/QuadnucYard/agent-skills --agent codex --global
```

Add `--skill '*'` to install everything, or `--skill '<skill-name>'` to select one.
Omit `--global` for a project installation; replace `codex` with your agent.
Private repositories require configured GitHub access. Use `--copy` if links are unavailable.
For npm-based environments, the same skills also install with `npx skills add <repository-url>`.

`development-workflow` routes only to skills in this repository; installing it
alone does not install the other skills. Install the relevant skills alongside
it, or select everything with `--skill '*'`.

`jj-plan-restack` and `jj-execute-restack` install independently. Select both for
the complete workflow. They replace `jj-review-restack` and `jj-clean-restack`;
remove those old installations after switching to avoid competing workflows.

## Update

```sh
bunx --bun skills check
bunx --bun skills update
```

## Work from a checkout

From the repository directory, install everything:

```sh
bun install --frozen-lockfile
bun run install:skills --yes
```

The local installer installs globally by default. Edit skills in the checkout and rerun the install command to use local changes.
To pull committed changes and reinstall:

```sh
bun run sync:skills --install --yes
```

Sync requires a clean worktree and fast-forward history. Run
`bun install --frozen-lockfile` again if the dependency lockfile changes.
Back up existing installations before replacing them.

Check each skill for tool prerequisites. Restart your agent if a newly installed
skill does not appear. See [maintenance notes](MAINTENANCE.md) for verification details.

## License

[MIT](LICENSE). License notices are included with each installed skill.
