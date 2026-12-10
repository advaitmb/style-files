# How teams build design systems for AI interfaces

Research notes, December 2026. Read status for each source is in the table at the end: [V] means we read the page itself, [S] means we read a summary of the page made by a fetch tool, and [M] means the source was not opened in this session and is cited from its published version.

## Where things stand

Most large design systems now have a dedicated AI section, and they agree on more than they disagree. Every one we read asks for three things. The interface marks where AI is involved, the person can check and undo what the AI produced, and the AI asks before it does anything hard to reverse. Where they differ is in how much visual weight AI gets. IBM's Carbon gives AI its own look (a soft glow and gradient on any component that holds AI output), while Atlassian, GitLab and OpenAI's Apps SDK keep AI inside the ordinary system and mark it with a label or with attribution.

The newer work is about agents rather than chat. Component libraries such as Vercel's AI Elements now ship a fixed set of states for a tool call (pending, running, awaiting approval, completed, error, denied), and protocols such as Google's A2UI and MCP Apps let an agent compose an interface out of the host's own components. The open problems are accessibility of streamed text, and whether showing the AI's reasoning makes people trust it the right amount or just more.

The rest of this document goes pattern by pattern. Each section says what the sources agree on, where they differ, and what is still unsettled.

## Who publishes guidance, and what kind

The sources fall into four groups, and the group tells you how much a source constrains a design.

1. **Principles from research labs.** Microsoft's 18 Guidelines for Human-AI Interaction (Amershi et al., CHI 2019) and Google PAIR's People + AI Guidebook predate chat interfaces. They are organized by moment in the interaction ("initially", "during interaction", "when wrong", "over time") and say what to achieve, not what to draw. They are still the vocabulary that the newer systems borrow.
2. **Platform guidelines.** Apple's Human Interface Guidelines page on generative AI (new in June 2025, revised June 2026) and the guidance OpenAI gives app builders for ChatGPT. These tell third-party developers how to behave inside someone else's product.
3. **Enterprise design systems with AI sections.** IBM Carbon for AI, Red Hat's PatternFly AI and ChatBot extension, Atlassian's Rovo UI guidelines, SAP Fiori's AI and Joule design, Microsoft Fluent 2's Responsible AI page, and GitLab's Pajamas plus its Duo Agent Platform interaction patterns. These are the most concrete: named components, required labels, and approved wording.
4. **Component libraries and protocols.** Vercel AI Elements (React components for chat and agents), Google's A2UI, and MCP Apps. These encode patterns as code and data types, which makes them the most precise statement of what states an AI interface has to represent.

Two outside sources also shape the visible layer: the EU AI Act's Article 50 transparency duties, which apply from 2 August 2026, and the C2PA Content Credentials specification for provenance of media.

## Marking where AI is involved

Every source requires that people can tell AI output from human or system output. They differ in how.

**A label as the entry point.** Carbon's AI label is a small interactive marker attached to any component that contains AI output. Clicking it opens a popover that Carbon calls "the first layer of explainability", with a template of four sections: overview, supporting details, artifacts and resources, and additional actions. Carbon is strict about what the label is not: it "is not a UI icon and should not be used with buttons or other call-to-actions" such as regenerate, and it should not be used as decoration. PatternFly's bot messages carry a plain "AI" label. SAP's AI notice is text under the field ("Created with AI" or "Suggested by AI"), with an optional "Verify before use" line for high-risk content. SAP also scales the notice: with three or fewer AI fields each gets its own notice, and with more than three a single banner replaces them.

**A distinct look.** Carbon for AI goes further than a label. It uses "light-inspired effects like brightness, glow, and gradients to emphasize AI instances", applied to AI variants of twelve components (text input, data table, modal, tile and others). Carbon limits the glow so it keeps "accessible contrast with UI content", and says the styling is "strictly intended to identify any instances of AI".

**Attribution instead of styling.** Atlassian's guidelines frame the question as "who did what": "Make it clear who is working, who each agent acts for, and who made each change." This matters once agents edit shared work, because a label that says "AI" does not say which agent, acting for whom. The EU's new Article 50 guidelines take the same line for agents, which must disclose both that they are AI and whom they act for.

**What does not count as disclosure.** The EU guidelines (summarized by DLA Piper, August 2026) say the notice must be "specific, contextual, and delivered at the point of interaction". A line in the terms of service, a generic site-wide banner, or calling the bot an "assistant" is not enough. Machine-readable watermarks are required separately for synthetic media but do not count as a visible label. Fluent 2 asks for an approved disclaimer on every AI response, and Apple asks teams to "never trick someone into thinking they're interacting with or viewing content authored by a human".

**Where they disagree.** The open question is how much visual weight AI should get. Carbon's glow makes AI output stand out everywhere, and the other systems keep AI in the ordinary visual language. C2PA's UX guidance raises a cost of heavy labelling that applies here too: labelling some content "may lead viewers to assume unlabeled content is more likely real". C2PA also warns that "Made with AI" is vague because it does not say whether the content was fully or partly generated. SAP's two notice texts ("Created with AI" versus "Suggested by AI") are one attempt to be more specific.

## Reverting, editing and retrying

The second universal pattern is that AI output stays editable and reversible. Apple: "Make it easy for people to refine or revert generated results, and acknowledge when their corrections take effect", with Edit, Undo, Retry or Adjust placed near the content. Carbon builds this into the component. When a person edits AI content, the AI styling and label go away and a revert button takes their place, so the person can return to the AI version. Atlassian asks that "what's created" stay editable "so people can continue shaping it". Apple and PatternFly both suggest offering several versions of a result where the task allows it.

This is the oldest of the patterns. It restates HAX guideline 9 ("support efficient correction") and guideline 8 ("support efficient dismissal").

## Waiting, streaming and progress

Generative output is slow, so every system has to design the wait. Three layers show up.

**Before the first token.** Apple recommends specific progress messages over vague ones: instead of "Processing…", say "Finding substitutions for ingredients". PatternFly's message component has a loading state. Eric Bailey's accessibility article (Smashing Magazine, November 2026) adds the screen-reader side: if only an animation shows, announce "Loading" about five seconds after the request and repeat every five seconds, an interval he reports from his own user research.

**While text streams.** The visual convention is to render text as it arrives, but the accessible convention is different. Bailey recommends a single live region at the end of the page, no `aria-live` on individual messages, and announcing the reply once it is complete rather than token by token, because announcing partial text "can be choppy and hard to follow". Focus stays in the prompt box. Each message gets a visually hidden heading so screen-reader users can jump between messages. Streaming animations should switch off when the operating system asks for reduced motion. This gap is real in shipped products: Atlassian's public bug tracker has an open issue that Rovo's streamed answers are not announced to screen readers (ROVO-978).

**Guardrails during streaming.** PatternFly's conversation design guidance covers a case most systems skip. If a safety check stops a reply before it starts, show a system message so people do not wait for nothing. If it triggers mid-stream, replace the partial text with a standard refusal rather than removing it silently. PatternFly also suggests checking streamed content in small chunks and displaying only what has passed the check.

**Reasoning.** AI Elements' Reasoning component opens on its own while the model's reasoning streams, closes when the answer starts, and leaves a collapsed header such as "Thought for a few seconds". Its example merges several reasoning parts into one block so the interface does not show several "Thinking…" indicators. Bailey suggests letting screen-reader users turn off announcements for secondary activity like reasoning or file search while keeping it visible.

## Agent and tool states

Chat needs two states, waiting and done. Agents need many more, and this is where component libraries have become most specific. AI Elements' Tool component has seven states, each with a badge: `input-streaming` ("Pending"), `input-available` ("Running"), `approval-requested` ("Awaiting Approval"), `approval-responded` ("Responded"), `output-available` ("Completed"), `output-error` ("Error") and `output-denied` ("Denied"). Its companion components cover the rest of an agent run: Confirmation for approval requests, Plan for a streamed execution plan, Checkpoint for restoring the conversation to an earlier point, Context for how much of the context window is used and what it costs, and Question for when the agent stops to ask.

The guidance around these states agrees on three rules.

1. **Ask before acting irreversibly.** Apple: "Avoid automating destructive actions, like deleting photos, and actions that are hard to undo, like making a purchase on a person's behalf." Fluent 2 says agents need the user's approval before acting. Atlassian says to "know when to check first".
2. **Make the hand-off to the person obvious.** GitLab's Duo Agent Platform patterns ask agents to "make it obvious when transitioning from 'working' to 'review needed'", to mention only the people who must act, and to post a summary when a run ends, including when it fails ("graceful failures").
3. **Keep progress in one place.** GitLab asks agents to "update a single comment rather than creating multiple new comments", with step-by-step detail (tool calls and reasoning) in a separate sessions view. Atlassian's version of the same idea is "never make people babysit an agent".

## Interfaces the agent composes

A newer layer lets the AI return interface, not just text. Three approaches exist, and they differ in who controls the components.

- **OpenAI Apps SDK.** Third-party apps render inside ChatGPT in fixed display modes: an inline card, an inline carousel (3 to 8 items), fullscreen, or picture-in-picture. Apps must use system colors and fonts ("Don't use custom fonts, even in full screen modes"), and an inline card has at most two actions.
- **MCP Apps** (official MCP extension, January 2026). A tool points to a `ui://` resource holding HTML and JavaScript, which the host renders in a sandboxed iframe and talks to over JSON-RPC. Hosts can ask the user before a UI-initiated tool call runs. Clients at launch were Claude, Goose, VS Code Insiders and ChatGPT.
- **Google A2UI** (1.0 announced November 2026). The agent sends a description of the screen, and the client draws it using only components the developer has registered from its own design system. No agent-written code runs, and sensitive values are bound on the server so they never pass through the model.

The design-system consequence is that a team's component library becomes the vocabulary an agent can speak. A2UI makes this explicit, and Atlassian's guidance makes the same point from the other side: "Build on the real system… Treat the product as the spec."

## Sources and provenance

Citations are the main way systems let people check AI output. PatternFly's messages take a list of sources and show them as paginated cards with title, link and excerpt. AI Elements has an inline citation that shows the source on hover, alongside a separate sources list. Fluent 2 asks products to "make it easy for users to verify the sources and accuracy of AI output" but does not prescribe a format. Atlassian's version is "Make it easy to 'pop the hood'": "Show the work people can check, while it happens and afterwards."

For media, C2PA's UX guidance gives the most worked-out model, four levels of disclosure: L1 is a small indicator (the Content Credentials pin icon, which must not be modified), L2 is a short summary of who signed the content, when, and how it was made, L3 is the full edit history, and L4 is a forensic view usually outside the consumer product. This layered model matches Carbon's label-then-popover design, and is a reasonable template for text citations too.

## Errors, refusals and limits

The guidance on errors is mostly about wording. Apple: "If something goes wrong, describe what happened in plain language and offer a clear next step", and when a request is blocked, coach the person toward a request that will work (Image Playground says "Unable to use that description"). PatternFly suggests three moves for a refusal: help with the safe part, say why, and point to a related topic. Both ask products to state limitations up front. Apple's page also says to "clearly communicate that AI-generated content may contain errors" and to avoid AI-generated content where a hallucination could harm someone. SAP's notice text and Fluent 2's required disclaimer are the standard way systems carry that warning on every response.

On tone, PatternFly asks the assistant to sound "like a helpful colleague", personable but not claiming feelings. This matches HAX guideline 5 ("match relevant social norms").

## Feedback

Every system includes thumbs up and down on responses. The details differ. Apple says feedback must be voluntary and placed where it does not interrupt. Fluent 2 asks products to say why feedback is collected, to offer categories so people can report a specific problem, and to use neutral wording on the controls (no "Great!"). PatternFly ships the buttons but leaves the logic to the app. This is HAX guideline 15 ("encourage granular feedback").

## What is unsettled

**Does showing the work calibrate trust?** The design systems assume that citations, reasoning displays and explanations make trust more accurate. The research is mixed. Bansal et al. (CHI 2021) found that explanations made people more likely to accept the AI's answer whether or not it was right. Vasconcelos et al. (CSCW 2023) found that explanations reduce overreliance only when checking them is easier than doing the task yourself. No design system we read addresses this, and none tests whether its reasoning display changes how often people catch wrong answers.

**How much should AI look different?** Carbon's distinct style and the label-only approach of the others have not been compared in a published study that we found.

**Accessibility of streaming.** Bailey's recommendations are recent and based on his own user research. None of the design systems we read specifies live-region behaviour for streamed replies.

**Who did what, at scale.** Atlassian and the EU guidelines both ask agents to show whom they act for. No system we read has a worked pattern for showing several agents editing the same document.

## What this could mean for style-files

These are suggestions, not changes, since the design language's open questions are for the owner to settle. The design language lists "conventions for hovering and clicking" as still open. The layered model above (a small marker in the text, a summary on hover or click, the full record one step further) is the common answer across Carbon, C2PA and AI Elements, and could fit pages that research agents make. The agent tool states also suggest a vocabulary for the writing guide's "updates while working": the reader's question at each moment is which of these states the agent is in, and an update could name it.

## Sources

| Source | What it is | Read |
|---|---|---|
| [Amershi et al., Guidelines for Human-AI Interaction (CHI 2019)](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/) and [HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/) | 18 guidelines, grouped by moment in the interaction | [S] page; guideline wording [M] |
| [Google PAIR, People + AI Guidebook](https://pair.withgoogle.com/chapter/People%20+%20AI%20Guidebook%20-%20All%20Chapters.pdf) | Principles and worksheets for AI products | [M] |
| [Apple HIG, Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai) | Platform guidance, revised June 2026 | [V] |
| [IBM Carbon, AI label usage](https://carbondesignsystem.com/components/ai-label/usage/) | AI label and explainability popover | [S] |
| [IBM Carbon for AI](https://carbondesignsystem.com/guidelines/carbon-for-ai/) | AI visual style and AI component variants | [S] |
| [PatternFly, ChatBot messages](https://www.patternfly.org/patternfly-ai/chatbot/chatbot-messages) | Message component: loading, sources, actions | [S] |
| [PatternFly, Conversation design](https://www.patternfly.org/ai/conversation-design) | Tone, disclosure, refusals, guardrails in streaming | [S] |
| [Atlassian, AI interaction guidelines](https://atlassian.design/rovo-ui/ai-interaction-guidelines) | Eight guidelines for agents and attribution | [S] |
| [Atlassian ROVO-978](https://jira.atlassian.com/browse/ROVO-978) | Bug: streamed answers not announced to screen readers | Title only, from search |
| [SAP Fiori, AI notice](https://www.sap.com/design-system/fiori-design-ios/v25-4/in-app-ai-design/patterns/ai-notice) | AI notice text and scaling rules | [S] |
| [Microsoft Fluent 2, Responsible AI](https://fluent2.microsoft.design/responsible-AI/) | Labelling, disclaimers, feedback, agent approval | [S] |
| [GitLab, Agent interaction patterns](https://docs.gitlab.com/development/duo_agent_platform/agent_interaction_patterns/) | Agent progress, hand-off and failure summaries | [S] |
| [Vercel AI Elements](https://elements.ai-sdk.dev/), [Tool](https://elements.ai-sdk.dev/components/tool), [Reasoning](https://elements.ai-sdk.dev/components/reasoning) | React components for chat and agents | [S] |
| [OpenAI Apps SDK, UI guidelines](https://developers.openai.com/apps-sdk/concepts/ui-guidelines) | Display modes and visual rules for apps in ChatGPT | [S] |
| [MCP Apps announcement (26 Jan 2026)](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) | Interactive UI as an MCP extension | [S] |
| [Google, A2UI 1.0](https://developers.googleblog.com/en/a2ui-1-0-generative-ui) | Declarative agent UI from a registered component set | [S] |
| [Bailey, Making Immersive LLM Chat Experiences More Accessible (Smashing, Nov 2026)](https://smashingmagazine.com/2026/11/making-immersive-llm-chat-experiences-more-accessible/) | Live regions, focus and motion for streamed chat | [S] |
| [C2PA UX guidance 2.2](https://spec.c2pa.org/specifications/specifications/2.2/ux/UX_Recommendations.html) | Four levels of provenance disclosure | [S] |
| [DLA Piper, The EU's new guidelines on AI transparency (Aug 2026)](https://www.dlapiper.com/en-gb/insights/publications/2026/08/the-eus-new-guidelines-on-ai-transparency) | Article 50 duties, as summarized by a law firm | [S]; the guidelines themselves not read |
| [Bansal et al., Does the Whole Exceed its Parts? (CHI 2021)](https://arxiv.org/abs/2006.14779) | Explanations and over-acceptance | [M] |
| [Vasconcelos et al., Explanations Can Reduce Overreliance (CSCW 2023)](https://arxiv.org/abs/2212.06823) | When explanations help | [M] |

Not covered: Salesforce's Agentforce guidance (only blog posts turned up, no design-system page), Shape of AI's pattern catalogue (the catalogue page was not readable), and Nielsen Norman Group's articles (the site's fetch limit blocked them).
