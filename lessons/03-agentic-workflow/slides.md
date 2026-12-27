---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 3 - The agentic AI workflow
style: |
  section { font-size: 28px; }
  table { font-size: 23px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.film { padding: 0; background: #0c0d12; }
  .film-frame { position: absolute; left: 0; top: 0; width: 100%; height: 100%; border: 0; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l3-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l3-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 3: The agentic AI workflow

From Prompt to Product: Vibe Coding Your Next Venture

---

<!-- _class: why big -->

## Why it matters for your venture

An agent can write a feature in minutes. Typing speed is no longer what holds you back.

What holds you back is **choosing the right thing** to build and **catching what is wrong** with it.

**This lesson's readings:**

- Claude Code: best practices for agentic coding (Anthropic, 15 min)
- Building effective agents (Anthropic, 10 min)

---

<!-- _class: sky big -->

## Today

- A chatbot answers. An agent **acts**
- How software teams work, and how that maps onto agents
- The workflow: **plan, build, review**
- What goes wrong when you skip a stage
- Why the reviewer must be fresh
- Live demo: the whole loop, once, on a tiny change
- The assignment, and next lesson

---

## A chatbot answers. An agent acts.

<div class="wide-fig"><svg viewBox="0 0 1110 330"><defs><marker id="a3a" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><g class="fade" style="--d:0.4"><rect x="60" y="60" width="250" height="150" fill="var(--sky)" stroke="#111" stroke-width="4"/><text x="185.0" y="102" font-size="30" font-weight="700" text-anchor="middle">1. LOOK</text><text x="185.0" y="136" font-size="19" text-anchor="middle" font-family="sans-serif">reads your files, or the</text><text x="185.0" y="162" font-size="19" text-anchor="middle" font-family="sans-serif">result of its last step</text></g><g class="fade" style="--d:1.0"><rect x="430" y="60" width="250" height="150" fill="var(--butter)" stroke="#111" stroke-width="4"/><text x="555.0" y="102" font-size="30" font-weight="700" text-anchor="middle">2. ACT</text><text x="555.0" y="136" font-size="19" text-anchor="middle" font-family="sans-serif">edits a file or</text><text x="555.0" y="162" font-size="19" text-anchor="middle" font-family="sans-serif">runs a command</text></g><g class="fade" style="--d:1.6"><rect x="800" y="60" width="250" height="150" fill="var(--hl)" stroke="#111" stroke-width="4"/><text x="925.0" y="102" font-size="30" font-weight="700" text-anchor="middle">3. CHECK</text><text x="925.0" y="136" font-size="19" text-anchor="middle" font-family="sans-serif">reads what happened,</text><text x="925.0" y="162" font-size="19" text-anchor="middle" font-family="sans-serif">decides what is next</text></g><path class="fade" style="--d:1.0" d="M314 135 H422" stroke="#111" stroke-width="5" marker-end="url(#a3a)"/><path class="fade" style="--d:1.6" d="M684 135 H792" stroke="#111" stroke-width="5" marker-end="url(#a3a)"/><path class="fade" style="--d:2.3" d="M925 214 V280 H185 V220" stroke="#111" stroke-width="5" fill="none" stroke-dasharray="10 7" marker-end="url(#a3a)"/><text class="fade" style="--d:2.3" x="555" y="312" font-size="21" text-anchor="middle">again and again, until the job is done or it needs you</text></svg></div>

Same model as lesson 1, now working in a loop with **tools**. The program that hands it the tools and asks your permission is the **harness**. Claude Code is a harness.

---

<!-- _class: big -->

## "Agentic" means done by an agent

- You describe the **result** you want
- The agent works out the **steps**, and takes them
- It stops when it is done, or when it needs you

Told only "build my app", it will build *something*, fast.

It may not be what you wanted. It may be wrong in ways you cannot see.

---

## You are the product manager now

<div class="wide-fig"><svg viewBox="0 0 1110 330"><defs><marker id="a3c" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="14" y="32" font-size="21">A SOFTWARE COMPANY: PEOPLE AT EVERY STEP</text><g class="fade" style="--d:0.60"><rect x="14" y="44" width="232" height="86" fill="var(--butter)" stroke="#111" stroke-width="3.5"/><text x="130" y="80" font-size="23" font-weight="700" text-anchor="middle">Product manager</text><text x="130" y="108" font-size="17" text-anchor="middle" font-family="sans-serif">writes the tickets</text></g><path class="fade" style="--d:0.90" d="M250 87 H282" stroke="#111" stroke-width="4.5" marker-end="url(#a3c)"/><g class="fade" style="--d:1.05"><rect x="289" y="44" width="232" height="86" fill="var(--butter)" stroke="#111" stroke-width="3.5"/><text x="405" y="80" font-size="23" font-weight="700" text-anchor="middle">Developers</text><text x="405" y="108" font-size="17" text-anchor="middle" font-family="sans-serif">build each ticket</text></g><path class="fade" style="--d:1.35" d="M525 87 H557" stroke="#111" stroke-width="4.5" marker-end="url(#a3c)"/><g class="fade" style="--d:1.50"><rect x="564" y="44" width="232" height="86" fill="var(--butter)" stroke="#111" stroke-width="3.5"/><text x="680" y="80" font-size="23" font-weight="700" text-anchor="middle">Reviewers, testers</text><text x="680" y="108" font-size="17" text-anchor="middle" font-family="sans-serif">check the work</text></g><path class="fade" style="--d:1.80" d="M800 87 H832" stroke="#111" stroke-width="4.5" marker-end="url(#a3c)"/><g class="fade" style="--d:1.95"><rect x="839" y="44" width="232" height="86" fill="var(--butter)" stroke="#111" stroke-width="3.5"/><text x="955" y="80" font-size="23" font-weight="700" text-anchor="middle">Product manager</text><text x="955" y="108" font-size="17" text-anchor="middle" font-family="sans-serif">signs off, ships</text></g><text class="fade" style="--d:2.4" x="14" y="202" font-size="21">YOU, WITH AGENTS</text><g class="fade" style="--d:2.70"><rect x="14" y="214" width="232" height="86" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text x="130" y="250" font-size="23" font-weight="700" text-anchor="middle">YOU</text><text x="130" y="278" font-size="17" text-anchor="middle" font-family="sans-serif">write the plan</text></g><path class="fade" style="--d:3.00" d="M250 257 H282" stroke="#111" stroke-width="4.5" marker-end="url(#a3c)"/><g class="fade" style="--d:3.15"><rect x="289" y="214" width="232" height="86" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text x="405" y="250" font-size="23" font-weight="700" text-anchor="middle">AI dev team</text><text x="405" y="278" font-size="17" text-anchor="middle" font-family="sans-serif">builds each task</text></g><path class="fade" style="--d:3.45" d="M525 257 H557" stroke="#111" stroke-width="4.5" marker-end="url(#a3c)"/><g class="fade" style="--d:3.60"><rect x="564" y="214" width="232" height="86" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text x="680" y="250" font-size="23" font-weight="700" text-anchor="middle">AI review team</text><text x="680" y="278" font-size="17" text-anchor="middle" font-family="sans-serif">checks the work</text></g><path class="fade" style="--d:3.90" d="M800 257 H832" stroke="#111" stroke-width="4.5" marker-end="url(#a3c)"/><g class="fade" style="--d:4.05"><rect x="839" y="214" width="232" height="86" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text x="955" y="250" font-size="23" font-weight="700" text-anchor="middle">YOU</text><text x="955" y="278" font-size="17" text-anchor="middle" font-family="sans-serif">decide, merge</text></g><text class="fade" style="--d:4.4" x="555" y="172" font-size="19" text-anchor="middle" font-family="sans-serif">same four steps, same hand-offs: weeks become hours</text></svg></div>

This is how software teams already work. The process is the same. The **team** is what changed.

---

<!-- _class: big -->

## Old team, new team

<style scoped>section { font-size: 29px; } table { font-size: 23px; }</style>

| Step | In a software company | With agents |
|---|---|---|
| Decide what to build | A product manager writes **tickets** | **You** write the plan and split it into tasks |
| Build it | Developers take a ticket each | An **AI dev team**: one agent per task |
| Check it | Other developers review, testers test | An **AI review team**: fresh agents read the change |
| Ship it | The manager signs off | **You** read the review, decide and merge |
| Time for one feature | Days to weeks | Minutes to hours |

You still own the two jobs no agent can take: **what to build**, and **is it good enough**.

---

## The workflow: plan, build, review

<div class="wide-fig"><svg viewBox="0 0 1110 380"><defs><marker id="a3b" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><g class="fade" style="--d:0.4"><rect x="40" y="70" width="290" height="150" fill="var(--sky)" stroke="#111" stroke-width="4"/><text x="185.0" y="112" font-size="30" font-weight="700" text-anchor="middle">PLAN</text><text x="185.0" y="146" font-size="19" text-anchor="middle" font-family="sans-serif">agent reads, asks,</text><text x="185.0" y="172" font-size="19" text-anchor="middle" font-family="sans-serif">proposes a plan</text></g><g class="fade" style="--d:0.7"><rect x="54" y="238" width="262" height="40" fill="#fff" stroke="#111" stroke-width="3"/><text x="185" y="265" font-size="19" font-weight="700" text-anchor="middle">YOU decide what to build</text><text x="185" y="52" font-size="19" text-anchor="middle">lesson 4</text></g><path class="fade" style="--d:1.1" d="M334 145 H402" stroke="#111" stroke-width="5" marker-end="url(#a3b)"/><g class="fade" style="--d:1.1"><rect x="410" y="70" width="290" height="150" fill="var(--butter)" stroke="#111" stroke-width="4"/><text x="555.0" y="112" font-size="30" font-weight="700" text-anchor="middle">BUILD</text><text x="555.0" y="146" font-size="19" text-anchor="middle" font-family="sans-serif">agent writes code and</text><text x="555.0" y="172" font-size="19" text-anchor="middle" font-family="sans-serif">tests, on a branch</text></g><g class="fade" style="--d:1.4000000000000001"><rect x="424" y="238" width="262" height="40" fill="#fff" stroke="#111" stroke-width="3"/><text x="555" y="265" font-size="19" font-weight="700" text-anchor="middle">YOU approve each step</text><text x="555" y="52" font-size="19" text-anchor="middle">lesson 5</text></g><path class="fade" style="--d:1.8" d="M704 145 H772" stroke="#111" stroke-width="5" marker-end="url(#a3b)"/><g class="fade" style="--d:1.7999999999999998"><rect x="780" y="70" width="290" height="150" fill="var(--hl)" stroke="#111" stroke-width="4"/><text x="925.0" y="112" font-size="30" font-weight="700" text-anchor="middle">REVIEW</text><text x="925.0" y="146" font-size="19" text-anchor="middle" font-family="sans-serif">a fresh agent reads</text><text x="925.0" y="172" font-size="19" text-anchor="middle" font-family="sans-serif">the change</text></g><g class="fade" style="--d:2.0999999999999996"><rect x="794" y="238" width="262" height="40" fill="#fff" stroke="#111" stroke-width="3"/><text x="925" y="265" font-size="19" font-weight="700" text-anchor="middle">YOU decide what to fix</text><text x="925" y="52" font-size="19" text-anchor="middle">lesson 6</text></g><path class="fade" style="--d:2.8" d="M925 282 V330 H185 V290" stroke="#111" stroke-width="5" fill="none" stroke-dasharray="10 7" marker-end="url(#a3b)"/><text class="fade" style="--d:2.8" x="555" y="364" font-size="21" text-anchor="middle">merge, then go round again with the next small change</text></svg></div>

Then run it (lesson 7), fix what breaks (lesson 8), and go round again.

---

<!-- _class: big -->

## Who does what

| Stage | The agent | You | Left behind |
|---|---|---|---|
| **Plan** | reads, asks, proposes | decide what to build, and what to leave out | `PLAN.md` |
| **Build** | writes code and tests on a branch | approve each step, keep it small | a pull request |
| **Review** | a fresh agent lists problems | decide what to fix, then merge | a merged pull request |

---

<!-- _class: big -->

## Skip a stage and this happens

- **No plan:** the agent fills the gaps with guesses
  - You get a working version of the **wrong thing**
- **No small steps:** one huge change nobody can read
  - You approve it without understanding it
- **No review:** bugs, made-up details and leaked passwords go into your product
  - Lesson 1: the model writes what is **likely**, not what is **true**

---

<!-- _class: big -->

## The reviewer must be fresh

The agent that wrote the code is the worst one to check it.

- It has the same blind spots it had while writing
- Its conversation is full of its own reasoning

A **fresh** session reads the change the way a stranger would.

In Claude Code, `/clear` wipes the conversation. In lesson 6 you use **three** fresh reviewers at once.

---

<!-- _class: sky bigger -->

## Your job changes

You are no longer the typist.

You **decide**: what to build, what to leave out, what to fix.

You **check**: does the plan make sense, does the change do what it says.

---

<!-- _class: big -->

## Live demo: the loop, once

A tiny change: `ideas.md`, your three starred ideas from lesson 1.

1. **Plan:** `Shift + Tab` to `plan mode on`, ask for a plan, change one thing
2. **Build:** a branch called `add-ideas`, a commit, a pull request
3. **Review:** `/clear`, then "Review the pull request. Don't change anything."
4. **Merge** on GitHub, then pull

Write one line per stage: what the agent did, what **you** decided.

---

<!-- _class: film -->
<!-- _paginate: false -->

<iframe class="film-frame" src="animation/index.html#embed" title="Film: one ticket goes through a software company the old way, with people, and the new way, with AI agents"></iframe>

---

<!-- _class: sky -->

## Assignment

One document with:

- The **plan** Claude Code proposed, and what you changed about it
- The address of your **merged** `add-ideas` pull request
- One paragraph: what you decided at each stage, and what review caught

| Criterion | Points |
|---|---|
| The plan, and what you changed about it | 3 |
| A merged pull request that adds `ideas.md` | 3 |
| A decision of yours at each stage, and something review caught | 4 |

---

<!-- _class: sky bigger -->

## Next lesson: Planning a project

You slow the first stage right down.

You choose the tool you'll build this term, and plan it properly.
