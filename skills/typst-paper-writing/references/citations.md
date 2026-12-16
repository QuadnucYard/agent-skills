# Citations and evidence

- Cite sources at the claim they support. Use academic sources for research claims when appropriate, and authoritative documentation, standards, datasets, or official reports for facts about artifacts and specifications. Do not require both source types when one is sufficient.
- Prefer original sources for borrowed algorithms, definitions, results, datasets, and distinctive concepts. Verify that the source supports the exact claim and that the key, authorship, title, date, and version are correct. Do not infer support from a title alone.
- Distinguish a source that motivates a problem, defines a concept, provides evidence, supports a design choice, or is directly adapted. Avoid citation stuffing and citations placed ambiguously after several unrelated claims.
- Flag unverified sources or missing citations in working notes. Never fabricate a reference.

## Bibliography and citation registry

- If a bibliography is managed externally, add missing entries to an editable supplemental file. For corrections, prefer a reproducible patch that generates a replacement export; a controlled in-memory transformation is acceptable when it is explicit and maintainable. Load the patched version instead of its unpatched counterpart, not both. Check duplicate keys and verify metadata against the source. Never mutate the managed original.

For `citations.typ`, use a standalone Typst markup registry (headings, lists, or a simple table). Store keys as literal text, e.g. `` `source-key` ``, rather than requiring a bibliography just to review the registry. Include every cited key, with separate roles if it supports multiple claims. Update the registry when a citation is added, removed, moved, or repurposed, including citations in figure captions and appendices. Remove stale usages; keep historical notes separately if needed.

Respect established citation spacing. A default for adjacent shorthand references is `word~@key-a@key-b` when compatible with the style and Typst version. Use a nonbreaking space before the group. Follow the venue's style and let Typst generate citation numbers.
