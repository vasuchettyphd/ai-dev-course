---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 5 - Building with AI
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg { display: block; width: 100%; height: auto; }
  .fig img { display: block; width: 100%; height: auto; }
  .fig small { color: #555; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig .q { border-left: 6px solid #f59ac0; padding-left: 10px; margin: 8px 0; }
  .fig .a { background: #b3def0; border: 2.5px solid #111; padding: 6px 10px; margin-top: 12px; font-family: monospace; font-size: 19px; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; width: 100%; height: auto; margin: 0 0 12px; border: 2px solid #111; box-sizing: border-box; }
  .two-up svg { display: block; width: 100%; height: auto; margin-bottom: 8px; }
  .two-up small { color: #555; font-size: 17px; }
  .split { display: flex; gap: 30px; align-items: flex-start; }
  .split > div { flex: 1; }
  .split figure { margin: 0; width: 370px; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 8px 10px; font-size: 17px; line-height: 1.25; rotate: 1deg; }
  .split figure svg { display: block; width: 100%; height: auto; margin-bottom: 6px; }
  .wide-shot { display: block; margin: 10px 0 14px; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .yn { display: flex; gap: 28px; margin: 6px 0 14px; }
  .yn > div { flex: 1; border: 4px solid #111; box-shadow: 6px 6px 0 #111; padding: 10px 16px 6px; font-size: 20px; line-height: 1.28; }
  .yn .y { background: #b3def0; }
  .yn .n { background: #f5b9cf; }
  .yn h3 { font-size: 26px; margin: 0 0 6px; }
  .yn ul { margin: 0; padding-left: 22px; }
  .yn li { margin: 0 0 6px; }
  .cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin-top: 18px; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 12px 14px; font-weight: 700; font-size: 23px; line-height: 1.2; min-height: 128px; }
  .cards div small { display: block; font-weight: 400; font-size: 18px; margin-top: 8px; }
  .cards div:nth-child(4n+1) { background: #f5b9cf; } .cards div:nth-child(4n+3) { background: #b3def0; } .cards div:nth-child(4n+4) { background: #f9c9a3; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l5-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l5-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 5: Building with AI

From Prompt to Product: Vibe Coding Your Next Venture

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:150px"><img src="img/crowdstrike-sfo-npr.jpg" alt="An information screen at San Francisco International Airport showing a computer error message where the flight times should be"><div class="cap"><b>19 July 2024.</b> One faulty CrowdStrike update crashed about 8.5 million Windows computers. A bug in its own checker let it through.<br><small>Photo: Talia Smith/NPR. San Francisco airport that morning</small></div></div>

Small tested steps are how someone who is not a programmer builds something that keeps working.

They are also how you know what you have at the end of each day.

---

## Before class: two readings

<style scoped>.two-up { align-items: stretch; }</style>

<div class="two-up"><div><img src="img/willison-vibe-engineering.png" alt="The top of Simon Willison's blog post Vibe engineering: the title and its first paragraphs"><b>Vibe engineering</b><br>Simon Willison, 6 minutes<br><small>Image: simonwillison.net</small></div><div><img src="img/willison-vibe-coding.png" alt="The top of Simon Willison's blog post Not all AI-assisted programming is vibe coding (but vibe coding rocks)"><b>Not all AI-assisted programming is vibe coding</b><br>Simon Willison, 9 minutes<br><small>Image: simonwillison.net</small></div></div>

---

<!-- _class: sky viz -->

## Today

<div class="fig" style="top:120px"><svg viewBox="0 0 400 400" role="img" aria-label="The lesson in five steps: pick your tools, plan three steps, build test first, check it yourself, pull request and merge"><g class="fade" style="--d:0.30"><rect x="40" y="8" width="320" height="54" fill="#fff" stroke="#111" stroke-width="4"/><text x="200" y="42" font-size="21" text-anchor="middle">Pick your tools</text></g><g class="fade" style="--d:0.55"><path d="M200 66V78" stroke="#111" stroke-width="4" fill="none"/><path d="M200 90l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:0.80"><rect x="40" y="92" width="320" height="54" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="200" y="126" font-size="21" text-anchor="middle">Plan three steps</text></g><g class="fade" style="--d:1.05"><path d="M200 150V162" stroke="#111" stroke-width="4" fill="none"/><path d="M200 174l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:1.30"><rect x="40" y="176" width="320" height="54" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="200" y="210" font-size="21" text-anchor="middle">Build, test first</text></g><g class="fade" style="--d:1.55"><path d="M200 234V246" stroke="#111" stroke-width="4" fill="none"/><path d="M200 258l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:1.80"><rect x="40" y="260" width="320" height="54" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="200" y="294" font-size="21" text-anchor="middle">Check it yourself</text></g><g class="fade" style="--d:2.05"><path d="M200 318V330" stroke="#111" stroke-width="4" fill="none"/><path d="M200 342l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:2.30"><rect x="40" y="344" width="320" height="54" fill="#fff" stroke="#111" stroke-width="4"/><text x="200" y="378" font-size="21" text-anchor="middle">Pull request, merge</text></g></svg></div>

- What building with AI means
- Install Superpowers again
- Pick your tools, and read every install prompt
- Plan the first three steps with `writing-plans`
- Build with `subagent-driven-development`
- Usage limits
- Finish: check it yourself, pull request, merge, pull
- The assignment, and next lesson

---

## What building with AI means

Claude writes the code. **You** decide what gets built, read what it asks to do, and check the result.

<div class="wide-fig"><svg viewBox="0 0 1110 194" role="img" aria-label="A loop: write the test, run it and see it fail, write the code, run it and see it pass, a second Claude reviews, then the next build step"><g class="fade" style="--d:0.30"><rect x="10" y="14" width="184" height="104" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="102" y="62" font-size="21" text-anchor="middle">Write the test</text><text x="102" y="87" font-size="16" font-weight="600" text-anchor="middle">the answer, by hand</text></g><g class="fade" style="--d:0.55"><path d="M199 66H225" stroke="#111" stroke-width="4" fill="none"/><path d="M237 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.80"><rect x="239" y="14" width="184" height="104" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="331" y="62" font-size="21" text-anchor="middle">Run it: FAIL</text><text x="331" y="87" font-size="16" font-weight="600" text-anchor="middle">no code yet</text></g><g class="fade" style="--d:1.05"><path d="M428 66H454" stroke="#111" stroke-width="4" fill="none"/><path d="M466 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.30"><rect x="468" y="14" width="184" height="104" fill="#fff" stroke="#111" stroke-width="4"/><text x="560" y="62" font-size="21" text-anchor="middle">Write the code</text><text x="560" y="87" font-size="16" font-weight="600" text-anchor="middle">just enough</text></g><g class="fade" style="--d:1.55"><path d="M657 66H683" stroke="#111" stroke-width="4" fill="none"/><path d="M695 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.80"><rect x="697" y="14" width="184" height="104" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="789" y="62" font-size="21" text-anchor="middle">Run it: PASS</text><text x="789" y="87" font-size="16" font-weight="600" text-anchor="middle">the answers match</text></g><g class="fade" style="--d:2.05"><path d="M886 66H912" stroke="#111" stroke-width="4" fill="none"/><path d="M924 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.30"><rect x="926" y="14" width="184" height="104" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="1018" y="62" font-size="21" text-anchor="middle">Review</text><text x="1018" y="87" font-size="16" font-weight="600" text-anchor="middle">a second Claude</text></g><g class="fade" style="--d:2.90"><path d="M1018 122V156H102V136" stroke="#111" stroke-width="4" fill="none"/><path d="M102 122l-9 14h18z" fill="#111"/><text x="558" y="184" font-size="18" text-anchor="middle">then the next build step: small steps, one at a time</text></g></svg></div>

- **Tests first:** a test checks the code's answer against an answer worked out by hand
- **A review after every step:** by a second Claude, which didn't write the code

<p class="small">Superpowers' rule: "NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST".</p>

---

## The Superpowers skills you use

<style scoped>section { padding-right: 480px; } table { font-size: 21px; }</style>

<div class="fig" style="top:96px; width:340px; padding:12px 14px"><img src="img/github-superpowers-skills.png" alt="Part of the skills folder of the superpowers repository on GitHub, with the five skills this lesson uses marked in pink"><div class="cap">Its real skills folder. Pink: the five you use.<br><small>Image: github.com/obra/superpowers</small></div></div>

| Skill | What it does |
|---|---|
| `writing-plans` | Your three build steps become a plan file: tasks, tests, files |
| `subagent-driven-development` | A fresh Claude builds each task; another reviews it |
| `test-driven-development` | The tests-first rule each task follows |
| `using-git-worktrees` | Offers a separate folder: in this lesson, say **No** |
| `finishing-a-development-branch` | Runs the tests, then push and pull request |

<p class="small">More depth: advanced/grill-me-superpowers/. Optional extra: advanced/beads/.</p>

---

<style scoped>section { font-size: 25px; }</style>

## Install Superpowers, then branch

In your terminal: `cd ~/semester-project && claude`, then `manual mode on`. In Claude Code:

```text
/plugin install superpowers@claude-plugins-official
```

**Install for you (user scope)**, then `/reload-plugins` if asked. Check: `claude plugin list` (second terminal window) shows `Version: 7.0.0` or higher.

**Branch now, before Claude writes anything.** `Show me git status.` must say `nothing to commit, working tree clean`. Then:

```text
Switch to main and pull the latest changes from GitHub. Then make a
new branch called build-first-steps and switch to it.
```

<p class="small">Branch name taken? Use build-first-steps-2.</p>

---

<!-- _class: big -->

## Pick your tools

```text
Read PLAN.md. Recommend the simplest programming language and tools
for building its first three build steps. I'm not a programmer. It
must run on a Mac and on Windows in WSL (Ubuntu), and my laptop is
[...]. Prefer what's already installed, as few installs as possible,
and tests I can run with one command. Check what's already installed
first. Before you run any install command, explain in one or two
sentences what it installs and why, and wait for me to say go. Don't
create or change any files yet.
```

Usually **Python** or **Node.js**. Something else? "Can I do this with Python or Node.js instead?"

---

## Read every install prompt

Check three things: did Claude **explain it first**? Is it **for your laptop**? Is it on the **No** list?

| Laptop | Fine | Say **No** to |
|---|---|---|
| Mac, Apple chip | `brew install`, official `.pkg` | `apt`, `winget`, `.exe` |
| Intel Mac | official `.pkg` | `brew`, `apt`, `winget`, `.exe` |
| Windows (WSL) | `sudo apt install`, nvm | `brew`, `winget`, PowerShell, `.exe`, `.pkg` |

Always **No**: `--force`, `rm -rf`, `--break-system-packages`, `sudo pip`, any `curl | bash` (one exception: nodejs.org's nvm line on WSL, typed by you).

WSL `sudo`: choose No and **run it yourself** in a second Ubuntu window (not with `!` in Claude Code). Mac `.pkg`: asks in its own window. Never type a password into Claude.

---

<style scoped>section { font-size: 24px; }</style>

## Official install links

Check first, in a second terminal window: `python3 --version`, `node --version`

| | Python | Node.js (LTS) |
|---|---|---|
| **Mac, Apple chip or Intel** | 3.9 or higher already? Use it. Else python.org/downloads/macos, **macOS installer** | nodejs.org/en/download, **macOS Installer** |
| **Windows (WSL)** | Missing? `sudo apt update && sudo apt install -y python3 python3-venv` | nvm, from nodejs.org: type it yourself, one line at a time |

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.8/install.sh | bash
\. "$HOME/.nvm/nvm.sh"
nvm install 24
```

After an install: `/exit`, quit and reopen your terminal, `cd ~/semester-project && claude`, `manual mode on`, then "We chose Python with built-in unittest, no installs. It's installed. We're on the build-first-steps branch. Don't write any code yet: we plan first." Check `--version` in a second window.

---

## Plan the first three steps

Keep tool folders out of git first:

```text
Add .venv/, node_modules/, __pycache__/ and .claude/worktrees/ to
.gitignore (create it if it doesn't exist), and commit .gitignore on
this branch.
```

Then:

```text
/superpowers:writing-plans Write an implementation plan for only the
first three build steps in PLAN.md (the section "First three build
steps"), one task per step, nothing else. Use the language and tools
we just chose. Build each task test first, with tests I can run with
one command, and include at least one example worked out by hand.
I'm not a programmer, so keep each task small.
```

Saved to `docs/superpowers/plans/YYYY-MM-DD-<name>.md`

---

<!-- _class: viz -->

## Reading the plan

<div class="fig" style="top:120px"><svg viewBox="0 0 400 422" role="img" aria-label="The plan file drawn as a page: a header part, then Task 1 with five checkbox steps, then Task 2 and Task 3"><g class="fade" style="--d:0.30"><rect x="8" y="8" width="384" height="406" fill="#fff" stroke="#111" stroke-width="4"/><rect x="8" y="8" width="384" height="38" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="24" y="34" font-size="17">the plan file</text></g><g class="fade" style="--d:0.70"><text x="24" y="72" font-size="16">Goal, Architecture, Tech Stack</text><text x="24" y="96" font-size="16">Spec: your PLAN.md</text><text x="24" y="120" font-size="16">Global Constraints</text><text x="24" y="144" font-size="16">Review Focus: the risky cases</text></g><g class="fade" style="--d:1.30"><rect x="22" y="158" width="356" height="158" fill="#f5b9cf" stroke="#111" stroke-width="3.5"/><text x="36" y="183" font-size="18">Task 1: Files, then steps</text><rect x="38" y="194" width="14" height="14" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="62" y="207" font-size="16" font-weight="600">write the failing test</text><rect x="38" y="217" width="14" height="14" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="62" y="230" font-size="16" font-weight="600">see it fail</text><rect x="38" y="240" width="14" height="14" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="62" y="253" font-size="16" font-weight="600">write the code</text><rect x="38" y="263" width="14" height="14" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="62" y="276" font-size="16" font-weight="600">see it pass</text><rect x="38" y="286" width="14" height="14" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="62" y="299" font-size="16" font-weight="600">commit</text></g><g class="fade" style="--d:2.00"><rect x="22" y="326" width="356" height="34" fill="#b3def0" stroke="#111" stroke-width="3.5"/><text x="36" y="349" font-size="18">Task 2</text></g><g class="fade" style="--d:2.50"><rect x="22" y="368" width="356" height="34" fill="#f9c9a3" stroke="#111" stroke-width="3.5"/><text x="36" y="391" font-size="18">Task 3</text></g></svg></div>

Check:

- **exactly three tasks**, one per build step
- every task writes its **test first**
- an example **worked out by hand**, with its answer
- nothing from "Not in this version"

Then work out **your own** example by hand. You need it in step 7.

---

<style scoped>section { font-size: 23px; } pre { font-size: 17px; }</style>

## The deal screener's plan: Task 2, the buy-box check

`example-project/docs/superpowers/plans/2026-10-12-first-three-steps.md`

Hand-worked first: listing A cash-on-cash **5.744%** (fails the 10% rule); listing B cash flow **$430.53** (passes).

| Step | What happens |
|---|---|
| 1. Write the failing test | `tests/test_buybox.py`, e.g. `test_listing_a_fails_on_cash_on_cash_only` |
| 2. Run it, see it fail | `python3 -m unittest` |
| 3. Write the code | `dealscreener/buybox.py` |
| 4. Run it, see it pass | `python3 -m unittest` |
| 5. Commit | `git commit -m "Add the buy-box check with a reason for each rule"` |

```text
Step 2: ModuleNotFoundError: No module named 'dealscreener.buybox'
Step 4: Ran 21 tests ... OK
```

---

<style scoped>section { font-size: 26px; } .two-up { margin-top: 8px; margin-bottom: 18px; } .two-up > div { font-size: 21px; padding: 10px 14px; }</style>

## The handoff question

"Plan complete and saved to ... Which execution approach would you prefer?"

<div class="two-up"><div><svg viewBox="0 0 500 92" role="img" aria-label="Subagent-driven: each of three tasks gets a build and a review, then a whole-branch review"><g class="fade" style="--d:0.30"><text x="62" y="18" font-size="15" text-anchor="middle">Task 1</text><rect x="5" y="28" width="54" height="58" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="32" y="62" font-size="14" text-anchor="middle">build</text><rect x="65" y="28" width="54" height="58" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="92" y="62" font-size="14" text-anchor="middle">review</text></g><g class="fade" style="--d:0.70"><text x="188" y="18" font-size="15" text-anchor="middle">Task 2</text><rect x="131" y="28" width="54" height="58" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="158" y="62" font-size="14" text-anchor="middle">build</text><rect x="191" y="28" width="54" height="58" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="218" y="62" font-size="14" text-anchor="middle">review</text></g><g class="fade" style="--d:1.10"><text x="314" y="18" font-size="15" text-anchor="middle">Task 3</text><rect x="257" y="28" width="54" height="58" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="284" y="62" font-size="14" text-anchor="middle">build</text><rect x="317" y="28" width="54" height="58" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="344" y="62" font-size="14" text-anchor="middle">review</text></g><g class="fade" style="--d:1.60"><rect x="385" y="28" width="110" height="58" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="440" y="51" font-size="14" text-anchor="middle">whole-branch</text><text x="440" y="76" font-size="14" font-weight="600" text-anchor="middle">review</text></g></svg><b>Subagent-driven.</b> Fresh Claude per task, a review after each task, then a whole-branch review. Most thorough, uses more</div><div><svg viewBox="0 0 500 92" role="img" aria-label="Native: one Claude builds all three tasks, then one review at the end"><g class="fade" style="--d:0.60"><text x="190" y="18" font-size="15" text-anchor="middle">Tasks 1, 2 and 3</text><rect x="5" y="28" width="370" height="58" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="190" y="62" font-size="15" text-anchor="middle">one Claude builds it all</text></g><g class="fade" style="--d:1.60"><rect x="385" y="28" width="110" height="58" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="440" y="62" font-size="14" text-anchor="middle">one review</text></g></svg><b>Native</b> ("inline"). Claude builds it all itself; one review at the end. Cheaper</div></div>

**Choose Subagent-driven,** even if it recommends Native. First type `/usage` and write down what it shows (step 6a): your 'before' number.

```text
Subagent-driven. Before you start building, commit the plan file on
this branch if it isn't committed yet.
```

---

<!-- _class: big viz -->

## Before the build

<div class="fig" style="top:170px"><svg viewBox="0 0 400 266" role="img" aria-label="A ticket board with three columns: tickets 4 and 5 in todo, tickets 1, 2 and 3 in doing, nothing in done"><g class="fade" style="--d:0.20"><text x="70" y="28" font-size="19" text-anchor="middle">todo</text><rect x="10" y="40" width="120" height="216" fill="#fff" stroke="#111" stroke-width="4"/></g><g class="fade" style="--d:0.20"><text x="200" y="28" font-size="19" text-anchor="middle">doing</text><rect x="140" y="40" width="120" height="216" fill="#fff" stroke="#111" stroke-width="4"/></g><g class="fade" style="--d:0.20"><text x="330" y="28" font-size="19" text-anchor="middle">done</text><rect x="270" y="40" width="120" height="216" fill="#fff" stroke="#111" stroke-width="4"/></g><g class="fade" style="--d:0.40"><rect x="20" y="52" width="100" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="70" y="80" font-size="16" text-anchor="middle">Ticket 4</text></g><g class="fade" style="--d:0.40"><rect x="20" y="108" width="100" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="70" y="136" font-size="16" text-anchor="middle">Ticket 5</text></g><g class="fade" style="--d:0.90"><rect x="150" y="52" width="100" height="44" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="200" y="80" font-size="16" text-anchor="middle">Ticket 1</text></g><g class="fade" style="--d:1.50"><rect x="150" y="108" width="100" height="44" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="200" y="136" font-size="16" text-anchor="middle">Ticket 2</text></g><g class="fade" style="--d:2.10"><rect x="150" y="164" width="100" height="44" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="200" y="192" font-size="16" text-anchor="middle">Ticket 3</text></g></svg><div class="cap">Your board in Obsidian, before you start.</div></div>

On your board first: **Tickets 1 to 3** into **doing**.

Worktree question? "Would you like me to set up an isolated worktree?"

```text
No. Work here, on the
build-first-steps branch.
```

---

## The build: task by task

<div class="wide-fig"><svg viewBox="0 0 1110 228" role="img" aria-label="For each task an implementer builds and a reviewer checks, with a loop back for fixes; after task 3 comes a whole-branch review"><g class="fade" style="--d:0.20"><rect x="10" y="10" width="680" height="208" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="30" y="38" font-size="18">For each task</text></g><g class="fade" style="--d:0.60"><rect x="30" y="52" width="280" height="86" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="170" y="92" font-size="22" text-anchor="middle">Implementer</text><text x="170" y="117" font-size="15" font-weight="600" text-anchor="middle">test, fail, code, pass, commit</text></g><g class="fade" style="--d:1.00"><path d="M316 95H376" stroke="#111" stroke-width="4" fill="none"/><path d="M388 95l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.30"><rect x="390" y="52" width="280" height="86" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="530" y="92" font-size="22" text-anchor="middle">Reviewer</text><text x="530" y="117" font-size="15" font-weight="600" text-anchor="middle">checks it against the plan</text></g><g class="fade" style="--d:1.90"><path d="M530 142V176H170V156" stroke="#111" stroke-width="4" fill="none"/><path d="M170 142l-9 14h18z" fill="#111"/><text x="350" y="203" font-size="16" text-anchor="middle">Critical or Important? Fix, check again. Up to 5 rounds</text></g><g class="fade" style="--d:2.50"><path d="M696 95H826" stroke="#111" stroke-width="4" fill="none"/><path d="M838 95l-13 -8v16z" fill="#111"/><text x="764" y="76" font-size="16" text-anchor="middle">after Task 3</text></g><g class="fade" style="--d:2.80"><rect x="840" y="52" width="260" height="86" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="970" y="91" font-size="20" text-anchor="middle">Whole-branch review</text><text x="970" y="116" font-size="15" font-weight="600" text-anchor="middle">then "Rulings I made"</text></g></svg></div>

It runs **without stopping** between tasks.

- The implementer reports `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT` or `BLOCKED`
- The reviewer sorts what it finds: Critical, Important, Minor
- Fixes are for Critical or Important only

**Note one review finding.**

---

<style scoped>section { font-size: 24px; }</style>

## Yes or No during the build

<div class="yn"><div class="y fade" style="--d:.3"><h3>Yes</h3><ul><li>Create or edit files in your project</li><li>Run the tests</li><li><code>git add</code>, <code>git commit</code> on <code>build-first-steps</code>: plain Yes</li><li>An install it explained: plain Yes (WSL <code>sudo</code>: No, run it yourself)</li><li>Read-only: <code>git diff</code>, <code>git log</code>, <code>git merge-base</code>, <code>git status</code></li></ul></div><div class="n fade" style="--d:1.0"><h3>No</h3><ul><li>An install it didn't explain: "Explain this command first"</li><li>Anything that <b>changes</b> <code>main</code> (switch, checkout, merge, push, <code>branch -f</code>)</li><li><code>git push</code> (you push in step 7)</li><li><code>--force</code>, <code>reset --hard</code>, <code>git clean</code>, <code>rm -rf</code></li><li>At the end: any command with <code>rm -rf .superpowers/sdd/...</code>, even inside a longer one. No is fine: "Carry on without deleting it."</li></ul></div></div>

It only stops by itself for: can't-be-undone, security-sensitive, outside your project (push, merge, publish), or a plan too broken to guess.

---

<style scoped>section { font-size: 26px; }</style>

## The ledger: stop and carry on

<div class="split"><div>

`.superpowers/sdd/<plan-name>/progress.md`, in your project folder

- git ignores it
- Superpowers may ask to delete the folder when the build finishes, often inside a longer command: read it all, and say No to `rm -rf`

**Stop safely:** just after a task finishes, `Esc`, then `/exit`.

</div><figure><svg viewBox="0 0 350 190" role="img" aria-label="The ledger file: a first line SDD ledger, then Task 1 complete and Task 2 complete, with Task 3 still to do"><g class="fade" style="--d:0.30"><rect x="6" y="6" width="338" height="178" fill="#fff" stroke="#111" stroke-width="4"/><rect x="6" y="6" width="338" height="34" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="20" y="30" font-size="16">progress.md</text></g><g class="fade" style="--d:0.70"><text x="22" y="68" font-size="17" font-family="JetBrains Mono, monospace"># SDD ledger</text></g><g class="fade" style="--d:1.20"><rect x="16" y="77" width="318" height="28" fill="#b3def0"/><text x="22" y="98" font-size="17" font-family="JetBrains Mono, monospace">Task 1: complete</text></g><g class="fade" style="--d:1.80"><rect x="16" y="107" width="318" height="28" fill="#b3def0"/><text x="22" y="128" font-size="17" font-family="JetBrains Mono, monospace">Task 2: complete</text></g><g class="fade" style="--d:2.50"><text x="22" y="164" font-size="16" font-weight="600">Task 3: carry on from here</text></g></svg>A line is added as each task finishes.</figure></div>

**Carry on**: `claude` in `~/semester-project`, on `build-first-steps`:

```text
/superpowers:subagent-driven-development Continue the plan from the
ledger. The plan is docs/superpowers/plans/<your-plan-file>.md.
```

<p class="small">A worktree made anyway? git worktree list. On exit, choose Keep, never remove.</p>

---

<style scoped>section { font-size: 24px; }</style>

## Usage limits

<div class="wide-fig"><svg viewBox="0 0 1110 172" role="img" aria-label="Chats on claude.ai, your Claude Code conversation, the implementers and the reviewers all fill the same usage bar"><g class="fade" style="--d:0.20"><rect x="10" y="100" width="1090" height="34" fill="#fff" stroke="#111" stroke-width="4"/><text x="555" y="162" font-size="19" text-anchor="middle">one allowance: a five-hour session limit and a weekly limit</text></g><g class="fade" style="--d:0.50"><rect x="10" y="8" width="256" height="52" fill="#fff" stroke="#111" stroke-width="4"/><text x="138" y="41" font-size="19" text-anchor="middle">Chats on claude.ai</text><path d="M138 64V86" stroke="#111" stroke-width="4" fill="none"/><path d="M138 98l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:0.80"><rect x="12" y="102" width="150" height="30" fill="#f59ac0"/></g><g class="fade" style="--d:1.10"><rect x="288" y="8" width="256" height="52" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="416" y="41" font-size="19" text-anchor="middle">Claude Code: you</text><path d="M416 64V86" stroke="#111" stroke-width="4" fill="none"/><path d="M416 98l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:1.40"><rect x="162" y="102" width="180" height="30" fill="#f59ac0"/></g><g class="fade" style="--d:1.70"><rect x="566" y="8" width="256" height="52" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="694" y="41" font-size="19" text-anchor="middle">3 implementers</text><path d="M694 64V86" stroke="#111" stroke-width="4" fill="none"/><path d="M694 98l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:2.00"><rect x="342" y="102" width="290" height="30" fill="#f59ac0"/></g><g class="fade" style="--d:2.30"><rect x="844" y="8" width="256" height="52" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="972" y="41" font-size="19" text-anchor="middle">Reviewers, fixes</text><path d="M972 64V86" stroke="#111" stroke-width="4" fill="none"/><path d="M972 98l-9 -13h18z" fill="#111"/></g><g class="fade" style="--d:2.60"><rect x="632" y="102" width="280" height="30" fill="#f59ac0"/></g></svg></div>

- Shared by Claude and Claude Code. No published numbers.
- **Subagents use more:** their requests "count toward the same usage limits as your main conversation".
- `/usage`: usage bars, reset times, the subagents' share (`d` / `w`). The help article names `/status`.
- At the limit: `You've hit your session limit · resets 3:45pm`
- **Wait for the reset.** Leave Claude Code open and it continues by itself, or come back and "Continue the plan from the ledger".
- **Start early in the week.**

<p class="small">support.claude.com/en/articles/11145838 and code.claude.com/docs/en/costs</p>

---

<style scoped>section { padding-right: 520px; }</style>

## Finish: check it yourself

<div class="fig" style="top:170px; width:410px"><div class="fade" style="--d:.4"><b>By hand</b></div><div class="q fade" style="--d:.9">Monthly cash flow: $430.53</div><div class="fade" style="--d:1.6"><b>The program</b></div><div class="a fade" style="--d:2.1">Monthly cash flow: $430.53</div><div class="cap fade" style="--d:2.8">The deal screener, listing B: they match, to the cent. Use your own example.</div></div>

```text
Implementation complete. What would you like to do?
1. Merge back to main locally
2. Push and create a Pull Request
3. Keep the branch as-is (I'll handle it later)
```

**Don't answer yet.** In a second terminal window:

1. Run the tests yourself. **Screenshot.**
2. Run your program on **your own example**; compare with your hand-worked answer. **Screenshot.**

---

<!-- _class: big -->

## Then answer 2

<div class="wide-fig"><svg viewBox="0 0 1110 198" role="img" aria-label="The branch build-first-steps leaves main, gets five commits (.gitignore, the plan file, tasks 1, 2 and 3), then comes back to main through a pull request and a merge"><g class="fade" style="--d:0.30"><path d="M40 160H1070" stroke="#111" stroke-width="5"/><text x="40" y="190" font-size="18">main</text><circle cx="110" cy="160" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/></g><g class="fade" style="--d:0.70"><path d="M110 160C180 160 170 62 240 62H850C920 62 910 160 980 160" stroke="#111" stroke-width="5" fill="none"/><text x="242" y="40" font-size="18">build-first-steps (your branch)</text></g><g class="fade" style="--d:1.10"><circle cx="300" cy="62" r="13" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="300" y="100" font-size="16" text-anchor="middle">.gitignore</text></g><g class="fade" style="--d:1.45"><circle cx="420" cy="62" r="13" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="420" y="100" font-size="16" text-anchor="middle">plan file</text></g><g class="fade" style="--d:1.80"><circle cx="540" cy="62" r="13" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="540" y="100" font-size="16" text-anchor="middle">Task 1</text></g><g class="fade" style="--d:2.15"><circle cx="660" cy="62" r="13" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="660" y="100" font-size="16" text-anchor="middle">Task 2</text></g><g class="fade" style="--d:2.50"><circle cx="780" cy="62" r="13" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="780" y="100" font-size="16" text-anchor="middle">Task 3</text></g><g class="fade" style="--d:3.00"><rect x="880" y="6" width="210" height="40" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="985" y="32" font-size="17" text-anchor="middle">2: pull request</text></g><g class="fade" style="--d:3.40"><circle cx="980" cy="160" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/><text x="980" y="192" font-size="18" text-anchor="middle">merge, on GitHub</text></g></svg></div>

Answer **`2`**. Never 1.

Plain **Yes** to `git push` and `gh pr create`. Copy the PR address.

---

## Merge, pull, check

On GitHub: **Files changed** shows only the plan file, `.gitignore`, code and tests (no `.venv/`, `node_modules/`, `__pycache__/`), then **Merge pull request**, **Confirm merge**.

<img class="wide-shot" src="img/github-merge-button.png" alt="The bottom of a pull request's page on GitHub: No conflicts with base branch, and a green Merge pull request button" style="width:800px">

In Claude Code:

```text
Switch back to main and pull the latest changes from GitHub.
```

<p class="small">Keep your local build-first-steps branch until graded. Say No to deleting a branch or worktree. Committed to main? README rescue steps, typed by you.</p>

---

<!-- _class: big -->

## Done when

<style scoped>.cards div { font-size: 29px; min-height: 210px; padding: 16px 18px; } .cards div small { font-size: 22px; margin-top: 12px; }</style>

<div class="cards"><div class="fade" style="--d:.3">The PR is merged<small>with the plan file in <code>docs/superpowers/plans/</code></small></div><div class="fade" style="--d:.7">Your tests pass<small>on <code>main</code></small></div><div class="fade" style="--d:1.1">Your program matches<small>your hand-worked example</small></div><div class="fade" style="--d:1.5">Tickets 1 to 3 are in done<small>on your board</small></div></div>

---

<!-- _class: sky -->

## Assignment

- The **merged PR** address: plan file and the three build steps
- Screenshot: **tests passing**
- Screenshot: **your program on your own example**, hand-worked answer beside it
- Reflection: **one review finding** and what changed; roughly **how much usage** the build took

| Criterion | Points |
|---|---|
| Merged PR: plan file (1), three steps work (2), branch and PR (1) | 4 |
| Tests pass, and checked against a hand-worked example | 3 |
| Reflection: review finding (2), usage (1) | 3 |

---

<!-- _class: sky big -->

## Next lesson: Reviewing code

You learn to read and review what Claude built.

Bring:

- your merged first three steps
- the review finding you noted
- your `/usage` numbers from this lesson
