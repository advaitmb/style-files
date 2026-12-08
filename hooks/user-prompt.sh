#!/usr/bin/env bash
# Remind the agent of the writing checklist with every user message, so the reminder sits next to the reply
# being written instead of far back at session start. Keep it short: one copy stays in context per message.
cat <<'JSON'
{"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": "Before you send your reply, check it against the writing guide's \"Before sending\" list: your claims about your own work match the diff or output; every number has its unit; each connective names the real relation; each pointer names one thing; the words are literal; nothing arrives unannounced; recurring descriptions use a coined term; reasoning stays in prose, one line of reasoning per paragraph; there is no talk about the talk."}}
JSON
