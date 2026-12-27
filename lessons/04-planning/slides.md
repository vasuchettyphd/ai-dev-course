---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 4 - Planning a project
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l4-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l4-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 4: Planning a project

From Prompt to Product: Vibe Coding Your Next Venture

---

<!-- _class: why big -->

## Why it matters for your venture

Many ventures fail because they build something nobody needs, not because they build it badly. A small, written, challenged plan is the cheapest place to be wrong.

**This lesson's readings:**

- Shape Up, chapter 3: Set Boundaries (Ryan Singer, 10 min)
- My LLM codegen workflow atm (Harper Reed, 15 min)

---

<!-- _class: sky big -->

## Today

- Why plan first
- Pick your idea: the too-big test, and keeping sensitive data out
- Your project repo, private
- Plan mode, then `/grill-me`
- `PLAN.md`, through a pull request
- Tickets on a board, in Obsidian
- Three ways to plan: plan mode, Superpowers and AWS AI-DLC
- The assignment, and next lesson

---

<!-- _class: big -->

## Why plan first

Claude Code builds exactly what you said, which is rarely what you meant.

| Layer | What it does | You get |
|---|---|---|
| **Plan mode** | Reads and thinks; can't change files | A first draft, on screen |
| **`/grill-me`** | Questions your plan, round by round | Sharper decisions |
| **`PLAN.md`** | The decisions, in a fixed outline, merged by PR | The plan, saved in your repo |

---

<!-- _class: big -->

## Pick your idea

A good idea:

- does **one job** for **one kind of person** (you count)
- fits in one sentence: "It takes ___ and gives me ___"
- uses data you can **type in, make up, or are allowed to use**
- has **3 to 5 must-haves**
- can be shown working in **3 minutes** in lesson 14

Bonus: a part where AI could help later (summarise, sort, draft).

---

<!-- _class: big -->

## The too-big test

Too big if it's "a platform", needs several kinds of users or logins, takes payments, copies live data from websites, or uses other people's private data.

| Too big | Just right |
|---|---|
| An app that runs my whole small business | Weekly sales spreadsheet in, one-page summary out |
| A tutor and student marketplace | A study planner for my exam dates |
| An AI financial adviser | A budget checker with my own limits (no bank connection) |
| A real estate investing platform | A rental deal screener for one listing (class example) |

---

## Example ideas, about the right size

1. Rental deal screener (the class example, in `example-project/`)
2. Freelance quote calculator
3. Club event budget planner
4. Sales summary from a spreadsheet export
5. Job application tracker with follow-up drafts
6. Product description writer for a small shop
7. Café reorder checker
8. Customer feedback sorter (public or made-up reviews)

---

<!-- _class: big -->

## Keep sensitive personal data out

Never in your project:

- health or medical information
- account, card or ID numbers
- other people's private information: customers, employees, classmates' grades
- passwords, keys, sign-in codes
- anything you aren't allowed to use

Use **made-up**, **public**, or your own non-sensitive data. (Again in lesson 13.)

---

<style scoped>section { font-size: 23px; } pre { font-size: 17px; }</style>

## Your project repo

In your terminal:

```bash
cd ~ && mkdir semester-project && cd semester-project && claude
```

Trust question: press the down arrow to choose **Yes, I trust this folder**, then press Enter (Enter alone picks **No, exit**, which quits).

**You joined the course organization in lesson 2.** If not: accept the invitation at github.com/uvu-mgmt4940r-s27.

`Shift + Tab` until `manual mode on`. Then ask Claude Code to create `README.md` with your idea, commit it, and:

```bash
gh repo create uvu-mgmt4940r-s27/semester-project-yourusername \
  --private --source=. --remote=origin --push
```

**Before you say Yes, look for `--private` and the organization's name.** Plain **Yes** for git, always.

Check github.com: the organization, **your** username in the repo's name, and the **Private** label.

---

<!-- _class: bigger -->

## Your instructor can already see it

The repo is in the **course organization**, `uvu-mgmt4940r-s27`, which your instructor owns.

- Nothing to invite, no collaborators to add
- You can't see your classmates' projects, and they can't see yours

**Don't make the repo public.**

---

<!-- _class: big -->

## Plan mode

`Shift + Tab` until the bottom line says `plan mode on`:

```text
auto mode on -> manual mode on -> accept edits on -> plan mode on
```

Or type `/plan` before your prompt (plan mode then stays on).

```text
I want to build this for my semester project: "...". I'm not a
programmer, and I have about eight weeks. Don't build anything yet.
Propose a plan: who it's for, the 3 to 5 must-haves, what to leave
out, what data it uses, and the first three build steps.
```

---

## Don't approve it for building

Claude shows the plan and asks `Would you like to proceed?`. Ours looked like this (labels may differ, for example on a class Team seat):

| Choice | Means |
|---|---|
| "Yes, and use auto mode" | **start building** |
| "Yes, manually approve edits" | **start building** |
| **"Tell Claude what to change"** | stay in plan mode, type what to change |

In this lesson: never Yes. Happy with it? Press `Esc`, then `Shift + Tab` until `manual mode on`. (`Shift + Tab` on the question itself approves.)

<p class="small">Claude Code keeps its own copy in ~/.claude/plans/. Your PLAN.md goes in your repo (step 6).</p>

---

## Install `/grill-me` (mattpocock-skills)

In Claude Code:

```text
/plugin install mattpocock-skills@claude-plugins-official
```

Choose **Install for you (user scope)**. Asked to? `/reload-plugins`.

Or in your terminal (ours):

```text
$ claude plugin install mattpocock-skills@claude-plugins-official
✔ Successfully installed plugin: mattpocock-skills@claude-plugins-official (scope: user)
```

"Not found in marketplace"? Add the official marketplace first (README, step 5a).

Check: type `/grill` and look for `/mattpocock-skills:grill-me (grill-me)`.

---

## Get grilled

```text
/grill-me Grill me on the plan you just proposed for my semester project.
```

Not in the list? `/mattpocock-skills:grill-me`

- **Rounds** of **numbered questions**, each with a **recommended answer**
- Reply by number: `1 yes. 2 no, only me. 3 I don't know yet.`
- Facts are Claude's job; **decisions are yours**. Push back.
- It writes **no files**. An edit prompt? Say **No**.

Note your **three hardest questions** and your answers.

---

## How it ends

It ends when nothing is left open, and **you** confirm you agree:

```text
Yes, we agree.
```

Out of time, or going in circles?

```text
Stop grilling, summarise the decisions so far
```

Anything undecided goes under **Open questions**.

Stopping before it ends (end of class)? Copy the summary into your note. Next time: `claude` in `~/semester-project`, `/grill-me`, paste it, add `Carry on grilling me from here.`

---

## `PLAN.md`: the fixed outline

```text
# Plan: <your project's name>
## Goal
## Who it's for
## Must-haves
## Not in this version
## Data it uses
## First three build steps
## Open questions
```

Be specific. "Easy to use" is vague. "Shows the week's total sales in dollars, and the top 3 products" is specific.

Worked example: `example-project/PLAN.md` (the deal screener).

---

<!-- _class: big -->

## Branch, pull request, merge

```text
Make a new branch called add-plan. On it, write PLAN.md from our
grilling session, with exactly these seven headings, in order: ...
Use my answers. Be specific. Show it to me before you commit.
```

Then: commit, push, `gh pr create` ("Add project plan").

On GitHub: **Files changed**, then **Merge pull request**, then **Confirm merge**.

Back in Claude Code: "Switch back to main and pull the latest changes from GitHub."

---

## Step 7: turn the plan into tickets

![bg right:46% contain](shots/obsidian-board-doing.png)

You are the product manager. Tickets are how you hand out the work.

1. Install **Obsidian** (free). Make a vault: `project-tickets`
2. `claude --add-dir`, so Claude Code can reach it
3. Ask for **one ticket per piece** of `PLAN.md`
4. Open **Board**: todo, doing, done
5. **Read every ticket.** Fix what's wrong

Drag a ticket to move it.

---

<!-- _class: big -->

<style scoped>table { font-size: 20px; }</style>

## Three ways to plan

| | Plan mode + /grill-me | Superpowers | AWS AI-DLC |
|---|---|---|---|
| How it plans | Draft, then rounds of numbered questions | One question at a time, 2-3 approaches, approve section by section | Phases, one stage at a time, approval gates |
| Produces | Nothing; you ask for `PLAN.md` | Design and plan files in `docs/superpowers/` | Records in `aidlc/`, ~40 skills in `.claude/` |
| Covers | Planning only | Plan, build, review, finish | Idea through to running it |
| Use it for | Deciding what to build | Building in small, tested steps | Team software projects |

You used the first today. Your instructor demos the other two.

---

## Superpowers: a full process too

<div class="wide-fig"><svg viewBox="0 0 1110 176"><g class="fade" style="--d:0.2"><text x="218" y="20" font-size="18" text-anchor="middle">planning: this lesson</text><text x="780" y="20" font-size="18" text-anchor="middle">building: lessons 5 and 6</text><path d="M10 30H426" stroke="#f59ac0" stroke-width="6"/><path d="M460 30H1100" stroke="#7fd3f7" stroke-width="6"/></g><g class="fade" style="--d:0.5"><rect x="10" y="48" width="191" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="105" y="96" font-size="23" text-anchor="middle">Brainstorm</text><text x="105" y="122" font-size="16" font-weight="600" text-anchor="middle">a design</text><text x="105" y="141" font-size="16" font-weight="600" text-anchor="middle">you approve</text></g><g class="fade" style="--d:0.75"><path d="M206 103.0H222" stroke="#111" stroke-width="4" fill="none"/><path d="M232 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.0"><rect x="235" y="48" width="191" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="330" y="96" font-size="23" text-anchor="middle">Plan</text><text x="330" y="122" font-size="16" font-weight="600" text-anchor="middle">small tasks, in</text><text x="330" y="141" font-size="16" font-weight="600" text-anchor="middle">a file</text></g><g class="fade" style="--d:1.25"><path d="M431 103.0H447" stroke="#111" stroke-width="4" fill="none"/><path d="M457 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="460" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="555" y="96" font-size="23" text-anchor="middle">Build</text><text x="555" y="122" font-size="16" font-weight="600" text-anchor="middle">test first, one</text><text x="555" y="141" font-size="16" font-weight="600" text-anchor="middle">agent per task</text></g><g class="fade" style="--d:1.75"><path d="M655 103.0H671" stroke="#111" stroke-width="4" fill="none"/><path d="M681 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.0"><rect x="684" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="780" y="96" font-size="23" text-anchor="middle">Review</text><text x="780" y="122" font-size="16" font-weight="600" text-anchor="middle">a fresh agent</text><text x="780" y="141" font-size="16" font-weight="600" text-anchor="middle">checks each task</text></g><g class="fade" style="--d:2.25"><path d="M880 103.0H896" stroke="#111" stroke-width="4" fill="none"/><path d="M906 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.5"><rect x="909" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="1005" y="96" font-size="23" text-anchor="middle">Finish</text><text x="1005" y="122" font-size="16" font-weight="600" text-anchor="middle">run the tests,</text><text x="1005" y="141" font-size="16" font-weight="600" text-anchor="middle">pull request</text></g></svg></div>

A free plugin. Like AI-DLC, it runs the **whole job**, not just the plan.

It won't start building until **you** have approved a design.

You use the planning half today (demo), and build with all of it **next lesson**.

---

## AWS AI-DLC: a full process, with gates

<div class="wide-fig"><svg viewBox="0 0 1110 130"><g class="fade" style="--d:0.3"><rect x="10" y="22" width="191" height="86" fill="#fff" stroke="#111" stroke-width="4"/><text x="105" y="72" font-size="21" text-anchor="middle">Initialization</text></g><g class="fade" style="--d:0.55"><path d="M206 65.0H222" stroke="#111" stroke-width="4" fill="none"/><path d="M232 65.0l-12 -8v16z" fill="#111"/><circle cx="218" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.8"><rect x="235" y="22" width="191" height="86" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="330" y="72" font-size="21" text-anchor="middle">Ideation</text></g><g class="fade" style="--d:1.05"><path d="M431 65.0H447" stroke="#111" stroke-width="4" fill="none"/><path d="M457 65.0l-12 -8v16z" fill="#111"/><circle cx="443" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:1.3"><rect x="460" y="22" width="191" height="86" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="555" y="72" font-size="21" text-anchor="middle">Inception</text></g><g class="fade" style="--d:1.55"><path d="M655 65.0H671" stroke="#111" stroke-width="4" fill="none"/><path d="M681 65.0l-12 -8v16z" fill="#111"/><circle cx="667" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:1.8"><rect x="684" y="22" width="191" height="86" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="780" y="72" font-size="21" text-anchor="middle">Construction</text></g><g class="fade" style="--d:2.05"><path d="M880 65.0H896" stroke="#111" stroke-width="4" fill="none"/><path d="M906 65.0l-12 -8v16z" fill="#111"/><circle cx="892" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:2.3"><rect x="909" y="22" width="191" height="86" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="1005" y="72" font-size="21" text-anchor="middle">Operation</text></g></svg></div>

Free and open source, from AWS. The pink dots are **gates**: it stops for you to approve, revise or skip.

It writes a record of **every stage**. Made for **team** projects that want it all written down.

Heavier than you need this term. Worth knowing it exists.

---

<style scoped>section { font-size: 23px; }</style>

## Trying them yourself (optional)

Only **after your `PLAN.md` PR is merged**, in a **throwaway folder**:

```bash
mkdir -p ~/planning-sandbox && cd ~/planning-sandbox && git init && claude
```

**Superpowers:** `/plugin install superpowers@claude-plugins-official`, then `/superpowers:brainstorming ...`. It's on in **every** folder, so remove it afterwards: `claude plugin uninstall superpowers@claude-plugins-official`, then `/reload-plugins`.

**AI-DLC** (Windows: the Ubuntu window). It gives Claude a very broad edit permission. Use its own folder:

```bash
mkdir -p ~/aidlc-sandbox && cd ~/aidlc-sandbox && git init
curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/download/v2.11.0/install.sh | sh
aidlc config --harness claude && aidlc doctor
```

<p class="small">Then /aidlc ... in Claude Code.</p>

---

<!-- _class: sky -->

## Assignment

One document with:

- Your **private** project repo's address in the course organization, and a screenshot showing **Private**
- The address of the **merged** PR that adds `PLAN.md`
- Your **three hardest `/grill-me` questions**, your answers, and how one changed your plan
- A screenshot of your **ticket board**

| Criterion | Points |
|---|---|
| Repo private (screenshot) and in the course organization | 3 |
| `PLAN.md`: outline (1), specific, no sensitive data (1), merged by PR (1). Ticket board (1) | 4 |
| Three grilling questions, answers, and what changed | 3 |

---

<!-- _class: sky bigger -->

## Next lesson: Building with AI

You build the **first steps of your `PLAN.md`**, with Superpowers.

Bring:

- your merged `PLAN.md`
- your open questions, answered if you can
