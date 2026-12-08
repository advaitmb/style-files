# Running example

This example is invented. It shows one reply at two stages: a first draft that contains every failure the guide warns against, and the final version. Between the two, each fix is listed with the rule behind it.

**Situation.** You and a researcher have been fine-tuning a 7B language model. The earlier run's loss diverged at step 900. Since then, the training set has been deduplicated to remove near-copies of the test problems. The researcher asks: *"Why did the deduplicated run diverge so much later?"*

## First draft

> Dedup turned out to matter way more than expected. The dedup run diverged at 1,800 vs 900 (spike rate climbing from ~1,500; baseline had >10x-median grad norms from ~800). For comparison, the LR halving bought ~100. So dedup roughly doubled time-to-divergence.
>
> The obvious suspect is batch composition, and it's the wrong one. Tokens per step are fixed, and it's only 4% smaller. What's left is the removed docs. Two candidates — duplicated long docs (memorized → large grads on overfit) and base64 junk. It's worth noting that it could be noise.
>
> Logs can disambiguate.

## The fixes

| In the draft | Rule | Fix |
|---|---|---|
| Opens on a headline ("mattered way more than expected"), then a pile of numbers | Explaining something: tell it as our story, with the finding inside it | Start from what we did and why, then the surprise |
| "1,800 vs 900", "bought ~100" | Complete: a number carries its unit | "step 1,800", "about 100 steps" |
| ">10x-median grad norms" is described once, then referred to as "spike rate" | Coined terms | "(call these spike steps)" at first use, then "spike steps" every time after |
| "the LR halving" appears out of nowhere | Announced | "We had already tried to delay the divergence once, by halving the learning rate" |
| "So dedup roughly doubled..." follows the LR sentence, not the numbers | Complete: a connective names the relation to the sentence just before it | Drop the "So" and state the comparison directly |
| "bought", "suspect" | Literal | "delayed the divergence by", "explanation" |
| "and it's the wrong one" | Complete: "but" for a contrast | "but that can't be the cause" |
| "it's only 4% smaller": what is "it"? | Complete: each pointer names one thing | "the dataset shrank by only 4%" |
| "What's left is the removed docs" | Complete | "the difference must come from which documents deduplication removed" |
| Arrows, dashes, "junk" | Literal, Complete | Full sentences that say what each guess claims |
| "It's worth noting that" | Before sending, item 8 | Cut |
| "Logs can disambiguate." | Hung on an insight; updates say what to do | Say which log, what to compare, and that it costs no GPU time |

## Final version

> We deduplicated the training set to remove near-copies of the test problems, and that worked: the share of documents that overlap with the test set dropped from 3.1% to 0.2%. But deduplication also did something we hadn't planned for: the run diverged about 900 steps later than the earlier run did. The earlier run diverged at step 900, after a stretch in which many steps had a gradient norm more than ten times its running median (call these spike steps). With the deduplicated data, spike steps only started to appear around step 1,500, and the run diverged at step 1,800. We had already tried to delay the divergence once, by halving the learning rate, and that delayed it by about 100 steps. Deduplication wasn't meant to delay the divergence at all, and it delayed it by about 900 steps.
>
> The obvious explanation for those extra steps is that deduplication changed the batches, but that can't be the cause. Both runs pack sequences into batches of exactly one million tokens, so every step sees the same amount of text, and the dataset shrank by only 4%. The two runs share every other setting, so the difference must come from which documents deduplication removed. We don't yet know which of those documents mattered. Deduplication removed many copies of a few long documents, and the model may have memorized those copies and then produced large gradients on them. It also removed a cluster of malformed documents, mostly long base64 strings, which may cause spike steps on their own. And since we have only one run of each, the difference could also be noise.
>
> We can test these two explanations with the existing logs, without new GPU time. The data loader logs the document IDs in every batch. So we can take the spike steps from the earlier run and check whether their batches contained the repeated documents, the base64 documents, or neither.

The final version is longer than the draft, and that's fine. Its length comes from complete sentences and stated connections, which the reader would otherwise have to reconstruct.
