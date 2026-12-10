# style-files

This repo holds a guide that teaches AI agents how to communicate with the computational researchers they work with. It has two parts. The writing guide covers replies in conversation, updates while the agent works, write-ups for other people, PR descriptions, and commit messages. The design language covers every visual: charts, diagrams, pages and slides. For now the guide focuses on CS and AI research.

The guide will ship as a Claude Code plugin with two parts. The first is a short core that a session-start hook loads into every session, the same way the official `explanatory-output-style` plugin loads its instructions. The second is a set of skills for specific kinds of writing. The same core will also ship as a plain file for other agents.

## Layout

| Path | What it holds |
|---|---|
| `guide/` | The writing guide's core (loaded every session) and its running example |
| `skills/` | Skills loaded when needed: `explaining-a-finding`, `write-ups`, `pr-and-commit`, and `design-language` (rules, chart and page styles, diagram helpers) |
| `RECORD.md` | The training record: how each rule came about, and whether it was tested or only decided |
| `evidence/research-notes.md` | The writing research behind the guide, with sources |
| `evidence/ai-interface-design-systems.md` | How public design systems handle AI interfaces (labels, streaming, agent states, sources), with sources |

The guide's examples are invented. The rules come from blind tests on unpublished research, and those test texts are kept privately.
