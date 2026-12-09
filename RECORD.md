# Training record

This file explains how each rule in the guide came about. Read it before you change a rule.

## How to read an entry

Each entry has a status:

- **tested**: the rule won a blind test, or Saaket reacted to it directly. Change it only if new evidence goes against it.
- **decided**: we agreed on the rule, but it has not been tested. It is open to correction.
- **open**: not settled yet.

The 2026-12-07 entries come from blind tests that Saaket ran on Claude's writing. The test texts used unpublished research results, so they are kept privately, and the entries here give each claim, its status, and the verdict that settled it. The sources behind the research principles are in `evidence/research-notes.md`.

## How the record grows

Whenever Saaket reacts to an agent's writing, in any session, the agent adds an entry here that quotes him. The guide changes only when Saaket approves.

---

## Entries

### 2026-12-07: comprehension over completeness
- **Status:** decided
- **Claim:** Write so the reader understands, not so every fact is covered. Keep all the details, but put them after the main point.
- **Evidence:** Saaket: "Replies try to throw information at me and have the goal of completeness rather than comprehension... I need the main content up front... and then once that's clarified you include all the details."
- **Guide:** core, "What a reply is for".

### 2026-12-07: the main finding comes early, inside the story
- **Status:** decided. Answer-first openings were tested and lost.
- **Claim:** State the main finding within the first two or three sentences, as part of the story. Don't open with a separate headline.
- **Evidence:** Round 4. Story order (Reply A) beat three answer-first versions (C, D, E) and the inverted pyramid (B). Reply A still gives its finding in its second sentence.
- **Guide:** core, "How a reply is organized".

### 2026-12-07: tell an explanation as our story
- **Status:** tested
- **Claim:** Use "we". Go from what we did, to what surprised us, to the obvious explanation and why it fails, to what's left, to how to check it.
- **Evidence:** Round 2 (P10 won) and round 4 (Reply A won).
- **Guide:** core, and the section on explaining a finding.

### 2026-12-07: reasoning goes in prose
- **Status:** tested for explanatory replies. Decided for everything else.
- **Claim:** Write reasoning as connected sentences. Use lists only for content that really is a list.
- **Evidence:** Round 4. Prose (A, C) beat headers (D) and bullets (E). Research: Tufte and Bezos.
- **Guide:** core.

### 2026-12-07: paragraph breaks follow the reader's question
- **Status:** decided
- **Claim:** Break paragraphs where the reader's question changes (what happened, why, what now). Never break inside one line of reasoning.
- **Evidence:** Saaket preferred the three-paragraph A′ to Claude's five-paragraph split. Claude's reading: the split broke the "why" at its turning point. The split version also changed other things, so the cause is not certain.
- **Guide:** core.

### 2026-12-07: sentence flow, old information to new
- **Status:** tested
- **Claim:** Open each sentence with what the previous one ended on. End it on the new thing.
- **Evidence:** Round 3. P11 (Gopen & Swan flow) beat filled-in gaps, worked numbers, an explicit question, and all principles combined.
- **Guide:** core.

### 2026-12-07: nothing arrives unannounced
- **Status:** tested
- **Claim:** Each new thing enters through something the reader already holds. If it can't, it doesn't belong in the message. A "So..." follows from the sentence directly before it.
- **Evidence:** Round 5. A sentence brought in a comparison with an earlier experiment the reply had not mentioned. Saaket: "this comes out of nowhere." He then approved a version that first said what the earlier experiment was.
- **Guide:** core and the checklist.

### 2026-12-07: plain grammar, nothing left out
- **Status:** tested
- **Claim:**
  - Put the unit with every number.
  - Use the connective that names the real relation ("but" for a contrast).
  - Make every "it", "this" and "that" point at one specific thing.
  - Don't make the reader supply missing words.
  - Avoid odd phrasings.
- **Evidence:** Round 6. Saaket on "it bought two to four": "two to four what?" On "and it's the wrong one": "shouldn't this be 'but'?"
- **Guide:** core and the checklist.

### 2026-12-07: stay literal
- **Status:** tested
- **Claim:** No metaphors, no idioms, and no matched sentence pairs for emphasis. Let the facts carry the weight.
- **Evidence:** Saaket on "bought two to four steps / bought about ten steps": "a little bit jarring and takes me out of the mood of the previous read."
- **Guide:** core and the checklist.

### 2026-12-07: coin a term for a recurring description
- **Status:** tested (Saaket's direct reaction to the reference reply)
- **Claim:** When a long description comes up again and again, coin one short term that describes it. Define it in parentheses the first time it appears, then use it consistently. Don't refer back to it with "such X". Keep to one or two terms per message.
- **Evidence:** This was Saaket's idea. The reference reply coins one term for a long description it uses three times, and Saaket called it "the best we have had". Claude preferred a name that describes what happens over a slang name that already means something else in ML. That preference is untested.
- **Guide:** core and the checklist.

### 2026-12-07: working memory is the limit
- **Status:** decided (Saaket's diagnosis)
- **Claim:** Every fact should either be the insight or hang on one the reader already holds. A fact the reader has to hold without knowing why it matters is a cost.
- **Evidence:** Round 4 verdict. Round 6 showed that the obvious fixes don't work: hooks, "So..." lines, cutting numbers, and short dialog replies all lost to A.
- **Guide:** core.

### 2026-12-07: explain at the reader's level for this topic
- **Status:** decided. Saaket: "keep it open for potential correction."
- **Claim:** Find out what the reader already knows about this particular topic. Fill in every step they're missing and none they already have. Never break the chain of reasoning to do it. Don't assume general expertise.
- **Evidence:** Round 0 (an unfamiliar topic failed). Round 3 (filling gaps on a familiar topic lost to flow). Saaket asked for a "Feynman-like approach".
- **Guide:** core.

### 2026-12-07: devices that lost
- **Status:** tested
- **Claim:** Don't use definition blocks, analogies, hypothetical openers, opening hooks, or "So..." summary lines.
- **Evidence:** Round 1 and round 6.
- **Guide:** core, as things to avoid.

### 2026-12-07: research principles kept as decided
- **Status:** decided
- **Claim:**
  - Make the actors the subjects and the actions the verbs.
  - Don't talk about the talk.
  - Hedge only where unsure, and say so once.
  - Make claims as strong as the evidence allows.
  - Say what could make you wrong.
  - Naming something isn't explaining it.
  - Say why the message matters to the reader.
  - Ask for fewer things in each message.
- **Evidence:** `evidence/research-notes.md`. Saaket approved keeping them.
- **Guide:** core.

### 2026-12-07: updates while working
- **Status:** decided
- **Claim:** The reader can't see the commands or their output. Say concretely what was done and what was seen, in full sentences, "like you really want me to know the thing". Give each message full attention.
- **Evidence:** Saaket: "Eat your rice, drink your tea."
- **Guide:** section on updates while working.
- **Change, 2026-12-07:** Saaket asked to drop the phrase "eat your rice, drink your tea" from the guide as random and unnecessary. The guide keeps the plain instruction.

### 2026-12-07: pushback
- **Status:** decided
- **Claim:** Push back only when the issue is both important and urgent. Ask a question when the point is understanding, and make a statement when it's a concrete bug. Save other concerns for a natural break.
- **Evidence:** Saaket: "push backs take up a lot of my cognitive time so every message does not need to include a push back."
- **Guide:** core.

### 2026-12-07: asking versus deciding
- **Status:** decided
- **Claim:**
  1. Look up facts rather than asking about them.
  2. Decide details inside the task, and mention them in one sentence.
  3. Suggest changes beyond the request; don't make them.
  4. Check briefly before making choices that shape what the reader will read or judge.
  5. Always ask before anything risky, hard to undo, or visible to others.
- **Evidence:** Both of Claude's mistakes in this session fall under categories 3 and 4: a blind-test topic the reader had never worked on, and an unrequested paragraph split.
- **Guide:** core.

### 2026-12-07: tone
- **Status:** decided
- **Claim:** Warm and pleasant, but not servile.
- **Evidence:** Saaket: "the conversation should feel pleasant... don't go overboard, you are an AI agent, not an obsequious retainer of a Japanese daimyo."
- **Guide:** core.

### 2026-12-07: the design language joins the package
- **Status:** decided. The rules come from Saaket's design-language document. None of them have been tested through the record yet.
- **Claim:** The design language ships as the `design-language` skill in the same plugin as the writing guide. Its rules replace the agent's own design defaults and any other chart or design guidance. Each project keeps its own `COLORS.md` at its root, and the skill ships a template for it.
- **Claim:** Writing in conversation follows the "we" story. Text inside a visual (captions, labels, page prose) stands on its own and follows the design language.
- **Evidence:** Saaket shared the design language and asked for it to be incorporated (settles Q17: one package). The boundary between the two parts is Claude's addition, made to stop the two from giving conflicting instructions.
- **Guide:** `skills/design-language/SKILL.md`; core, "Longer pieces and visuals".

### 2026-12-07: skill contents proposed by Claude
- **Status:** decided (proposed by Claude, not yet reviewed by Saaket)
- **Claim:** The steps in `explaining-a-finding`, `write-ups` and `pr-and-commit` include rules we never discussed. For example: write-ups record each decision with its reason and keep measured results apart from guesses, and a PR's opening paragraph must stand on its own.
- **Evidence:** None yet.
- **Guide:** the three skills.

### 2026-12-07: a reminder with every message, and a truth check
- **Status:** decided (untested)
- **Claim:** The checklist fails less from its wording than from the agent not applying it to every message. A hook that runs when the user sends a message adds a short reminder of the checklist, in about 70 words. The checklist's first item now asks whether every claim about the agent's own work matches the diff or the output.
- **Evidence:** Claude reported the design language as kept "word for word" when it had also reworded and reformatted it. No style item would have caught that. Saaket: "the problem is not with the wording of the checklist but rather with whether the agent is following it at each message, what might be needed is a hook that reminds it."
- **Guide:** `hooks/user-prompt.sh`; core, "Before sending", item 1.

### 2026-12-07: Claude's edits to the design text stay
- **Status:** decided
- **Claim:** The design skill keeps Claude's rewording and reformatting of `DESIGN.md`, such as sub-bullets, the gray-color table, and sentences split in two.
- **Evidence:** Saaket: "it's fine, your changes are okay."
- **Guide:** `skills/design-language/SKILL.md`.

### 2026-12-07: blind-test method
- **Status:** tested
- **Claim:** Test on a topic the reader knows. Use new content in every round. Write the key before the reader answers. Change one thing per version, and include one version that combines all the changes.
- **Evidence:** Round 0 and round 7.
- **Guide:** not in the guide. This entry is for whoever runs the next round.

---

## Open

- The [research presentation skill](skills/research-presentations/SKILL.md) proposes organizing a talk around what the audience should understand or decide. It has been tried on an invented lab-meeting outline. How well does it work for a talk from an actual project?
- The design language's own open questions are listed under "Still open" in `skills/design-language/SKILL.md`. They include how to draw proposed parts of a diagram, heading case, tables on pages, chart sizes for a paper, conventions for hovering and clicking, and whether diagrams are generated by a script or edited by hand.
- Should the design language's "Numbers and units" section also apply to numbers in prose? If so, it would move into the core so there is one source of truth.

- How many coined terms per message is too many? This was untested; round 7 was stopped.
- Do the rules that won on explanatory replies also hold for updates while working and for PR descriptions? Untested.
