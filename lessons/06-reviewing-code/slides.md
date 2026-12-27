---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 6 - Reviewing code
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg { display: block; width: 100%; height: auto; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig small { font-size: 14px; color: #555; }
  .fig.photo { padding: 10px 10px 12px; }
  .fig.photo img { display: block; width: 100%; height: auto; border: 2.5px solid #111; box-sizing: border-box; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 12px 0 16px; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; width: 100%; height: auto; margin: 0 0 12px; border: 2px solid #111; box-sizing: border-box; }
  .two-up small { font-size: 14px; color: #555; }
  .split { display: flex; gap: 30px; align-items: flex-start; margin-top: 22px; }
  .split > div { flex: 1; }
  .split figure { margin: 0; width: 430px; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 8px 10px; font-size: 16px; line-height: 1.25; color: #555; }
  .split figure img { display: block; width: 100%; height: auto; margin-bottom: 6px; }
  .shot { display: flex; gap: 28px; align-items: flex-start; margin-top: 6px; }
  .shot .pic { position: relative; width: 740px; flex: none; border: 3px solid #111; box-shadow: 8px 8px 0 #111; background: #fff; }
  .shot .pic img { display: block; width: 100%; height: auto; }
  .pin { display: inline-block; width: 30px; height: 30px; line-height: 30px; border-radius: 50%; background: #f59ac0; border: 2.5px solid #111; color: #111; font-weight: 700; font-size: 18px; text-align: center; box-sizing: content-box; }
  .shot .pic .pin { position: absolute; translate: -50% -50%; }
  .shot .key { font-size: 23px; line-height: 1.25; }
  .shot .key div { margin: 0 0 13px; display: flex; gap: 12px; align-items: flex-start; }
  .shot .key .pin { flex: none; }
  .shot .key small { display: block; font-size: 15px; color: #555; margin-top: 14px; }
  .diff { background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; font-family: "JetBrains Mono", monospace; font-size: 16px; line-height: 1.75; margin: 12px 0 16px; font-variant-ligatures: none; }
  .diff div { white-space: pre; padding: 0 14px; }
  .diff .f { background: #111; color: #fff; font-weight: 700; }
  .diff .add { background: #c9f0d0; font-weight: 700; }
  svg text { font-weight: 700; fill: #111; }
  svg .mono { font-family: "JetBrains Mono", monospace; }
  svg .sub { font-weight: 600; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l6-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l6-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 6: Reviewing code

From Prompt to Product: Vibe Coding Your Next Venture

<p class="small">Nothing new to install: the same steps on every laptop.</p>

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig photo" style="top:170px"><img src="img/bbc-knight-capital.png" alt="A BBC News headline from 11 August 2012: High-frequency trading and the $440m mistake"><div class="cap"><b>Knight Capital, 2012.</b> New trading code went live with a mistake nobody caught. The firm lost $440 million in 45 minutes.<br><small>Image: BBC News</small></div></div>

You are accountable for what your product does, including the parts AI wrote.

Review is how you find problems before your customers do.

---

## Before class: two readings

<div class="two-up"><div><img src="img/reading-google.png" alt="The top of Google's page What to look for in a code review, with the headings Design and Functionality"><b>What to look for in a code review</b><br>Google, 8 minutes. "CL" means one change<br><small>Image: google.github.io/eng-practices</small></div><div><img src="img/reading-willison.png" alt="The top of Simon Willison's blog post Your job is to deliver code you have proven to work, dated 18th December 2025"><b>Your job is to deliver code you have proven to work</b><br>Simon Willison, 5 minutes<br><small>Image: simonwillison.net</small></div></div>

---

<!-- _class: sky big -->

## Today

- Why several reviewers
- Read a diff on GitHub
- Make three reviewer agents, and check they can only read
- Run all three at once, into `REVIEW.md`
- Triage: `Fix` or `Won't fix`, with a reason
- Fix test first, read the diff yourself, merge
- The assignment, and next lesson

---

## Why several reviewers

<style scoped>section { font-size: 26px; }</style>

A publisher sends a manuscript to a fact checker, a lawyer and a copy editor. Each reads for **one** thing.

<div class="wide-fig"><svg viewBox="0 0 1110 330" role="img" aria-label="Your build goes to three reviewers, each with one question. Their reports are combined into REVIEW.md, and you decide what to do."><g class="fade" style="--d:0.2"><rect x="10" y="115" width="170" height="100" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="95" y="160" font-size="22" text-anchor="middle">Your build</text><text x="95" y="186" font-size="16" class="sub" text-anchor="middle">from lesson 5</text></g><g class="fade" style="--d:0.6"><path d="M184 165H215V55H238M184 165H238M184 165H215V275H238" stroke="#111" stroke-width="4" fill="none"/><path d="M250 55l-14 -9v18zM250 165l-14 -9v18zM250 275l-14 -9v18z" fill="#111"/></g><g class="fade" style="--d:1.0"><rect x="250" y="10" width="400" height="90" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="450" y="45" font-size="21" class="mono" text-anchor="middle">does-it-work</text><text x="450" y="74" font-size="16" class="sub" text-anchor="middle">Right answers? Strong enough tests?</text></g><g class="fade" style="--d:1.3"><rect x="250" y="120" width="400" height="90" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="450" y="150" font-size="21" class="mono" text-anchor="middle">safe-and-private</text><text x="450" y="175" font-size="16" class="sub" text-anchor="middle">Passwords, keys or personal data</text><text x="450" y="195" font-size="16" class="sub" text-anchor="middle">where they shouldn't be?</text></g><g class="fade" style="--d:1.6"><rect x="250" y="230" width="400" height="90" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="450" y="260" font-size="21" class="mono" text-anchor="middle">plain-english</text><text x="450" y="285" font-size="16" class="sub" text-anchor="middle">Could a non-coder understand,</text><text x="450" y="305" font-size="16" class="sub" text-anchor="middle">run and trust it?</text></g><g class="fade" style="--d:2.1"><path d="M654 55H690V275H654M654 165H718" stroke="#111" stroke-width="4" fill="none"/><path d="M730 165l-14 -9v18z" fill="#111"/></g><g class="fade" style="--d:2.4"><rect x="730" y="100" width="180" height="130" fill="#fff" stroke="#111" stroke-width="4"/><text x="820" y="134" font-size="20" class="mono" text-anchor="middle">REVIEW.md</text><text x="820" y="164" font-size="16" class="sub" text-anchor="middle">Must fix</text><text x="820" y="187" font-size="16" class="sub" text-anchor="middle">Should fix</text><text x="820" y="210" font-size="16" class="sub" text-anchor="middle">Nice to have</text></g><g class="fade" style="--d:2.9"><path d="M914 165H948" stroke="#111" stroke-width="4" fill="none"/><path d="M960 165l-14 -9v18z" fill="#111"/></g><g class="fade" style="--d:3.2"><rect x="960" y="115" width="140" height="100" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="1030" y="160" font-size="21" text-anchor="middle">You decide</text><text x="1030" y="186" font-size="14" class="sub" text-anchor="middle">Fix or Won't fix</text></g></svg></div>

Each one **only reports**, with file and line. **You** decide what to do.

<p class="small">Lesson 5's reviewers checked each step against the plan. In this lesson: the whole build, for what the plan doesn't spell out.</p>

---

## The ready-made version (optional)

Anthropic's `pr-review-toolkit` plugin: six reviewers (comments, test gaps, silent failures, type design, code quality, simplifying).

```text
/plugin install pr-review-toolkit@claude-plugins-official
/reload-plugins
/pr-review-toolkit:review-pr
```

<div class="split"><div>

- Its agent files have **no `tools` line**, so they **can** edit files
- `code-simplifier` is designed to rewrite code
- Built-in `/code-review`: its `--fix` option changes files

</div><figure><img src="img/pr-review-toolkit.png" alt="The plugin's README on GitHub: PR Review Toolkit, a collection of specialized agents for pull request review. This plugin bundles 6 expert review agents.">Image: github.com/anthropics/claude-plugins-official</figure></div>

In this lesson: **your own three reviewers, which can't change anything.**

<p class="small">Toolkit at commit f359d43b4060. Its pull request check may print a harmless error.</p>

---

## Read a diff

On your lesson 5 pull request, click **Files changed**.

<div class="shot"><div class="pic"><img src="img/github-diff.png" alt="A Files changed page on GitHub: one box for README.md, with two red lines that were removed and two green lines that were added"><span class="pin fade" style="--d:0.4; left:75%; top:6%">1</span><span class="pin fade" style="--d:0.8; left:33%; top:28%">2</span><span class="pin fade" style="--d:1.2; left:88%; top:54.5%">3</span><span class="pin fade" style="--d:1.6; left:88%; top:76.5%">4</span><span class="pin fade" style="--d:2.0; left:59%; top:17%">5</span><span class="pin fade" style="--d:2.4; left:95%; top:19%">6</span></div><div class="key"><div><span class="pin">1</span><span>The <b>Files changed</b> tab</span></div><div><span class="pin">2</span><span>One box per file</span></div><div><span class="pin">3</span><span><code>-</code> red: removed</span></div><div><span class="pin">4</span><span><code>+</code> green: added</span></div><div><span class="pin">5</span><span>Gear: <b>unified</b> (one column) or <b>split</b> (old beside new)</span></div><div><span class="pin">6</span><span><code>...</code> then <b>View file</b>: the whole file</span></div><small>Image: github.com/google/eng-practices, pull request 26</small></div></div>

---

## Don't follow a part? Ask

Copy the lines, then in Claude Code:

```text
Explain this change in plain English: <paste>
```

The deal screener's fix for finding #8 is **one green line**:

<div class="diff"><div class="f">example-project/dealscreener/buybox.py</div><div>  def money(amount: float) -> str:</div><div>      """Format dollars, for example 1234.5 -> '$1,234.50' and -50 -> '-$50.00'."""</div><div class="add fade" style="--d:0.8">+     amount = round(amount, 2)  # so -0.004 shows as $0.00, not -$0.00</div><div>      sign = "-" if amount &lt; 0 else ""</div></div>

It rounds first, so a tiny negative number prints `$0.00`, not `-$0.00`.

<p class="small">Deal screener's lesson 6 changes (works once lesson 6 is published): github.com/vasuchettyphd/ai-dev-course/compare/lesson-05...lesson-06</p>

---

## Branch first

<style scoped>section { font-size: 26px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 150" role="img" aria-label="A branch called review-fixes leaves main, collects the three reviewer files, REVIEW.md and the fixes, then joins main again through a pull request."><g class="fade" style="--d:0.2"><path d="M40 110H1052" stroke="#111" stroke-width="5" fill="none"/><path d="M1068 110l-16 -10v20z" fill="#111"/><text x="40" y="92" font-size="19" class="mono">main</text></g><g class="fade" style="--d:1.2"><path d="M240 110C290 110 290 45 340 45H800C850 45 850 110 900 110" stroke="#111" stroke-width="5" fill="none"/><text x="560" y="86" font-size="18" class="mono" text-anchor="middle">review-fixes</text></g><g class="fade" style="--d:0.7"><circle cx="240" cy="110" r="11" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="240" y="142" font-size="16" text-anchor="middle">branch first</text></g><g class="fade" style="--d:1.6"><circle cx="400" cy="45" r="11" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="400" y="22" font-size="16" text-anchor="middle">3 reviewer files</text></g><g class="fade" style="--d:2.0"><circle cx="560" cy="45" r="11" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="560" y="22" font-size="16" text-anchor="middle">REVIEW.md</text></g><g class="fade" style="--d:2.4"><circle cx="720" cy="45" r="11" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="720" y="22" font-size="16" text-anchor="middle">fixes</text></g><g class="fade" style="--d:2.8"><circle cx="900" cy="110" r="11" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="900" y="142" font-size="16" text-anchor="middle">pull request, then merge</text></g></svg></div>

In your terminal: `cd ~/semester-project && claude`, then `manual mode on`.

`Show me git status.` must say `nothing to commit, working tree clean` (only `__pycache__/` folders listed is fine). Then:

```text
Switch to main and pull the latest changes from GitHub. Then make a
new branch called review-fixes and switch to it.
```

Plain **Yes**. Check: "What branch am I on?" says `review-fixes`.

<p class="small">Lesson 5's rules carry over: plain Yes for git; No to anything that changes main, reset --hard, --force, git clean, rm -rf.</p>

---

## Copy the deal screener's reviewers

In a **second terminal window**:

```bash
cd ~ && git clone https://github.com/vasuchettyphd/ai-dev-course.git
cd ~/semester-project
mkdir -p .claude/agents
cp ~/ai-dev-course/example-project/.claude/agents/*.md .claude/agents/
ls .claude/agents
```

`does-it-work.md  plain-english.md  safe-and-private.md`

<p class="small">Second window: Mac Cmd + N; Windows, open Ubuntu again (not PowerShell). Already cloned, or ls shows nothing? cd ~/ai-dev-course && git pull, then copy again.</p>

**Restart Claude Code once:** `/exit`, then `claude`. A new `agents` folder is only noticed at start. After that, edits are picked up in seconds.

---

<style scoped>section { font-size: 24px; } pre { font-size: 17px; }</style>

## A reviewer file: `does-it-work.md`

```text
---
name: does-it-work
description: Use after a build to check that the code gives the right
  answers and has good tests. Only reports problems; never changes files.
tools: Read, Grep, Glob
---
You are a careful reviewer. Your one question is: does this code do what
the plan says, and give the right answers?

Report only. Never change any file.

First read PLAN.md, so you know what the project should do. ...

Look for:
- Numbers or results that do not match the formulas or rules in PLAN.md.
- Inputs that would break it or give a silly answer: zero, negative, ...

Write each finding like this:
- Label: Must fix, Should fix or Nice to have.
- Where: the file and line. ...
```

<p class="small">example-project/.claude/agents/ (description wrapped to fit the slide; in the file it's one line)</p>

---

## Make them fit your project

```text
Read PLAN.md and the three reviewer files in .claude/agents/
(does-it-work.md, safe-and-private.md and plain-english.md). They were
written for another project, a rental deal screener. Adapt each one to
my project: keep its one question, the line "Report only. Never change
any file.", the three labels and the way each finding is written, and
change the "Look for" list so it fits what PLAN.md says my project does
and the data it uses. Keep the name and description lines as they are,
and keep the tools line exactly as it is: tools: Read, Grep, Glob. Then
show me what you changed in each file.
```

Edit prompts for the three files: plain **Yes** (not "don't ask again"). A prompt to change a `tools:` line: **No**. Read what changed.

---

## Check: read-only

<style scoped>section { font-size: 26px; }</style>

Every file must say exactly:

```text
tools: Read, Grep, Glob
```

<div class="wide-fig"><svg viewBox="0 0 1110 150" role="img" aria-label="Allowed tools: Read opens a file, Grep searches in files, Glob finds files by name. Left out: Edit changes a file, Write creates a file, Bash runs any command."><text x="10" y="22" font-size="18">On the list: can only look</text><text x="580" y="22" font-size="18">Left out: can change things</text><g class="fade" style="--d:0.3"><rect x="10" y="36" width="160" height="66" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="90" y="78" font-size="24" class="mono" text-anchor="middle">Read</text><text x="90" y="128" font-size="16" class="sub" text-anchor="middle">opens a file</text></g><g class="fade" style="--d:0.6"><rect x="190" y="36" width="160" height="66" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="270" y="78" font-size="24" class="mono" text-anchor="middle">Grep</text><text x="270" y="128" font-size="16" class="sub" text-anchor="middle">searches in files</text></g><g class="fade" style="--d:0.9"><rect x="370" y="36" width="160" height="66" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="450" y="78" font-size="24" class="mono" text-anchor="middle">Glob</text><text x="450" y="128" font-size="16" class="sub" text-anchor="middle">finds files by name</text></g><g class="fade" style="--d:1.5"><rect x="580" y="36" width="160" height="66" fill="#fff" stroke="#111" stroke-width="4" stroke-dasharray="10 7"/><text x="644" y="78" font-size="24" class="mono" text-anchor="middle">Edit</text><circle cx="710" cy="69" r="14" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M704 63l12 12M716 63l-12 12" stroke="#111" stroke-width="4"/><text x="660" y="128" font-size="16" class="sub" text-anchor="middle">changes a file</text></g><g class="fade" style="--d:1.8"><rect x="760" y="36" width="160" height="66" fill="#fff" stroke="#111" stroke-width="4" stroke-dasharray="10 7"/><text x="824" y="78" font-size="24" class="mono" text-anchor="middle">Write</text><circle cx="890" cy="69" r="14" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M884 63l12 12M896 63l-12 12" stroke="#111" stroke-width="4"/><text x="840" y="128" font-size="16" class="sub" text-anchor="middle">creates a file</text></g><g class="fade" style="--d:2.1"><rect x="940" y="36" width="160" height="66" fill="#fff" stroke="#111" stroke-width="4" stroke-dasharray="10 7"/><text x="1004" y="78" font-size="24" class="mono" text-anchor="middle">Bash</text><circle cx="1070" cy="69" r="14" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M1064 63l12 12M1076 63l-12 12" stroke="#111" stroke-width="4"/><text x="1020" y="128" font-size="16" class="sub" text-anchor="middle">runs any command</text></g></svg></div>

- `tools` is an **allowlist**: the reviewer can use only what's listed
- **No `tools` line** = every tool, including editing

Wrong or missing? "Make sure every file in .claude/agents/ has a tools line, right after the description line, that says exactly: tools: Read, Grep, Glob. Add it where it is missing. Change nothing else."

<p class="small">code.claude.com/docs/en/sub-agents</p>

---

## Check Claude can use them

<style scoped>section { font-size: 24px; } pre { font-size: 18px; }</style>

```text
Which subagents can you use in this project?
```

Should name `does-it-work`, `safe-and-private`, `plain-english` (it may list built-in ones too).

Then check one can't edit:

```text
Ask the does-it-work subagent to add the word "test" to the end of
README.md. Don't edit anything yourself and don't try another way.
Just tell me what the subagent said.
```

It should say it can't. But its instructions say never to edit, and the `tools:` line is what really stops it: a refusal alone proves nothing. An edit prompt? **No**, then check `tools:` again.

Optional: "Ask the does-it-work subagent which tools it has. Just tell me what it said." (Read, Grep, Glob)

Then: "Commit the three files in .claude/agents/ on this branch ..."

---

<style scoped>section { font-size: 24px; } pre { font-size: 18px; }</style>

## Run all three

`/usage` first: write it down and keep it. Then one prompt:

```text
Run the does-it-work, safe-and-private and plain-english reviewers in
parallel, as separate subagents, on this project. Then combine their
reports into REVIEW.md: one table with the columns #, Label, Finding
(file:line), Found by, Decision, Reason. If two or more reviewers found
the same problem, list it once and put every reviewer who found it in
"Found by". If they gave it different labels, keep the more serious
label and say so in the Finding. Sort the rows: Must fix first, then
Should fix, then Nice to have, and number them. Keep each finding's
wording close to what the reviewer wrote, and keep their file and line
numbers. Leave Decision and Reason empty. Do not add any finding the
reviewers did not report, and do not change any file except REVIEW.md.
After the table, list in a few words the areas where a reviewer said
"Nothing found".
```

---

<style scoped>table { font-size: 21px; }</style>

## While it runs

Three subagents read your files at once, in the background. **Wait for all three** `Agent "..." finished` lines.

<div class="wide-fig"><svg viewBox="0 0 1110 150" role="img" aria-label="Three reviewers run at the same time and finish at different moments. When all three are done, Claude writes REVIEW.md."><g class="fade" style="--d:0.3"><text x="10" y="36" font-size="17" class="mono">does-it-work</text><rect x="220" y="14" width="330" height="32" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="564" y="36" font-size="15" class="sub">finished</text></g><g class="fade" style="--d:0.6"><text x="10" y="82" font-size="17" class="mono">safe-and-private</text><rect x="220" y="60" width="220" height="32" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="454" y="82" font-size="15" class="sub">finished</text></g><g class="fade" style="--d:0.9"><text x="10" y="128" font-size="17" class="mono">plain-english</text><rect x="220" y="106" width="410" height="32" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="644" y="128" font-size="15" class="sub">finished</text></g><g class="fade" style="--d:1.6"><path d="M724 76H834" stroke="#111" stroke-width="4" fill="none"/><path d="M848 76l-14 -9v18z" fill="#111"/><text x="779" y="58" font-size="15" text-anchor="middle">all three done</text></g><g class="fade" style="--d:2.0"><rect x="848" y="36" width="252" height="80" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="974" y="70" font-size="19" text-anchor="middle">Claude writes</text><text x="974" y="98" font-size="20" class="mono" text-anchor="middle">REVIEW.md</text></g></svg></div>

| Claude asks to | Choose |
|---|---|
| Create or edit `REVIEW.md` | **Yes** |
| Edit, create or delete **any other** file | **No** |
| `git status`, `git log`, `git diff`, `ls` | **Yes** |
| Change `main`, `--force`, `reset --hard`, `git clean`, `rm -rf` | **No** |

Then read `REVIEW.md`, and commit it: "Review of the lesson 5 build".

---

<!-- _class: viz -->

## Usage

<style scoped>section { font-size: 25px; }</style>

<div class="fig" style="top:150px"><svg viewBox="0 0 400 290" role="img" aria-label="One conversation is one block of usage. A review is the main conversation plus three reviewers, four blocks."><g class="fade" style="--d:0.3"><rect x="20" y="194" width="150" height="52" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="95" y="227" font-size="18" text-anchor="middle">main</text><text x="95" y="278" font-size="17" text-anchor="middle">One conversation</text></g><g class="fade" style="--d:0.9"><rect x="230" y="194" width="150" height="52" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="305" y="227" font-size="18" text-anchor="middle">main</text><text x="305" y="278" font-size="17" text-anchor="middle">A review</text></g><g class="fade" style="--d:1.3"><rect x="230" y="134" width="150" height="52" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="305" y="167" font-size="18" text-anchor="middle">reviewer 1</text></g><g class="fade" style="--d:1.6"><rect x="230" y="74" width="150" height="52" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="305" y="107" font-size="18" text-anchor="middle">reviewer 2</text></g><g class="fade" style="--d:1.9"><rect x="230" y="14" width="150" height="52" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="305" y="47" font-size="18" text-anchor="middle">reviewer 3</text></g></svg><div class="cap">Each reviewer sends its own requests. A picture of the idea, not of real amounts.</div></div>

- Every subagent sends its own requests, which "count toward the same usage limits as your main conversation"
- So three reviewers use **more** than one conversation. We have no published number for how much more
- `/usage` again: compare with before. It shows the **subagents' share** (`d` / `w`)
- Its `Prompt cache (main)` line counts the main conversation only, not subagents
- At a limit: wait for the reset, as in lesson 5

<p class="small">code.claude.com/docs/en/sub-agents and code.claude.com/docs/en/costs</p>

---

## Triage: you decide

<style scoped>section { font-size: 25px; } pre { font-size: 18px; } .wide-fig { margin: 8px 0 12px; }</style>

Every finding gets a **Decision** (`Fix` or `Won't fix`) and a **Reason**.

**Check each finding first. Reviewers can be wrong.** The deal screener had three wrong line numbers (#5, #11, #13) and one partly wrong finding (#10).

```text
Check finding #1 in REVIEW.md against the code. Is it right, and are
the file and line numbers right? Explain in plain English. Don't
change any file.
```

<div class="wide-fig"><svg viewBox="0 0 1110 230" role="img" aria-label="Check each finding against the code. If it is right, Fix. If it is right but not for now, Won't fix with a reason. If it is wrong, Won't fix with the evidence."><g class="fade" style="--d:0.2"><rect x="10" y="75" width="200" height="80" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="110" y="111" font-size="21" text-anchor="middle">A finding</text><text x="110" y="136" font-size="15" class="sub" text-anchor="middle">in REVIEW.md</text></g><g class="fade" style="--d:0.6"><path d="M214 115H258" stroke="#111" stroke-width="4" fill="none"/><path d="M270 115l-14 -9v18z" fill="#111"/></g><g class="fade" style="--d:0.9"><rect x="270" y="75" width="230" height="80" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="385" y="111" font-size="21" text-anchor="middle">Check it</text><text x="385" y="136" font-size="15" class="sub" text-anchor="middle">against the code</text></g><g class="fade" style="--d:1.4"><path d="M504 115H545V37H578M504 115H578M545 115V193H578" stroke="#111" stroke-width="4" fill="none"/><path d="M590 37l-14 -9v18zM590 115l-14 -9v18zM590 193l-14 -9v18z" fill="#111"/></g><g class="fade" style="--d:1.8"><rect x="590" y="6" width="510" height="62" fill="#fff" stroke="#111" stroke-width="4"/><text x="606" y="44" font-size="19">It's right</text><rect x="1000" y="18" width="88" height="38" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="1044" y="43" font-size="17" class="mono" text-anchor="middle">Fix</text></g><g class="fade" style="--d:2.2"><rect x="590" y="84" width="510" height="62" fill="#fff" stroke="#111" stroke-width="4"/><text x="606" y="122" font-size="19">Right, but not for now</text><rect x="858" y="96" width="230" height="38" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="973" y="121" font-size="17" class="mono" text-anchor="middle">Won't fix + why</text></g><g class="fade" style="--d:2.6"><rect x="590" y="162" width="510" height="62" fill="#fff" stroke="#111" stroke-width="4"/><text x="606" y="200" font-size="19">It's wrong</text><rect x="808" y="174" width="280" height="38" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="948" y="199" font-size="17" class="mono" text-anchor="middle">Won't fix + evidence</text></g></svg></div>

<p style="max-width:88%">Every Must fix is <code>Fix</code>, unless it's wrong. Don't fix everything blindly; don't wave everything away.</p>

---

<style scoped>section { font-size: 24px; } table { font-size: 19px; }</style>

## The deal screener's `REVIEW.md`: three rows

<div class="wide-fig"><svg viewBox="0 0 1110 128" role="img" aria-label="13 findings: 1 Must fix, 5 Should fix, 7 Nice to have. Decisions: 10 Fix, 3 Won't fix."><text x="10" y="52" font-size="19">13 findings</text><text x="10" y="106" font-size="19">Decisions</text><g class="fade" style="--d:0.3"><rect x="170" y="26" width="71" height="40" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="205" y="53" font-size="19" text-anchor="middle">1</text><text x="170" y="17" font-size="16">Must fix</text></g><g class="fade" style="--d:0.7"><rect x="241" y="26" width="357" height="40" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="419" y="53" font-size="19" text-anchor="middle">5 Should fix</text></g><g class="fade" style="--d:1.1"><rect x="598" y="26" width="500" height="40" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="848" y="53" font-size="19" text-anchor="middle">7 Nice to have</text></g><g class="fade" style="--d:1.7"><rect x="170" y="80" width="714" height="40" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="527" y="107" font-size="19" text-anchor="middle">10 Fix</text></g><g class="fade" style="--d:2.1"><rect x="884" y="80" width="214" height="40" fill="#fff" stroke="#111" stroke-width="4"/><text x="991" y="107" font-size="19" text-anchor="middle">3 Won't fix</text></g></svg></div>

| # | Label | Finding | Decision | Reason |
|---|---|---|---|---|
| 1 | Must fix | README and a test say "listing B from the plan", but PLAN.md has no listings A or B | Fix | Really a wording fix: they now point at the task plan, which has the listings |
| 8 | Nice to have | A tiny negative number prints "-$0.00" | Fix | Real bug: numbers are now rounded before formatting, with tests written first |
| 10 | Nice to have | No .gitignore in the project | Won't fix | Partly wrong: the course repo's own .gitignore already covers it |

<p class="small">Shortened. Full file: example-project/REVIEW.md. Commit your triage: "Triage the review".</p>

---

<style scoped>section { font-size: 25px; } pre { font-size: 18px; }</style>

## Fix: one at a time, test first

<div class="wide-fig"><svg viewBox="0 0 1120 100" role="img" aria-label="Test first: write a test, run it and see it fail, change the code, run all the tests and see them pass, then commit."><g class="fade" style="--d:0.2"><rect x="10" y="10" width="180" height="80" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="100" y="45" font-size="19" text-anchor="middle">Write a test</text><text x="100" y="70" font-size="15" class="sub" text-anchor="middle">for the problem</text></g><g class="fade" style="--d:0.6"><path d="M194 50H228M424 50H458M654 50H688M884 50H918" stroke="#111" stroke-width="4" fill="none"/><path d="M240 50l-14 -9v18zM470 50l-14 -9v18zM700 50l-14 -9v18zM930 50l-14 -9v18z" fill="#111"/></g><g class="fade" style="--d:0.9"><rect x="240" y="10" width="180" height="80" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="330" y="45" font-size="19" text-anchor="middle">Run it</text><text x="330" y="70" font-size="15" class="sub" text-anchor="middle">it must FAIL</text></g><g class="fade" style="--d:1.4"><rect x="470" y="10" width="180" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="560" y="45" font-size="19" text-anchor="middle">Change the code</text><text x="560" y="70" font-size="15" class="sub" text-anchor="middle">nothing else</text></g><g class="fade" style="--d:1.9"><rect x="700" y="10" width="180" height="80" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="790" y="45" font-size="19" text-anchor="middle">Run all tests</text><text x="790" y="70" font-size="15" class="sub" text-anchor="middle">all PASS</text></g><g class="fade" style="--d:2.4"><rect x="930" y="10" width="180" height="80" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="1020" y="45" font-size="19" text-anchor="middle">Commit</text><text x="1020" y="70" font-size="15" class="sub" text-anchor="middle">Fix review #1: ...</text></g></svg></div>

Must fix first. A finding that changes what the program **does**:

```text
Fix finding #1 in REVIEW.md, test first: write a test that fails
because of this problem, run the tests and show me it fails, then
change the code until all the tests pass. Change nothing else. Then
commit on this branch with the message "Fix review #1: <a few words>".
```

A **wording** finding: "Fix finding #5 in REVIEW.md. It is a wording change, so no new test: make the change, run all the tests, and commit ..."

Deal screener #8: new tests failed first (`ImportError: cannot import name 'percent'`), then 37 tests passed.

---

## Check, push, read, merge

1. Second terminal window: run your tests. **Screenshot.** Run your program on your lesson 5 hand-worked example: same answer?
2. In Claude Code:
   ```text
   Push the review-fixes branch to GitHub and open a pull request into
   main titled "Review fixes".
   ```
3. **Files changed:** `REVIEW.md`, the three agent files, and the files your fixes changed (code, tests, and any README or PLAN.md you reworded): nothing else. Read each fix's green and red lines **yourself**
4. **Merge pull request**, **Confirm merge** (or **Squash and merge**), then "Switch back to main and pull the latest changes from GitHub."

<p class="small">Deal screener after its fixes: Ran 39 tests, OK. Committed to main? Lesson 5's rescue steps.</p>

---

<!-- _class: sky -->

## Assignment

- The **merged fix PR** address: three reviewer files, `REVIEW.md`, the fixes
- Screenshot: **tests passing** after the fixes
- Reflection: the **most useful reviewer**, what you did about it (quote a green or red line from its fix, say what it does); one finding you **disagreed** with, and why

| Criterion | Points |
|---|---|
| Three reviewer files, read-only, each with a clear focus | 2 |
| `REVIEW.md`: every finding triaged, every `Won't fix` reasoned | 3 |
| Merged fix PR: Must fixes done, tests passing | 3 |
| Reflection | 2 |

---

<!-- _class: sky bigger -->

## Next lesson: Running what you build

Bring:

- your merged review fixes
- your `REVIEW.md`, and the finding you disagreed with
- your `/usage` numbers from this lesson
