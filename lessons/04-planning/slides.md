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
  .side-shot { position: absolute; right: 70px; top: 190px; width: 600px; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  section.viz { padding-right: 560px; }
  .fig img { display: block; width: 100%; height: auto; }
  .fig small { color: #555; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; height: 260px; width: auto; max-width: 100%; object-fit: contain; margin: 0 auto 12px; }
  .split { display: flex; gap: 30px; align-items: flex-start; }
  .split > div { flex: 1; }
  .split figure { margin: 0; width: 370px; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 8px 10px; font-size: 17px; line-height: 1.25; }
  .split figure img { display: block; width: 100%; height: auto; margin-bottom: 6px; }
  .wide-shot { display: block; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg { display: block; width: 100%; height: auto; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig .q { border-left: 6px solid #f59ac0; padding-left: 10px; margin: 8px 0; }
  .fig .a { background: #b3def0; border: 2.5px solid #111; padding: 6px 10px; margin-top: 12px; font-family: monospace; font-size: 19px; }
  .cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin-top: 18px; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 12px 14px; font-weight: 700; font-size: 23px; line-height: 1.2; min-height: 128px; }
  .cards div small { display: block; font-weight: 400; font-size: 18px; margin-top: 8px; }
  .cards div:nth-child(4n+1) { background: #f5b9cf; } .cards div:nth-child(4n+3) { background: #b3def0; } .cards div:nth-child(8n+6), .cards div:nth-child(8n+8) { background: #f9c9a3; }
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

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:170px"><img src="img/juicero.jpg" alt="The Juicero press: a white and red kitchen machine with a green juice pack inside and a glass of green juice under it"><div class="cap"><b>Juicero, 2017.</b> A $400 Wi-Fi juicer. It raised about $120 million. Reporters squeezed the packs by hand, just as well. It shut down.<br><small>Photo: Juicero, via Fortune</small></div></div>

Many ventures fail because they build something nobody needs, not because they build it badly.

A small, written, challenged plan is the cheapest place to be wrong.

---

## Before class: two readings

<div class="two-up"><div><img src="img/shape-up-cover.png" alt="The cover of the book Shape Up, by Ryan Singer, published by Basecamp"><b>Shape Up</b>, chapter 3: Set Boundaries<br>Ryan Singer, 10 minutes</div><div><img src="img/harper-reed-greenfield.jpg" alt="A photo from Harper Reed's post: a long straight dirt road between a green field and a dry one, under a grey sky"><b>My LLM codegen workflow atm</b><br>Harper Reed, 15 minutes. Skim past the tool names<br><small style="font-size:16px;color:#555">Photo: Harper Reed, from the post</small></div></div>

---

<!-- _class: sky big -->

## Today

**Part 1: plan your project** (this session)

- Why plan first, and picking an idea the right size
- Your project repo, private
- Plan mode, then `/grill-me`
- `PLAN.md`, through a pull request, and the assignment

**Part 2: tickets, skills, two more ways to plan** (next session)

- Tickets on a board, in Obsidian
- Skills, plugins, a skill of your own, and your own marketplace
- A ten-minute try of Superpowers and AWS AI-DLC

---

<!-- _class: big -->

## Why plan first

Claude Code builds exactly what you said, which is rarely what you meant.

<div class="wide-fig"><svg viewBox="0 0 1110 170"><g class="fade" style="--d:0.3"><rect x="10" y="20" width="230" height="130" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="125.0" y="77" font-size="22" text-anchor="middle">Your idea</text><text x="125.0" y="103" font-size="16" font-weight="600" text-anchor="middle">in your head</text></g><g class="fade" style="--d:0.6"><path d="M246 85H274" stroke="#111" stroke-width="4" fill="none"/><path d="M286 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.8999999999999999"><rect x="290" y="20" width="230" height="130" fill="#fff" stroke="#111" stroke-width="4"/><text x="405.0" y="67" font-size="22" text-anchor="middle">Plan mode</text><text x="405.0" y="93" font-size="16" font-weight="600" text-anchor="middle">a first draft,</text><text x="405.0" y="114" font-size="16" font-weight="600" text-anchor="middle">on screen</text></g><g class="fade" style="--d:1.2"><path d="M526 85H554" stroke="#111" stroke-width="4" fill="none"/><path d="M566 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="570" y="20" width="230" height="130" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="685.0" y="67" font-size="22" text-anchor="middle">/grill-me</text><text x="685.0" y="93" font-size="16" font-weight="600" text-anchor="middle">hard questions,</text><text x="685.0" y="114" font-size="16" font-weight="600" text-anchor="middle">round by round</text></g><g class="fade" style="--d:1.7999999999999998"><path d="M806 85H834" stroke="#111" stroke-width="4" fill="none"/><path d="M846 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.0999999999999996"><rect x="850" y="20" width="230" height="130" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="965.0" y="67" font-size="22" text-anchor="middle">PLAN.md</text><text x="965.0" y="93" font-size="16" font-weight="600" text-anchor="middle">the decisions,</text><text x="965.0" y="114" font-size="16" font-weight="600" text-anchor="middle">saved in your repo</text></g></svg></div>

Each step makes the plan **smaller, clearer and harder to get wrong**.

---

<!-- _class: big viz -->

## Pick your idea

<style scoped>section { font-size: 26px; }</style>

<div class="fig"><svg viewBox="0 0 400 330"><g class="fade" style="--d:0.4"><rect x="40" y="10" width="320" height="74" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="200.0" y="39" font-size="22" text-anchor="middle">IN</text><text x="200.0" y="65" font-size="16" font-weight="600" text-anchor="middle">weekly sales spreadsheet</text></g><g class="fade" style="--d:.8"><path d="M200 88V112" stroke="#111" stroke-width="4"/><path d="M200 124l-9 -14h18z" fill="#111"/></g><g class="fade" style="--d:1.0"><rect x="40" y="128" width="320" height="74" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="200.0" y="157" font-size="22" text-anchor="middle">Your tool</text><text x="200.0" y="183" font-size="16" font-weight="600" text-anchor="middle">one job</text></g><g class="fade" style="--d:1.4"><path d="M200 206V230" stroke="#111" stroke-width="4"/><path d="M200 242l-9 -14h18z" fill="#111"/></g><g class="fade" style="--d:1.6"><rect x="40" y="246" width="320" height="74" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="200.0" y="275" font-size="22" text-anchor="middle">OUT</text><text x="200.0" y="301" font-size="16" font-weight="600" text-anchor="middle">a one-page summary</text></g></svg><div class="cap">It takes a sales spreadsheet and gives me a one-page summary.</div></div>

A good idea:

- does **one job** for **one kind of person**
- fits in one sentence: "It takes ___ and gives me ___"
- uses data you can **type in, make up, or are allowed to use**
- has **3 to 5 must-haves**
- can be shown working in **3 minutes** in lesson 14

Bonus: a part AI could help with later.

---

<!-- _class: big -->

## The too-big test

Too big: "a platform", several kinds of users, logins, payments, or other people's private data.

| Too big | Just right |
|---|---|
| An app that runs my whole small business | Weekly sales spreadsheet in, one-page summary out |
| A tutor and student marketplace | A study planner for my exam dates |
| An AI financial adviser | A budget checker with my own limits (no bank connection) |
| A real estate investing platform | A rental deal screener for one listing (class example) |

---

## Example ideas, about the right size

<div class="cards"><div class="fade" style="--d:0.20">Rental deal screener<small>a listing's numbers in, pass or fail out. The class example</small></div><div class="fade" style="--d:0.35">Freelance quote calculator<small>hours and rates in, a quote out</small></div><div class="fade" style="--d:0.50">Club event budget planner<small>costs and attendance in, break-even ticket price out</small></div><div class="fade" style="--d:0.65">Sales summary<small>a spreadsheet export in, one page out</small></div><div class="fade" style="--d:0.80">Job application tracker<small>your applications in, follow-ups out</small></div><div class="fade" style="--d:0.95">Product description writer<small>product facts in, a description out</small></div><div class="fade" style="--d:1.10">Café reorder checker<small>stock counts in, what to order out</small></div><div class="fade" style="--d:1.25">Customer feedback sorter<small>public or made-up reviews in, themes out</small></div></div>

---

<!-- _class: big viz -->

## Keep sensitive personal data out

<div class="fig"><svg viewBox="0 0 400 300"><g class="fade" style="--d:.4"><rect x="20" y="12" width="360" height="118" rx="10" fill="#f6eaa4" stroke="#111" stroke-width="4"/><circle cx="76" cy="60" r="24" fill="#fff" stroke="#111" stroke-width="4"/><path d="M44 112q32 -40 64 0" fill="#fff" stroke="#111" stroke-width="4"/><text x="130" y="52" font-size="20">A real customer</text><text x="130" y="80" font-size="17" font-weight="600">card 4111 ...  ID 555-...</text><text x="130" y="106" font-size="17" font-weight="600">health notes</text></g><g class="fade" style="--d:1.0"><path d="M30 20L370 122M370 20L30 122" stroke="#e0245e" stroke-width="5" stroke-linecap="round" opacity=".8"/></g><g class="fade" style="--d:1.6"><rect x="20" y="166" width="360" height="118" rx="10" fill="#b3def0" stroke="#111" stroke-width="4"/><circle cx="76" cy="214" r="24" fill="#fff" stroke="#111" stroke-width="4"/><path d="M44 266q32 -40 64 0" fill="#fff" stroke="#111" stroke-width="4"/><text x="130" y="206" font-size="20">"Made-up Maria"</text><text x="130" y="234" font-size="17" font-weight="600">invented numbers</text><text x="130" y="260" font-size="17" font-weight="600">or public data</text><path d="M318 232l16 18l34 -42" fill="none" stroke="#111" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g></svg></div>

Never in your project:

- health or medical information
- account, card or ID numbers
- other people's private information: customers, employees, classmates' grades
- passwords, keys, sign-in codes
- anything you aren't allowed to use

Use **made-up**, **public**, or your own non-sensitive data. (Again in lesson 13.)

---

<style scoped>section { font-size: 23px; } pre { font-size: 17px; }</style>

## Your project folder

In your terminal:

```bash
cd ~ && mkdir semester-project && cd semester-project && claude
```

1. Trust question: down arrow to **Yes, I trust this folder**, then Enter
2. `Shift + Tab` until `manual mode on`
3. Ask Claude Code to create `README.md` with your idea, and commit it

<p class="small">You joined the course organization in lesson 2. If not: accept the invitation at github.com/uvu-mgmt4940r-s27.</p>

---

## Create the repo, private

Ask Claude Code to create it (prompt: lesson page, step 3b). **It will ask to run:**

```bash
gh repo create uvu-mgmt4940r-s27/semester-project-yourusername \
  --private --source=. --remote=origin --push
```

**Before you say Yes:** find `--private` and the organization's name.

Choose plain **Yes**, never "Yes, and don't ask again".

Then check github.com: **your** username in the repo's name, and the **Private** label.

<img class="wide-shot" src="shots/github-private-label.png" alt="A repo's page on GitHub: the organization and repo name at the top, with a Private label beside the name" style="width:860px">

---

<!-- _class: bigger -->

## Your instructor can already see it

<div class="wide-fig"><svg viewBox="0 0 1110 236"><g class="fade" style="--d:.3"><rect x="10" y="52" width="1090" height="176" rx="14" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="1080" y="216" font-size="19" text-anchor="end">the course organization: uvu-mgmt4940r-s27</text></g><g class="fade" style="--d:.2"><circle cx="330" cy="20" r="13" fill="#fff" stroke="#111" stroke-width="4"/><text x="354" y="27" font-size="20">your instructor owns it, and sees every repo</text></g><g class="fade" style="--d:0.8"><path d="M330 36L150 88" stroke="#111" stroke-width="2.5" stroke-dasharray="5 6"/><rect x="40" y="90" width="220" height="92" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="150" y="130" font-size="21" text-anchor="middle">your project</text><text x="150" y="158" font-size="16" font-weight="600" text-anchor="middle">Private</text></g><g class="fade" style="--d:1.1"><path d="M330 36L420 88" stroke="#111" stroke-width="2.5" stroke-dasharray="5 6"/><rect x="310" y="90" width="220" height="92" fill="#fff" stroke="#111" stroke-width="4"/><text x="420" y="130" font-size="19" text-anchor="middle">a classmate&#39;s</text><text x="420" y="158" font-size="16" font-weight="600" text-anchor="middle">Private</text></g><g class="fade" style="--d:1.4"><path d="M330 36L690 88" stroke="#111" stroke-width="2.5" stroke-dasharray="5 6"/><rect x="580" y="90" width="220" height="92" fill="#fff" stroke="#111" stroke-width="4"/><text x="690" y="130" font-size="19" text-anchor="middle">a classmate&#39;s</text><text x="690" y="158" font-size="16" font-weight="600" text-anchor="middle">Private</text></g><g class="fade" style="--d:1.7"><path d="M330 36L960 88" stroke="#111" stroke-width="2.5" stroke-dasharray="5 6"/><rect x="850" y="90" width="220" height="92" fill="#fff" stroke="#111" stroke-width="4"/><text x="960" y="130" font-size="19" text-anchor="middle">a classmate&#39;s</text><text x="960" y="158" font-size="16" font-weight="600" text-anchor="middle">Private</text></g><g class="fade" style="--d:2.0"><path d="M285 84V188" stroke="#111" stroke-width="7"/><text x="285" y="76" font-size="15" text-anchor="middle">wall</text></g><g class="fade" style="--d:2.0"><path d="M555 84V188" stroke="#111" stroke-width="7"/></g><g class="fade" style="--d:2.0"><path d="M825 84V188" stroke="#111" stroke-width="7"/></g></svg></div>

- Nothing to invite, no collaborators to add
- You can't see your classmates' projects, and they can't see yours

**Don't make the repo public.**

---

<!-- _class: big -->

## Plan mode

`Shift + Tab` until the bottom line says `plan mode on`:

<div class="wide-fig"><svg viewBox="0 0 1110 96"><g class="fade" style="--d:0.3"><rect x="10" y="26" width="230" height="54" fill="#fff" stroke="#111" stroke-width="4"/><text x="125.0" y="61" font-size="21" text-anchor="middle">auto</text></g><g class="fade" style="--d:0.5"><path d="M246 53H274" stroke="#111" stroke-width="4" fill="none"/><path d="M286 53l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.7"><rect x="290" y="26" width="230" height="54" fill="#fff" stroke="#111" stroke-width="4"/><text x="405.0" y="61" font-size="21" text-anchor="middle">manual</text></g><g class="fade" style="--d:0.9"><path d="M526 53H554" stroke="#111" stroke-width="4" fill="none"/><path d="M566 53l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.1"><rect x="570" y="26" width="230" height="54" fill="#fff" stroke="#111" stroke-width="4"/><text x="685.0" y="61" font-size="21" text-anchor="middle">accept edits</text></g><g class="fade" style="--d:1.3"><path d="M806 53H834" stroke="#111" stroke-width="4" fill="none"/><path d="M846 53l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5000000000000002"><rect x="850" y="26" width="230" height="54" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="965.0" y="61" font-size="21" text-anchor="middle">plan</text></g><g class="fade" style="--d:1.9"><text x="1100" y="16" font-size="16" text-anchor="end">plan: reads and thinks, changes nothing. Next press: back to auto</text></g></svg></div>

Or type `/plan` before your prompt (plan mode then stays on).

```text
I want to build this for my semester project: "...". I'm not a
programmer, and I have about eight weeks. Don't build anything yet.
Propose a plan: who it's for, the 3 to 5 must-haves, what to leave
out, what data it uses, and the first three build steps.
```

<p class="small">Shortened here. Full prompt: lesson page, step 4b.</p>

---

## Don't approve it for building

Claude shows the plan and asks `Would you like to proceed?`. It looks something like this (labels may differ):

| Choice | Means |
|---|---|
| "Yes, and use auto mode" | **start building** |
| "Yes, manually approve edits" | **start building** |
| **"Tell Claude what to change"** | stay in plan mode, type what to change |

On **this question**: never Yes. Happy with it? Press `Esc`, then `Shift + Tab` until `manual mode on`. (`Shift + Tab` on the question itself approves.)

<p class="small">Claude Code keeps its own copy in ~/.claude/plans/. Your PLAN.md goes in your repo (lesson page, step 6).</p>

---

## Install `/grill-me` (mattpocock-skills)

A **plugin** is a free add-in for Claude Code. More on plugins later today.

In Claude Code:

```text
/plugin install mattpocock-skills@claude-plugins-official
```

If it asks who it's for: **Install for you (user scope)**. Asked to? `/reload-plugins`.

Check: type `/grill` and look for `/mattpocock-skills:grill-me (grill-me)`.

<img class="wide-shot" src="img/github-mattpocock-skills.png" alt="The skills repository on GitHub, by Matt Pocock: public, with 358 thousand stars" style="width:700px; margin-bottom:22px">

<p class="small">Its page on GitHub: github.com/mattpocock/skills. "Not found in marketplace"? Lesson page, step 5a.</p>

---

<!-- _class: viz -->

## Get grilled

<div class="fig" style="top:190px"><div class="fade" style="--d:.4"><b>Round 1</b></div><div class="q fade" style="--d:.9">1. Who uses it?<br><small>Recommended: only you.</small></div><div class="q fade" style="--d:1.5">2. Save past results?<br><small>Recommended: not in this version.</small></div><div class="q fade" style="--d:2.1">3. What counts as a pass?<br><small>Recommended: both rules met.</small></div><div class="a fade" style="--d:2.9">1 yes. 2 yes. 3 I don't know yet.</div><div class="cap">One round, and a reply.</div></div>

```text
/grill-me Grill me on the plan you just
proposed for my semester project.
```

- **Rounds** of **numbered questions**, each with a **recommended answer**
- Reply **by number**, in one message. "Yes" takes the recommendation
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

End of class? Type the line above and copy its reply into your notes. Next time: `/grill-me`, paste it, add `Carry on grilling me from here.`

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

<div class="wide-fig"><svg viewBox="0 0 1110 190"><g class="fade" style="--d:.3"><path d="M40 150H1070" stroke="#111" stroke-width="5"/><text x="40" y="182" font-size="18">main</text><circle cx="130" cy="150" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/></g><g class="fade" style="--d:.9"><path d="M130 150C200 150 190 56 260 56H800C870 56 860 150 930 150" stroke="#111" stroke-width="5" fill="none"/><text x="262" y="34" font-size="18">add-plan (a branch)</text></g><g class="fade" style="--d:1.5"><circle cx="420" cy="56" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="420" y="96" font-size="17" text-anchor="middle">write PLAN.md, commit</text></g><g class="fade" style="--d:2.1"><rect x="590" y="74" width="200" height="50" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="690" y="106" font-size="18" text-anchor="middle">pull request: read it</text></g><g class="fade" style="--d:2.7"><circle cx="930" cy="150" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/><text x="930" y="182" font-size="18" text-anchor="middle">merge</text></g></svg></div>

```text
Make a new branch called add-plan. On it, write PLAN.md from our
grilling session, with exactly these seven headings, in order: ...
Use my answers. Be specific. Show it to me before you commit.
```

Then ask Claude Code to commit, push and open a pull request. On GitHub: **Files changed**, **Merge pull request**, **Confirm merge**. Then pull `main`.

---

<!-- _class: sky -->

## Assignment: part 1

- Your **private** project repo's address in the course organization, and a screenshot showing **Private**
- The address of the **merged** PR that adds `PLAN.md`
- Your **three hardest `/grill-me` questions**, your answers, and how one changed your plan

| Criterion | Points |
|---|---|
| Repo private (screenshot) and in the course organization | 3 |
| `PLAN.md`: outline (1), specific and no sensitive data (1), merged by PR (2) | 4 |
| Three grilling questions, answers, and what changed | 3 |

---

<!-- _class: sky big -->

## Before next session: step 7a

<style scoped>section { padding-right: 560px; }</style>

<img class="side-shot" src="shots/obsidian-start.png" alt="Obsidian's first screen, with Create new vault at the top" style="width:440px; top:170px">

Install **Obsidian** at home: free, from obsidian.md/download.

- **Mac:** drag it into Applications
- **Windows:** run the installer, in Windows itself, not Ubuntu

This is its first screen. Part 2 starts from there.

---

<!-- _class: sky bigger -->

## Part 2: tickets, skills, two more ways to plan

Your plan is merged.

Now you turn it into **tickets**, learn what **skills** are, and see how two other tools plan.

---

## Turn the plan into tickets

<style scoped>section { padding-right: 700px; font-size: 26px; }</style>

<img class="side-shot" src="shots/obsidian-board-doing-crop.png" alt="The ticket board in Obsidian: five tickets in todo, one in doing">

Tickets are how you hand out the work.

1. Open **Obsidian**. Make a vault: `project-tickets`
2. `/exit`, then `claude --add-dir` and your vault's folder
3. Ask for **one ticket per piece** of `PLAN.md`
4. Open **Board**. Drag a ticket to move it
5. **Read every ticket.** Fix what's wrong

<p class="small">Windows: install Obsidian in Windows, not Ubuntu. The two start lines are on the lesson page, step 7c.</p>

---

## Make the vault

<style scoped>section { padding-right: 640px; }</style>

<img class="side-shot" src="shots/obsidian-create-vault.png" alt="Obsidian's Create local vault form: the name is project-tickets, with a Browse button for the location" style="width:540px; top:200px">

In Obsidian: **Create new vault**, then **Create**.

- **Vault name:** `project-tickets`
- **Location:** **Browse**. Mac: Documents. Windows: your user folder
- **Create vault**

A vault is just a folder of notes.

---

## What a ticket looks like

<style scoped>section { padding-right: 660px; }</style>

<img class="side-shot" src="shots/obsidian-ticket-crop.png" alt="One ticket open in Obsidian: status todo, then the headings What to build and Done when" style="width:560px; top:176px">

Each ticket is one note:

- **status:** todo, doing or done
- **What to build:** two or three sentences
- **Done when:** one check you can do yourself

Could **you** tell whether it's done? If not, rewrite it.

---

## What is a skill?

You've used a skill and installed a plugin. What are they?

<div class="wide-fig"><svg viewBox="0 0 1110 178"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="340" height="150" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="180" y="54" font-size="25" text-anchor="middle">CLAUDE.md</text><text x="180" y="90" font-size="18" font-weight="600" text-anchor="middle">always on, in this project</text><text x="180" y="134" font-size="19" text-anchor="middle">the rules on the kitchen wall</text></g><g class="fade" style="--d:0.9"><rect x="385" y="14" width="340" height="150" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="555" y="54" font-size="25" text-anchor="middle">A skill</text><text x="555" y="90" font-size="18" font-weight="600" text-anchor="middle">on when you call it, or when it fits</text><text x="555" y="134" font-size="19" text-anchor="middle">one recipe card</text></g><g class="fade" style="--d:1.5"><rect x="760" y="14" width="340" height="150" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="930" y="54" font-size="25" text-anchor="middle">A plugin</text><text x="930" y="90" font-size="18" font-weight="600" text-anchor="middle">a bundle you install</text><text x="930" y="134" font-size="19" text-anchor="middle">a kit: recipe cards and gadgets</text></g></svg></div>

A skill is a **saved set of instructions** in a file called `SKILL.md`.

Type `/` and its name, and Claude Code follows it. That's why `/grill-me` grills you.

---

## Plugins and the marketplace

<div class="wide-fig"><svg viewBox="0 0 1110 214"><g class="fade" style="--d:.3"><rect x="10" y="14" width="330" height="190" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="175" y="44" font-size="21" text-anchor="middle">A marketplace: a catalog</text><rect x="34" y="60" width="282" height="36" fill="#fff" stroke="#111" stroke-width="3"/><text x="175" y="84" font-size="17" text-anchor="middle">mattpocock-skills</text><rect x="34" y="106" width="282" height="36" fill="#fff" stroke="#111" stroke-width="3"/><text x="175" y="130" font-size="17" text-anchor="middle">superpowers</text><rect x="34" y="152" width="282" height="36" fill="#fff" stroke="#111" stroke-width="3"/><text x="175" y="176" font-size="17" text-anchor="middle">...and many more</text></g><g class="fade" style="--d:0.9"><path d="M350 108H458" stroke="#111" stroke-width="4" fill="none"/><path d="M470 108l-13 -8v16z" fill="#111"/><text x="410.0" y="96" font-size="16" text-anchor="middle">/plugin install</text></g><g class="fade" style="--d:1.2"><rect x="476" y="14" width="300" height="190" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="626" y="44" font-size="21" text-anchor="middle">A plugin: one bundle</text><text x="626" y="78" font-size="18" font-weight="600" text-anchor="middle">skills</text><text x="626" y="108" font-size="18" font-weight="600" text-anchor="middle">agents (lesson 6)</text><text x="626" y="138" font-size="18" font-weight="600" text-anchor="middle">hooks (lesson 13)</text><text x="626" y="168" font-size="18" font-weight="600" text-anchor="middle">links to other tools (lesson 11)</text></g><g class="fade" style="--d:1.8"><path d="M786 108H868" stroke="#111" stroke-width="4" fill="none"/><path d="M880 108l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.1"><rect x="886" y="54" width="214" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="993" y="102" font-size="21" text-anchor="middle">Your</text><text x="993" y="130" font-size="21" text-anchor="middle">Claude Code</text></g></svg></div>

`/plugin` to look around: **Discover**, **Installed**, **Marketplaces**. Free, not a shop.

**Plugins can run code on your computer.** Install only what a lesson names.

---

<!-- _class: viz -->

## Activity: write your own skill

<div class="fig" style="top:176px; font-size:20px"><div class="q fade" style="--d:.5"><b>name</b><br>what you type after the <code>/</code></div><div class="q fade" style="--d:1.1"><b>description</b><br>when Claude Code should use it</div><div class="q fade" style="--d:1.7"><b>$ARGUMENTS</b><br>whatever you type after the name</div><div class="q fade" style="--d:2.3"><b>the rest</b><br>the instructions</div></div>

Paste the prompt from the lesson page (step 8c). It creates this file:

```text
---
name: plain-english
description: Explain a file or a change in
  plain English. Use when I ask what
  something is or what just changed.
---

Explain $ARGUMENTS for someone who is
not a programmer.

1. One sentence: what it is for.
2. At most three short bullet points.
3. End with "Check:" and one thing to look at.
```

<p class="small">.claude/skills/plain-english/SKILL.md, shortened here.</p>

---

## Run it, change it, keep it

1. Run it: `/plain-english PLAN.md`. Not in the list? `/reload-skills`
2. In VS Code, add to `SKILL.md`: `4. Finish with one question for me.`
3. Save, and run it again. **No restart needed.**
4. Make **one change of your own**. Run it once more
5. Branch `add-skill`, pull request, merge

A skill is only instructions, and they're **yours to change**. Not handed in: you'll use it all term.

---

## Activity: your own marketplace (10 min)

<div class="wide-fig"><svg viewBox="0 0 1110 250" role="img" aria-label="A marketplace folder holds a catalog file and one plugin. The plugin holds its own small file and your skill."><g class="fade" style="--d:0.3"><rect x="10" y="10" width="1090" height="230" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="555.0" y="44" font-size="22" text-anchor="middle"></text><text x="555.0" y="70" font-size="16" font-weight="600" text-anchor="middle"></text></g><g class="fade" style="--d:0.3"><text x="34" y="46" font-size="22">my-marketplace: a folder</text></g><g class="fade" style="--d:0.9"><rect x="34" y="70" width="300" height="150" fill="#fff" stroke="#111" stroke-width="4"/><text x="184.0" y="104" font-size="22" text-anchor="middle">marketplace.json</text><text x="184.0" y="130" font-size="16" font-weight="600" text-anchor="middle">the catalog: one plugin listed</text></g><g class="fade" style="--d:1.5"><rect x="364" y="70" width="712" height="150" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="720.0" y="104" font-size="22" text-anchor="middle"></text><text x="720.0" y="130" font-size="16" font-weight="600" text-anchor="middle"></text></g><g class="fade" style="--d:1.5"><text x="388" y="104" font-size="22">my-tools: a plugin</text></g><g class="fade" style="--d:2.1"><rect x="388" y="122" width="320" height="82" fill="#fff" stroke="#111" stroke-width="4"/><text x="548.0" y="156" font-size="20" text-anchor="middle">plugin.json</text><text x="548.0" y="182" font-size="16" font-weight="600" text-anchor="middle">its name and version</text></g><g class="fade" style="--d:2.7"><rect x="732" y="122" width="320" height="82" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="892.0" y="156" font-size="20" text-anchor="middle">SKILL.md</text><text x="892.0" y="182" font-size="16" font-weight="600" text-anchor="middle">your plain-english skill</text></g></svg></div>

A marketplace is only a **folder with a list** in it. Put your skill in one, and it works in **every** project.

Paste the prompt from the lesson page (step 8g) in a new folder, `~/my-marketplace`.

---

## Add it, install it, run it

In a terminal:

```bash
cd ~
claude plugin validate ./my-marketplace
claude plugin marketplace add ./my-marketplace
claude plugin install my-tools@my-marketplace
```

In your project's Claude Code, `/reload-plugins`, then:

```text
/my-tools:plain-english PLAN.md
```

- A plugin's skill: **plugin name, colon, skill name**
- On GitHub, anyone can add it. That's how `superpowers` reached you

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

You used the first today. Now you try the other two, ten minutes each.

---

## Superpowers: five stages, idea to pull request

<div class="wide-fig"><svg viewBox="0 0 1110 176"><g class="fade" style="--d:0.2"><text x="218" y="20" font-size="18" text-anchor="middle">planning: a quick try today</text><text x="780" y="20" font-size="18" text-anchor="middle">building: you, from lesson 5</text><path d="M10 30H426" stroke="#f59ac0" stroke-width="6"/><path d="M460 30H1100" stroke="#7fd3f7" stroke-width="6"/></g><g class="fade" style="--d:0.5"><rect x="10" y="48" width="191" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="105" y="96" font-size="23" text-anchor="middle">Brainstorm</text><text x="105" y="122" font-size="16" font-weight="600" text-anchor="middle">a design</text><text x="105" y="141" font-size="16" font-weight="600" text-anchor="middle">you approve</text></g><g class="fade" style="--d:0.75"><path d="M206 103.0H222" stroke="#111" stroke-width="4" fill="none"/><path d="M232 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.0"><rect x="235" y="48" width="191" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="330" y="96" font-size="23" text-anchor="middle">Plan</text><text x="330" y="122" font-size="16" font-weight="600" text-anchor="middle">small tasks, in</text><text x="330" y="141" font-size="16" font-weight="600" text-anchor="middle">a file</text></g><g class="fade" style="--d:1.25"><path d="M431 103.0H447" stroke="#111" stroke-width="4" fill="none"/><path d="M457 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="460" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="555" y="96" font-size="23" text-anchor="middle">Build</text><text x="555" y="122" font-size="16" font-weight="600" text-anchor="middle">test first, one</text><text x="555" y="141" font-size="16" font-weight="600" text-anchor="middle">agent per task</text></g><g class="fade" style="--d:1.75"><path d="M655 103.0H671" stroke="#111" stroke-width="4" fill="none"/><path d="M681 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.0"><rect x="684" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="780" y="96" font-size="23" text-anchor="middle">Review</text><text x="780" y="122" font-size="16" font-weight="600" text-anchor="middle">a fresh agent</text><text x="780" y="141" font-size="16" font-weight="600" text-anchor="middle">checks each task</text></g><g class="fade" style="--d:2.25"><path d="M880 103.0H896" stroke="#111" stroke-width="4" fill="none"/><path d="M906 103.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.5"><rect x="909" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="1005" y="96" font-size="23" text-anchor="middle">Finish</text><text x="1005" y="122" font-size="16" font-weight="600" text-anchor="middle">run the tests,</text><text x="1005" y="141" font-size="16" font-weight="600" text-anchor="middle">pull request</text></g></svg></div>

A free plugin. It runs the **whole job**, and won't build until **you** approve a design.

You **try** the planning half today, and use all of it from **next lesson**.

<img class="wide-shot" src="img/github-superpowers.png" alt="The superpowers repository on GitHub, by Jesse Vincent: public, with 344 thousand stars" style="width:860px">

---

## AWS AI-DLC: five phases, with gates

<div class="wide-fig"><svg viewBox="0 0 1110 130"><g class="fade" style="--d:0.3"><rect x="10" y="22" width="191" height="86" fill="#fff" stroke="#111" stroke-width="4"/><text x="105" y="72" font-size="21" text-anchor="middle">Initialization</text></g><g class="fade" style="--d:0.55"><path d="M206 65.0H222" stroke="#111" stroke-width="4" fill="none"/><path d="M232 65.0l-12 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.8"><rect x="235" y="22" width="191" height="86" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="330" y="72" font-size="21" text-anchor="middle">Ideation</text></g><g class="fade" style="--d:1.05"><path d="M431 65.0H447" stroke="#111" stroke-width="4" fill="none"/><path d="M457 65.0l-12 -8v16z" fill="#111"/><circle cx="443" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:1.3"><rect x="460" y="22" width="191" height="86" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="555" y="72" font-size="21" text-anchor="middle">Inception</text></g><g class="fade" style="--d:1.55"><path d="M655 65.0H671" stroke="#111" stroke-width="4" fill="none"/><path d="M681 65.0l-12 -8v16z" fill="#111"/><circle cx="667" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:1.8"><rect x="684" y="22" width="191" height="86" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="780" y="72" font-size="21" text-anchor="middle">Construction</text></g><g class="fade" style="--d:2.05"><path d="M880 65.0H896" stroke="#111" stroke-width="4" fill="none"/><path d="M906 65.0l-12 -8v16z" fill="#111"/><circle cx="892" cy="41" r="9" fill="#f59ac0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:2.3"><rect x="909" y="22" width="191" height="86" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="1005" y="72" font-size="21" text-anchor="middle">Operation</text></g></svg></div>

Free and open source, from AWS. The pink dots are **gates**: it stops for you to approve, revise or skip.

Made for **team** projects that want it all written down. Heavier than you need this term.

---

<!-- _class: viz -->

## Try it: Superpowers (10 min)

<div class="fig" style="top:190px"><div class="fade" style="--d:.4"><b>Its first reply to us</b></div><div class="q fade" style="--d:1.0">Who reads this summary each week, and what do they do after reading it?</div><div class="cap fade" style="--d:1.8">One open question at a time, with its reason.</div></div>

After your `PLAN.md` pull request is merged:

1. A throwaway folder: `~/planning-sandbox`
2. Install `superpowers` (lesson page, step 9)
3. `/superpowers:brainstorming` and an idea in one sentence
4. Answer **three or four** questions
5. `Stop here. Don't build anything.`
6. Uninstall it. You install it again next lesson

How is this different from `/grill-me`?

---

<!-- _class: viz -->

## Try it: AWS AI-DLC (10 min)

<div class="fig" style="top:190px"><div class="fade" style="--d:.4"><b>Its first reply to us</b></div><table style="font-size:19px; margin:8px 0 0"><tr><th>Plan</th><th>Size</th></tr><tr><td>poc</td><td>4 stages</td></tr><tr><td>express</td><td>6 stages</td></tr><tr><td>classic</td><td>14 stages</td></tr><tr><td>mvp</td><td>19 stages</td></tr><tr><td>enterprise</td><td>29 stages</td></tr></table><div class="cap">A process you size to the job.</div></div>

1. Install it, in `~/aidlc-sandbox` (lesson page, step 9)
2. `/aidlc` and an idea in one sentence
3. Reply `poc`: the smallest plan
4. Choose **Guide me**. Answer its four questions
5. At "Does this all look correct?", **stop**: `/exit`

That last question is a **gate**. Nothing is written until you say so.

Who is this much process for?


---

<!-- _class: sky bigger -->

## Next lesson: Building with AI

You build **tickets 1 to 3**, the first steps of your `PLAN.md`, with Superpowers.

Bring:

- your merged `PLAN.md`
- your ticket board, in Obsidian
- your open questions, answered if you can
