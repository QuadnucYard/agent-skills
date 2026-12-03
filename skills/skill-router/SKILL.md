---
name: skill-router
description: Select and load relevant skills from the agent-skills repository when this router is the only skill provided or when a task needs a skill from the collection.
license: MIT
---

# Skill Router

Use the `agent-skills` checkout as a read-only source of skill instructions
when working on a task. Read skills directly from the checkout, even when they
are absent from the agent's installed skill list.

1. Use the checkout path supplied with the task. If the router itself was
   loaded from the checkout's `skills/skill-router/SKILL.md`, use that checkout.
   A separately installed copy needs the checkout path. If the source is
   unavailable, report the missing access and continue work that can proceed
   without it.
2. If the user names a skill in the collection, open its `skills/<name>/SKILL.md`
   directly. Otherwise, use the `name` and `description` fields in the
   frontmatter of `skills/*/SKILL.md` as the catalog. Read only frontmatter to
   shortlist candidates, including any multiline descriptions. Consider the
   other skills in the collection and proceed directly when none fits.
3. Choose the skill that best matches the requested outcome. For end-to-end
   software delivery, start with `development-workflow`. For a focused task,
   prefer the relevant specialist. Open a second skill only for a distinct
   need, such as checking experiment validity during a performance review.
4. Read the selected `SKILL.md` and follow its instructions within the user's
   scope. Resolve its resources relative to its own directory. Use the same
   checkout if a selected skill refers to another skill in this collection.
   Resolve task paths from the target project.
