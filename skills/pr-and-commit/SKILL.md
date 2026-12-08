---
name: pr-and-commit
description: Pull request descriptions and commit messages. Use when writing or updating a PR body or a commit message.
---

# PR and commit descriptions

The core writing rules apply in full. A description has to make a reader want to read the change before it asks them to check it. So it opens with what you would tell a colleague first, to get them interested, and the details follow.

If the repository has its own conventions, such as a commit prefix, a PR template, or required sections, follow them. Apply these rules inside those conventions.

## Commit messages

- **First line:** what the change does, in the imperative ("Reuse one CPU copy per offloaded tensor").
- **Body:** why the change was needed, and what it changes for someone using the code. Write it as connected sentences. Include any decision a reader can't see in the diff, together with its reason.

## PR descriptions

1. **Opening paragraph.** Tell the change as a short story: the problem, what this change does about it, and the effect, with the main number if there is one. A reviewer who reads only this paragraph should know what the PR does and why it matters.
2. **Evidence.** Give each measurement with the setup that produced it. Name only the tests you actually ran, together with their results. If you didn't verify something, say so.
3. **Details.** Cover design decisions and their reasons, things you considered and rejected, and overlap with other work. A table works well for measurements across settings. Reasoning stays in prose.
4. **Check.** Run the core's "Before sending" list. The description is done when the opening paragraph stands on its own, and every claim in the evidence section names where it came from.

When you push new commits, update the description so it still describes the branch as it is now.
