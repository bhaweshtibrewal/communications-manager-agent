<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Communications Manager Agent: A price rise, an outage, a layoff: the note that says the news and sounds like you. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Communications Manager: say hard news well, in your own voice

AI writer for company announcements: an AI agent skill for any AI assistant or agent.

<h3>A price rise, an outage, a layoff: the note that says the news and sounds like you.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/communications-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of note_lint.py on invented notes: ten flags on a price rise that hides the news, then none on the one that says it." width="100%"></picture></p>

</div>

**Communications Manager Agent** is a free, open-source AI agent skill. It helps with hard notes such as a price rise or a shutdown and flags words that hide the news. It also writes milestone announcements, founder notes, internal rally messages and repost captions in the sender's voice. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The right people hear it first</h3>

<img align="right" src="assets/row-1.svg" alt="The right people hear it first: quoted from the worked example" width="470">

Six hard notes come with who is told first and what to do in the 24 hours before.

<br clear="all">

<h3>Good news without the sales pitch</h3>

<img align="right" src="assets/row-2.svg" alt="Good news without the sales pitch: a captured run" width="470">

A milestone note thanks people. Words that sell are flagged.

<br clear="all">

<h3>Every figure has a source</h3>

<img align="right" src="assets/row-3.svg" alt="Every figure has a source: quoted from the worked example" width="470">

A claim nobody can back up is cut before the note goes out.

<br clear="all">

**What it won't do:** investor updates with financials (use the [Investor Relations Agent](https://github.com/bhaweshtibrewal/investor-relations-agent)) or campaigns and offers (use the [Product Marketing Manager Agent](https://github.com/bhaweshtibrewal/product-marketing-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### The six notes you cannot take back

A price rise, an outage, a missed target, a layoff, a co-founder who leaves, a shutdown. Each comes with a harmful version, a
version ready to change, who has to hear it first and what to do in the 24 hours before the send. The linter reads the
draft for words that hide the news and for the parts the reader needs. Captured from this repo (`examples/hard/`, invented):

```text
$ python3 note_lint.py hard/price-before.md --genre hard --about price
half an apology       any inconvenience
dressed as good news  excited
dressed as good news  reflect the value
news comes late       the first 45 words do not say it
not in the text       a way to answer you
not in the text       the old and the new price
not in the text       the date it starts
not in the text       how to leave or stay
exclamation           remove it
length                32 words, expected 60 to 350
32 words, 10 flag(s)
$ python3 note_lint.py hard/price-after.md --genre hard --about price
134 words, 0 flag(s)
```

1. Asks for the genre, sender, audience, channel and the facts with their sources.
2. Checks each figure and holds anything not yet true.
3. Picks a shape: founder note, short announcement, internal nudge or repost caption.
4. Drafts in the sender's voice with the right credit line.
5. Lints the draft (`scripts/note_lint.py`) for sales links, overclaim words, banned punctuation and length.
6. **Weekly leader programme.** Three or four pillars, a pick sheet the leader chooses from, a standing calendar and a week check for lengths, banned words, repeated openers and sources before the posting kit.
7. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/communications-manager-agent.md`, detects what
   it can and asks at most 3 questions with defaults (never a secret, never over your edits).

The script uses only the Python standard library. It drafts and never sends. Run the tests with `python3 tests/run_all.py`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/communications-manager-agent
cd communications-manager-agent/examples
python3 ../skills/communications-manager-agent/scripts/note_lint.py hard/price-before.md --genre hard --about price
python3 ../skills/communications-manager-agent/scripts/note_lint.py hard/price-after.md --genre hard --about price
python3 ../skills/communications-manager-agent/scripts/note_lint.py before/note.md --genre founder
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/communications-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only communications-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/communications-manager-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 3 short questions with a default for each and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/communications-manager-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus one standard-library Python script (`note_lint.py`) that runs only when you call it. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. A missing figure stays `[?]`.
- Bad news comes in the first two sentences, with the figure and the date.
- Anyone who would be hurt to read it in public hears it from the founder first.
- A founder note is not outreach. No booking links, no demo offers, no sales call to action.
- Say what happened and who did it. Do not imply a result the customer or the company did not get.
- A milestone drafted early is held until the number is true.
- Law, contracts, staff and money: general information. Name the point and say a professional checks it before the send.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We hit our first 1,000 customers. Draft a note from the founder to investors."
- "Write a short announcement email for partners about the milestone."
- "Nudge the team to read the new strategy update."
- "Give our CEO a caption to repost the launch news."
- "Make this milestone note warmer. It reads like a sales email."

## Example prompts

```text
Our platform processed its 10,000th order this week. Draft a warm note from our founder to investors and partners, with no sales pitch.

Write a two-line nudge asking the team to read the new hiring plan.

Set up a weekly thought-leadership programme for our founder: pillars, a pick sheet and the week check.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Communications Manager Agent is one folder in the open Agent Skills format (`skills/communications-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/communications-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install communications-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/communications-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only communications-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/communications-manager-agent
mkdir -p ~/.agents/skills && cp -R communications-manager-agent/skills/communications-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Communications Manager Agent?

Communications Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It helps with hard notes such as a price rise or a shutdown and flags words that hide the news. It also writes milestone announcements, founder notes, internal rally messages and repost captions in the sender's voice.

### Does Communications Manager Agent work with my AI assistant?

Yes. Communications Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Communications Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Communications Manager Agent installed?

Run `npx skills add bhaweshtibrewal/communications-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Communications Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install communications-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/communications-manager-agent
/plugin install communications-manager-agent@communications-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/communications-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/communications-manager-agent
cp -R communications-manager-agent/skills/communications-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/communications-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/communications-manager-agent/SKILL.mdthe workflow (Agent Skills format)
skills/communications-manager-agent/scripts/note_lint.py
skills/communications-manager-agent/references/genres, voice and credit, lint rules
tests/                            offline tests: python3 tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/communications-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/communications-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Communications%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/communications-manager-agent/edit/main/skills/communications-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Communications Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
