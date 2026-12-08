# Writing research notes (for the writing guide)

[V] = read the primary text. [S] = secondary source, check before quoting.

## Headline
Every source agrees on one thing: the reader should never have to reconstruct what the writer meant.
- Lead with the point.
- Use concrete words, and name who did what.
- Keep reasoning in connected sentences, not fragments.

## Structure of a message
- **BLUF [S]**: put the bottom line in the first sentences.
  https://PlainLanguage.Gov/media/actionoff.pdf
- **Minto [V site / S book via Larson]**:
  - Give the summarizing idea before the ideas it summarizes.
  - Each level answers "why?" or "how?" about the level above it.
  - Each summary covers everything beneath it.
  - Readers who agree can stop early.
  - "You write primarily to tell people what they don't know."
  - https://lethain.com/pyramid-principle/
- **Inverted pyramid [V]**: the piece can be cut from the bottom and still give the main point.
  - Critics: it can work against narrative.
  - https://www.nngroup.com/articles/inverted-pyramid/
  - https://owl.purdue.edu/owl/subject_specific_writing/journalism_and_journalistic_writing/the_inverted_pyramid.html

## Sentences and words
- **Orwell [V]**
  - Stock phrases "construct your sentences for you, even think your thoughts for you."
  - "The great enemy of clear language is insincerity."
  - "Let the meaning choose the word."
  - The six rules: no stale figures of speech; short words over long ones; cut words you can cut; active over passive; plain English over jargon; and break any of these rather than say something barbarous.
  - https://www.orwell.ru/library/essays/politics/english/e_polit
- **Williams, Style [V]**
  - Make the characters the subjects and the actions the verbs.
  - Abstract nouns used as subjects are the warning sign. "Our lack of data prevented evaluation" becomes "Because we lacked data, we could not evaluate."
  - Put familiar information first and new information last.
  - Keep sentence subjects consistent across a passage.
  - Use these as revision diagnostics, not drafting rules.
  - https://musicsocialexperience.voices.wooster.edu/wp-content/uploads/sites/211/2019/02/Williams-and-Bizup-Style-Lesson-2.pdf
- **Gopen & Swan [V]**
  - The topic position (start of the sentence) holds old information and whose story it is. The stress position (end of the sentence) holds the new information.
  - Put the subject's verb right after the subject.
  - Give context before anything new.
  - "A sentence is too long when it has more viable candidates for stress positions than there are stress positions available." Length itself is not the problem.
  - The biggest failure: writers "unburdening themselves of their information" instead of meeting the reader's need.
  - Logical gaps appear when connections seem too obvious to the writer to state.
  - The aim is clarification, not simplification.
  - Each unit should make one point.
  - https://www.usenix.org/sites/default/files/gopen_and_swan_science_of_scientific_writing.pdf

## Explaining
- **Pinker [V]**
  - Classic style: show the reader something they can see for themselves. Write as an equal guiding their attention, not as someone covering themselves.
  - Curse of knowledge: it is hard to imagine not knowing what you know.
  - Cut metadiscourse ("verbiage about verbiage"); it helps the writer, not the reader.
  - Hedge as "a choice, not a tic."
  - Avoid "concepts about concepts" and nominalizations.
  - Avoid professional narcissism (writing about your field's internal concerns instead of what the reader cares about).
  - https://www.chronicle.com/article/why-academics-stink-at-writing/
- **Feynman**
  - Freshman-lecture story [V]: "I couldn't reduce it to the freshman level. That means we don't really understand it."
  - Knowing the name of something is not knowing it [S].
  - Cargo Cult Science [V]: "you must not fool yourself"; report what might make the result invalid.
  - The name "Feynman technique" comes from Scott Young (2011), not from Feynman [S].
  - https://calteches.library.caltech.edu/51/2/CargoCult.htm
  - https://kottke.org/17/06/if-you-cant-explain-something-in-simple-terms-you-dont-understand-it
- **Paul Graham [V]**
  - Simple words leave the reader energy for the ideas.
  - "If you say nothing simply, it will be obvious."
  - Write for an inattentive reader.
  - Make claims as strong as the evidence allows; "It's easy to make a statement correct by making it vague."
  - Qualify only what is actually uncertain; qualification is a skill.
  - http://paulgraham.com/simply.html
  - http://paulgraham.com/useful.html
  - http://paulgraham.com/writing44.html

## Formatting
- **Google tech writing [V]**
  - The opening sentence is the most important sentence of a paragraph. Paragraphs are 3-5 sentences, each one a unit of logic.
  - Numbered lists when order matters, bullets otherwise.
  - Tables for items with several attributes. If a cell needs more than two sentences, use another format.
  - Introduce every list with a sentence.
  - CL/PR descriptions: say why, not just what.
  - https://developers.google.com/tech-writing/one/lists-and-tables
  - https://google.github.io/eng-practices/review/developer/cl-descriptions.html
- **Bezos [V letter / S email]**
  - Narrative memos instead of slides. Bullets "flatten out any sense of relative importance, and ignore the interconnectedness of ideas."
  - https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders
- **Tufte [V notebook]**
  - Bullets show "effects without causes, actions without actors."
  - Write sentences instead.
  - Dense tables for data are fine.
  - https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/
- **Don Norman (counterpoint)**: https://jnd.org/in-defense-of-powerpoint/

## Status updates
- **Rogers & Lasky-Fink, Writing for Busy Readers [V]** (based on field experiments)
  - Fewer ideas and fewer requests per message.
  - Put key information where it is immediately visible.
  - Use enough formatting, but no more; bold only what matters most.
  - Say "so what?" and "why me?"
  - Make responding easy.
  - https://www.hks.harvard.edu/publications/writing-busy-readers
- **Kaplan-Moss [V]**
  - Order: status, highlights, risks, asks.
  - Readers assume anything you didn't mention doesn't warrant mention.
  - https://jacobian.org/2021/mar/5/exec-status-update/
- **Google SRE [V]**: the most important information goes at the top of the living incident doc.
  https://sre.google/sre-book/managing-incidents/

## Disagreements
1. **Amount of formatting.** Tufte and Bezos (reasoning survives only in prose) vs. Google, NN/g and Rogers (busy readers need help finding things).
2. **Answer first vs context first.** These work at different levels: answer first for the document or paragraph; context then new information inside a sentence.
3. **Brevity.** Orwell and Rogers favor it. Gopen & Swan reject word limits. Feynman says don't cut caveats that matter.
4. **Passive voice.** Orwell says avoid it. Gopen & Swan say it's fine when it keeps the paragraph's topic in the subject position.
5. **Hedging.** Everyone converges on the same rule: hedge exactly where you are uncertain, and nowhere else.
6. **Status of the advice.** All the sources present it as revision diagnostics, not mechanical rules.
