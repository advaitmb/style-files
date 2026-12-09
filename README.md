# style-files

This repo holds a guide that teaches AI agents how to communicate with the computational researchers they work with. It has two parts. The writing guide covers replies in conversation, updates while the agent works, write-ups for other people, PR descriptions, and commit messages. The design language covers every visual: charts, diagrams, pages and slides. For now the guide focuses on CS and AI research.

The Claude Code plugin has two parts. A session-start hook loads the core writing guide, and the agent uses skills for specific tasks. The [core guide](guide/CORE.md) is also available as a plain file for other agents.

## Install in Claude Code

With Bash and Python 3 on your path, run these commands in a terminal.

```sh
claude plugin marketplace add saa1605/style-files
claude plugin install style-files@style-files
claude plugin list
```

Check that `style-files@style-files` is enabled, then start a new Claude Code session to load the core guide.

## Layout

| Path | What it holds |
|---|---|
| `guide/` | The writing guide's core (loaded every session) and its running example |
| `skills/` | Skills loaded when needed: `explaining-a-finding`, `write-ups`, [`research-presentations`](skills/research-presentations/SKILL.md), `pr-and-commit`, and `design-language` (rules, chart and page styles, diagram helpers) |
| `RECORD.md` | The training record: how each rule came about, and whether it was tested or only decided |
| `evidence/research-notes.md` | The writing research behind the guide, with sources |

For example, attach your results in Claude Code and ask `/style-files:research-presentations Turn these notes into a five-minute lab talk. We need to decide which experiment to run next.`

The guide's examples are invented. The rules come from blind tests on unpublished research, and those test texts are kept privately.
