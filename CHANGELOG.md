# Changelog

All notable changes to Communications Manager Agent are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `note_lint.py` did not see a phrase that runs over a line end, such as "book a" and "call" on the next line. It also missed
  "world's first" with the curly apostrophe that Word writes.
- Fixed: a link without `https://` such as `calendly.com/you` was not flagged as a booking link. Links to facebook.com and to a
  handbook were flagged by mistake.
- Fixed: "impact now" was flagged as "act now" and "awesome users" as "some users".
- Fixed: in a hard note "5 marketing jobs" counted as a date, "do not reply" counted as a way to answer and "$25" beside "$25.00" counted
  as the old and the new price. So a note with a missing part looked complete.
- Fixed: "we raise our prices", "we are laying off", "let two people go", "is stepping down" and "will leave" were reported as news that
  comes late, although they stood in the first sentence.
- Fixed: `--min 0` was ignored.
- Fixed: a word with an accent or a curly apostrophe was counted as two or more words.
- Fixed: a text with very long rows of digits, links or empty lines took minutes.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Communications Manager: say hard news well, in your own voice". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New `references/hard-messages.md`: price rise, outage, missed target, layoff, co-founder leaving and shutdown, each with a harmful and a ready version, who hears first, a 24-hour send order and points for a professional, with sources.
- `note_lint.py --genre hard --about ...` flags words that hide the news and lists the parts the reader needs that are not in the text. The good-news genres now also flag press release openings. An empty or unreadable draft stops with a message.
- `SKILL.md` is shorter. It drafts first from one old email and asks at most three questions after. Setup is optional.
- The worked example opens with a price rise worked to the end.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `communications-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
