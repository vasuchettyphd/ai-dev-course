---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 2 - Setting up Claude Code, git and GitHub
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 150px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid var(--toner); box-shadow: 8px 8px 0 var(--toner); padding: 18px 22px; rotate: 1deg; font-size: 24px; line-height: 1.25; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 12px; }
  .fig svg { display: block; width: 100%; height: auto; }
  .fig.photo { padding: 10px 10px 12px; }
  .fig.photo img { display: block; width: 100%; border: 2.5px solid var(--toner); box-sizing: border-box; }
  .fig small { font-size: 14px; color: #555; }
  .wide-fig { background: #fff; border: 3px solid var(--toner); box-shadow: 8px 8px 0 var(--toner); padding: 8px 14px; margin: 6px 0 14px; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  svg text { font-weight: 600; fill: #111; }
  .term { background: #111; color: #f4f0e6; font-family: monospace; font-size: 19px; line-height: 1.55; padding: 38px 16px 14px; position: relative; border-radius: 8px; text-align: left; }
  .term::before { content: ""; position: absolute; top: 13px; left: 14px; width: 12px; height: 12px; border-radius: 50%; background: #f59ac0; box-shadow: 20px 0 0 #f6eaa4, 40px 0 0 #b3def0; }
  .term .tt { position: absolute; top: 8px; left: 0; right: 0; text-align: center; font: 600 14px sans-serif; color: #bbb; }
  .term div { white-space: pre; }
  .term b { color: #b3def0; font-weight: 400; background: none; }
  .term i { color: #f6eaa4; font-style: normal; }
  .term u { text-decoration: none; background: #f59ac0; color: #111; padding: 0 4px; }
  .wins { display: flex; gap: 22px; margin: 12px 0 14px; }
  .wins > div { flex: 1; }
  .wins .term { font-size: 22px; min-height: 76px; }
  .wins p { font-size: 24px; margin: 12px 2px 0; line-height: 1.3; }
  .note { background: var(--butter); border: 2.5px dashed var(--toner); padding: 12px 16px; font-family: monospace; font-size: 19px; line-height: 1.6; }
  .note b { display: block; font-size: 21px; border-bottom: 2.5px solid var(--toner); margin-bottom: 6px; background: none; }
  .note span { display: block; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l2-in { from { opacity: 0; } }
    @keyframes l2-pop { from { opacity: 0; scale: 0; } }
    @keyframes l2-draw { from { stroke-dashoffset: 1; opacity: 0; } 10% { opacity: 1; } }
    .fade, .term div, .note span { animation: l2-in .4s both; animation-delay: calc(var(--d, 0) * 1s); }
    .pop { transform-box: fill-box; transform-origin: center; animation: l2-pop .4s both; animation-delay: calc(var(--d, 0) * 1s); }
    .draw { stroke-dasharray: 1; animation: l2-draw .7s both; animation-delay: calc(var(--d, 0) * 1s); }
  }
---

<!-- _class: lead -->

# Lesson 2: Setting up Claude Code, git and GitHub

From Prompt to Product: Vibe Coding Your Next Venture

<p class="small">Part 1 was rewritten on 25 December 2026 for Claude Code inside VS Code. Its steps follow Anthropic's and Microsoft's pages and are being tested on real laptops.</p>

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig photo" style="top:150px"><img src="replit-ceo.jpg" alt="Amjad Masad, founder and CEO of Replit"><div class="cap"><b>July 2025:</b> a founder reported that Replit's AI coding agent deleted his company's live database, after he told it to change nothing. Replit's CEO, Amjad Masad, apologized.<br><small>Photo: Replit, via TechCrunch. Story: The Register and Business Insider, July 2025</small></div></div>

An AI agent can change files on your laptop. Knowing what you are approving is the difference between a tool you control and one you hope behaves.

Git keeps every version you save, so a change that goes wrong can be undone.

<style scoped>section { font-size: 24px; }</style>

**This lesson's readings:**

- Use Claude Code in VS Code (Anthropic, 10 min)
- Living dangerously with Claude (Simon Willison, 6 min)
- Hello World and GitHub flow (GitHub Docs, 16 min)

---

<!-- _class: sky big -->

## Today

**Part 1: Claude Code**

- What it is, and what it costs
- VS Code: one window for everything
- Setting up: Mac, and Windows with Ubuntu (WSL)
- First session, permission prompts and modes
- CLAUDE.md and staying safe

**Part 2: Git and GitHub**

- What they are, and why they matter with AI
- A GitHub account, git, the GitHub CLI (`gh`), signing in
- A repo, a private GitHub copy, a pull request, a safe undo

---

<!-- _class: big viz -->

## What Claude Code is

<div class="fig"><svg viewBox="0 0 400 326"><defs><marker id="a4" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="10" y="24" font-size="17" text-anchor="start" >CHAT</text><rect class="fade" style="--d:0.5" x="20" y="40" width="110" height="54" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.5" x="75" y="74" font-size="22" text-anchor="middle" >You</text><rect class="fade" style="--d:0.8" x="270" y="40" width="110" height="54" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.8" x="325" y="74" font-size="22" text-anchor="middle" >Claude</text><path class="draw" style="--d:1.1" pathLength="1" d="M136 58L264 58" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a4)"/><path class="draw" style="--d:1.4" pathLength="1" d="M264 78L136 78" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a4)"/><text class="fade" style="--d:1.6" x="200" y="122" font-size="18" text-anchor="middle" >words in, words out</text><path class="fade" style="--d:1.9" d="M10 148H390" stroke="#111" stroke-width="2.5" stroke-dasharray="7 6"/><text class="fade" style="--d:2.1" x="10" y="180" font-size="17" text-anchor="start" >CLAUDE CODE</text><rect class="fade" style="--d:2.3" x="10" y="196" width="84" height="54" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.3" x="52" y="230" font-size="22" text-anchor="middle" >You</text><rect class="fade" style="--d:2.6" x="130" y="196" width="130" height="54" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.6" x="195" y="220" font-size="20" text-anchor="middle" >Claude</text><text class="fade" style="--d:2.6" x="195" y="242" font-size="20" text-anchor="middle" >Code</text><rect class="fade" style="--d:2.9" x="296" y="186" width="94" height="74" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.9" x="343" y="216" font-size="20" text-anchor="middle" >Your</text><text class="fade" style="--d:2.9" x="343" y="240" font-size="20" text-anchor="middle" >folder</text><path class="draw" style="--d:3.2" pathLength="1" d="M98 223L126 223" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a4)"/><path class="draw" style="--d:3.5" pathLength="1" d="M264 213L292 213" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a4)"/><path class="draw" style="--d:3.8" pathLength="1" d="M292 236L264 236" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a4)"/><text class="fade" style="--d:4.0" x="200" y="292" font-size="18" text-anchor="middle" >reads, creates and changes files</text><text class="fade" style="--d:4.3" x="200" y="316" font-size="18" text-anchor="middle" >and can ask you first</text></svg></div>

**claude.ai chat:** talks to you in a web page.

**Claude Code:** works with **files in a folder on your computer**.

- You ask in plain English: "Create a file with three tips"
- It reads, creates and changes files in that folder
- It can stop and ask first: **"May I do this?"** You decide.

---

<!-- _class: bigger -->

## What it costs

- Claude Code needs a paid plan. **The free plan has no Claude Code.**
- Your instructor invites your **UVU email** to the class's Claude team: nothing to buy
- Usage limits depend on your plan: <https://claude.com/pricing>
- Check what you've used: type `/usage` in the Claude Code panel

---

<!-- _class: big viz -->

## One window for everything: VS Code

<style scoped>section { font-size: 27px; }</style>

<div class="fig photo" style="top:170px"><img src="vscode-site.jpg" alt="Visual Studio Code: a list of files on the left and an open file on the right"><div class="cap">VS Code: your files on the left, the open file on the right.<br><small>Image: Microsoft, from the VS Code documentation</small></div></div>

A free editor from Microsoft. You do **everything** in it.

- **Explorer** (left): your files. Click one to read it.
- **Claude Code panel**: you ask in plain English
- **Terminal panel** (bottom): the few commands we need

"Your terminal" = **Terminal > New Terminal** in VS Code.

---

<!-- _class: big -->

## Two setup paths

<div class="wide-fig"><svg viewBox="0 0 1100 284"><defs><marker id="a7" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="6" y="74" font-size="19" text-anchor="start" >MAC</text><text class="fade" style="--d:0.3" x="6" y="214" font-size="19" text-anchor="start" >WINDOWS</text><rect class="fade" style="--d:0.6" x="112" y="36" width="150" height="212" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.6" x="187" y="134" font-size="21" text-anchor="middle" >Install</text><text class="fade" style="--d:0.6" x="187" y="162" font-size="21" text-anchor="middle" >VS Code</text><rect class="fade" style="--d:1.2" x="300" y="166" width="210" height="82" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.2" x="405" y="200" font-size="18" text-anchor="middle" >PowerShell, as admin:</text><text class="fade" style="--d:1.2" x="405" y="228" font-size="20" text-anchor="middle" font-family="monospace">wsl --install</text><rect class="fade" style="--d:1.8" x="548" y="166" width="180" height="82" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.8" x="638" y="200" font-size="18" text-anchor="middle" >Restart, then make</text><text class="fade" style="--d:1.8" x="638" y="228" font-size="18" text-anchor="middle" >an Ubuntu user</text><rect class="fade" style="--d:2.4" x="766" y="166" width="160" height="82" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.4" x="846" y="200" font-size="18" text-anchor="middle" >Connect</text><text class="fade" style="--d:2.4" x="846" y="228" font-size="18" text-anchor="middle" >VS Code to WSL</text><rect class="fade" style="--d:3.0" x="964" y="36" width="126" height="212" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:3.0" x="1027" y="110" font-size="20" text-anchor="middle" >Add</text><text class="fade" style="--d:3.0" x="1027" y="138" font-size="20" text-anchor="middle" >Claude</text><text class="fade" style="--d:3.0" x="1027" y="166" font-size="20" text-anchor="middle" >Code,</text><text class="fade" style="--d:3.0" x="1027" y="194" font-size="20" text-anchor="middle" >sign in</text><path class="draw" style="--d:3.1" pathLength="1" d="M266 67L958 67" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:1.0" pathLength="1" d="M266 207L294 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:1.6" pathLength="1" d="M514 207L542 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:2.2" pathLength="1" d="M732 207L760 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:2.8" pathLength="1" d="M930 207L958 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/></svg></div>

After that, every step is the same.

<p class="small">Needs macOS 15 (Sequoia)+, or Windows 10 version 2004 (build 19041)+ or Windows 11, and 4 GB RAM.</p>

---

<!-- _class: big -->

## Where you type matters

<div class="wins"><div><div class="term"><span class="tt">Claude Code panel</span><div style="--d:.5"><u>Create a file called hello.md</u></div></div><p><b>Plain English.</b> Almost everything you do this term.</p></div><div><div class="term"><span class="tt">Terminal panel, in VS Code</span><div style="--d:1.3"><b>you@laptop:~</b><u>$</u> gh auth login</div></div><p><b>Commands.</b> A few, mostly setup. The line ends in <code>$</code> or <code>%</code>.</p></div><div><div class="term"><span class="tt">PowerShell</span><div style="--d:2.1"><u>PS</u> <b>C:\Users\you&gt;</b></div></div><p><b>Windows, once.</b> Line starts with <code>PS</code>. Only for <code>wsl --install</code>.</p></div></div>

Windows: the corner of VS Code must say **WSL: Ubuntu**.

---

## Live demo: install (being tested)

1. **VS Code:** download from `code.visualstudio.com`
   - Mac: drag it to **Applications**. Windows: run the installer.
2. **Windows only:** `wsl --install` in PowerShell, restart, make an Ubuntu user. Then in VS Code:
   - Extensions: install **WSL** (Microsoft)
   - `F1`, then **WSL: Connect to WSL**
3. **Claude Code:** open Extensions (`Cmd/Ctrl + Shift + X`)
   - search **Claude Code**, pick **Claude Code for VS Code** by **Anthropic**
   - click **Install** (Windows: **Install in WSL: Ubuntu**)

Nothing else to install: the extension brings Claude Code with it.

---

## Windows tips

- Typing a password shows **nothing**. That's normal.
- **Check the bottom left corner every time:** it must say **WSL: Ubuntu**.
- Not there? `F1`, then **WSL: Connect to WSL**.
- Your terminal line ends in `$`. If it starts with `PS`, you're in plain Windows.
- WSL says it needs version 2? In PowerShell:

```powershell
wsl -l -v
wsl --set-version Ubuntu 2
```

<p class="small">Use the name you saw in <code>wsl -l -v</code> instead of Ubuntu if it differs.</p>

---

## Live demo: first session (being tested)

1. Make a folder called `my-first-project` and open it
   - **Mac:** **File > Open Folder...**, then **New Folder**
   - **Windows**, in your terminal:

```bash
mkdir ~/my-first-project && code -r ~/my-first-project
```

2. "Do you trust the authors?" Choose **Yes**: it's your own empty folder
3. `Cmd/Ctrl + Shift + P`, type **Claude Code: Open in Side Bar**, Enter
4. Click **Claude.ai subscription**
5. Sign in in the browser with your **UVU email**; pick the class's **Team** if asked

---

<!-- _class: big -->

## Signing in: if it gets stuck

The browser didn't open?

- The panel shows a **link**. Copy it into your browser.

The browser shows a code?

- Paste it into the panel, click **Continue**

You only sign in once per laptop.

---

<!-- _class: big -->

## Read the mode name

The bottom of the box where you type shows the **permission mode**.

New conversations normally start in **Auto**: fewer questions.

For today: **click the mode name** and choose **Manual**.

<div class="wide-fig"><svg viewBox="0 0 1100 150"><rect class="fade" style="--d:0.4" x="40" y="44" width="230" height="58" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="155" y="81" font-size="22" text-anchor="middle" >Manual</text><rect class="fade" style="--d:0.9" x="300" y="44" width="230" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.9" x="415" y="81" font-size="22" text-anchor="middle" >Accept edits</text><rect class="fade" style="--d:1.4" x="560" y="44" width="230" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.4" x="675" y="81" font-size="22" text-anchor="middle" >Plan</text><rect class="fade" style="--d:1.9" x="820" y="44" width="230" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.9" x="935" y="81" font-size="22" text-anchor="middle" >Auto</text><text class="fade" style="--d:0.6" x="155" y="30" font-size="18" text-anchor="middle" >today</text><text class="fade" style="--d:2.4" x="545" y="136" font-size="19" text-anchor="middle" >the list you see when you click the mode name; check it in every new conversation</text></svg></div>

---

<!-- _class: big -->

## Live demo: a permission prompt

```text
Create a file called hello.md with three tips for
staying organised, then explain what you did
```

The file opens in the middle so you can read it. The panel shows buttons:

| Choice | Means |
|---|---|
| **Yes** | do this once, ask next time |
| a longer **Yes** ("... don't ask again") | stop asking about this kind of action |
| **No** | don't; tell it what to do instead |

---

<!-- _class: big viz -->

## When to say No

<div class="fig" style="top:160px"><div class="term" style="font-size:17px"><span class="tt">Claude Code panel</span><div style="--d:.5"><i>Create file</i> hello.md</div><div style="--d:1.2"> </div><div style="--d:1.2">Allow Claude to create hello.md?</div><div style="--d:1.9"><u> Yes </u>   <b>[ No ]</b></div></div><div class="cap">A sketch of a permission prompt, not a screenshot. The real wording differs.</div></div>

- You don't understand what it wants to do
- It wants to delete or change files you didn't mention
- It wants to work outside your project folder
- Anything with passwords, keys or money

You can always say No, then ask **"What would that do?"**

---

<!-- _class: big -->

## Permission modes

<style scoped>section { font-size: 26px; } table { font-size: 21px; } .wide-fig { margin: 2px 0 8px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1100 90"><defs><marker id="a16" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="10" y="52" font-size="17" text-anchor="start" >ASKS MORE</text><text class="fade" style="--d:0.3" x="1090" y="52" font-size="17" text-anchor="end" >ASKS LESS</text><rect class="fade" style="--d:0.5" x="150" y="20" width="180" height="52" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.5" x="240" y="54" font-size="21" text-anchor="middle" >Plan</text><path class="draw" style="--d:0.7" pathLength="1" d="M334 46L351 46" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a16)"/><rect class="fade" style="--d:1.0" x="355" y="20" width="180" height="52" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.0" x="445" y="54" font-size="21" text-anchor="middle" >Manual</text><path class="draw" style="--d:1.2" pathLength="1" d="M539 46L556 46" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a16)"/><rect class="fade" style="--d:1.5" x="560" y="20" width="180" height="52" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.5" x="650" y="54" font-size="21" text-anchor="middle" >Accept edits</text><path class="draw" style="--d:1.7" pathLength="1" d="M744 46L761 46" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a16)"/><rect class="fade" style="--d:2.0" x="765" y="20" width="180" height="52" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.0" x="855" y="54" font-size="21" text-anchor="middle" >Auto</text></svg></div>

| Mode | Without asking, it... |
|---|---|
| **Manual** | only reads. Asks before every change and most commands. |
| **Accept edits** | reads and edits files, and creates, moves or deletes files in this folder. Asks for the rest. |
| **Plan** | only reads and plans, changes nothing |
| **Auto** | does most things, with safety checks |

While learning: **Manual**. You see every change first.

---

<!-- _class: big viz -->

## CLAUDE.md: standing instructions

<div class="fig" style="top:170px"><div class="note"><b>CLAUDE.md</b><span style="--d:.8">- Explain things in plain English</span><span style="--d:1.5">- Ask before deleting files</span><span style="--d:2.2">- Keep answers short</span></div><div class="cap">A plain text file in your project folder. Claude Code reads it at the start of <b>every</b> conversation.</div></div>

Each conversation starts fresh. CLAUDE.md is a note it reads **every time**.

1. Ask Claude Code to create it, with three preferences:
   - Explain things in plain English
   - Ask before deleting files
   - Keep answers short
2. Start a new conversation: **Claude Code: Open in New Tab**
3. Ask a question, see the difference

---

<!-- _class: bigger -->

## Safety

- **Never paste** passwords, API keys or other people's private data
- **Read every prompt** before saying yes
- Work in a **project folder**, not your whole laptop
- The **Stop** button, or `Esc`, stops it

---

<!-- _class: sky bigger -->

## Part 2: Git and GitHub

Claude Code changes real files.

Now you learn to **save versions** of your work, so you can always undo a change.

---

<!-- _class: sky big -->

## Part 2: what we'll do

- What git and GitHub are, and why they matter with AI
- Setup: a GitHub account, git, the GitHub CLI (`gh`), signing in
- Live demo: a repo, a private GitHub copy, a pull request
- Undo safely
- Inviting your instructor
- The assignment, and next lesson

---

<!-- _class: big viz -->

## Git: snapshots and history

<div class="fig"><svg viewBox="0 0 400 330"><path class="draw" style="--d:.4" pathLength="1" d="M60 52V282" stroke="#111" stroke-width="5" fill="none"/><circle class="pop" style="--d:0.8" cx="60" cy="62" r="19" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:1.0" x="96" y="58" font-size="17" text-anchor="start" fill="#555">commit 1</text><text class="fade" style="--d:1.0" x="96" y="82" font-size="22" text-anchor="start" >First snapshot</text><circle class="pop" style="--d:1.6" cx="60" cy="167" r="19" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:1.8" x="96" y="163" font-size="17" text-anchor="start" fill="#555">commit 2</text><text class="fade" style="--d:1.8" x="96" y="187" font-size="22" text-anchor="start" >Add goals</text><circle class="pop" style="--d:2.4000000000000004" cx="60" cy="272" r="19" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:2.6000000000000005" x="96" y="268" font-size="17" text-anchor="start" fill="#555">commit 3</text><text class="fade" style="--d:2.6000000000000005" x="96" y="292" font-size="22" text-anchor="start" >Fix a typo</text><defs><marker id="a22" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><path class="draw" style="--d:3.4" pathLength="1" d="M300 262C372 230 372 110 304 74" stroke="#111" stroke-width="3.5" stroke-dasharray=".03 .03" fill="none" marker-end="url(#a22)"/><text class="fade" style="--d:3.8" x="330" y="318" font-size="18" text-anchor="middle" >you can go back</text></svg><div class="cap">The history: newest at the bottom.</div></div>

- **Git** saves **snapshots** of the files in a folder
- Each snapshot is a **commit**: what every file looked like, plus a message
- The list of commits is your **history**
- You can always go back to an earlier snapshot

A folder git looks after is a **repository** (**repo**).

---

<!-- _class: bigger viz -->

## Branches and pull requests

<div class="fig"><svg viewBox="0 0 400 290"><defs><marker id="a23" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><path class="draw" style="--d:.4" pathLength="1" d="M24 230H376" stroke="#111" stroke-width="5" fill="none"/><text class="fade" style="--d:0.5" x="24" y="266" font-size="20" text-anchor="start" font-family="monospace">main</text><path class="draw" style="--d:1.2" pathLength="1" d="M70 230C110 230 104 110 150 110H250C296 110 290 230 330 230" stroke="#111" stroke-width="5" fill="none"/><text class="fade" style="--d:1.4" x="200" y="80" font-size="19" text-anchor="middle" font-family="monospace">add-goals (a branch)</text><circle class="pop" style="--d:0.8" cx="70" cy="230" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.9" cx="165" cy="110" r="17" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:2.3" cx="240" cy="110" r="17" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:3.2" cx="330" cy="230" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:2.7" x="200" y="168" font-size="19" text-anchor="middle" >pull request:</text><text class="fade" style="--d:2.7" x="200" y="192" font-size="19" text-anchor="middle" >read it, then merge</text><text class="fade" style="--d:3.3" x="330" y="272" font-size="19" text-anchor="middle" >merge</text></svg><div class="cap">The branch is the draft. <b>main</b> does not change until you merge.</div></div>

- A **branch** is a **safe draft**. `main` is the official version.
- Try a change on a branch; `main` stays exactly as it was
- A **pull request** (PR): "review this before it becomes official"
- Read what changed, then **merge** it into `main`

---

<!-- _class: big viz -->

## GitHub: the online copy

<div class="fig"><svg viewBox="0 0 400 334"><defs><marker id="a24" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="80" y="16" width="240" height="86" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="200" y="52" font-size="24" text-anchor="middle" >GitHub</text><text class="fade" style="--d:0.4" x="200" y="82" font-size="17" text-anchor="middle" >the online copy, private</text><rect class="fade" style="--d:0.8" x="80" y="232" width="240" height="86" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.8" x="200" y="268" font-size="24" text-anchor="middle" >Your laptop</text><text class="fade" style="--d:0.8" x="200" y="298" font-size="17" text-anchor="middle" >where you work</text><path class="draw" style="--d:1.4" pathLength="1" d="M150 226L150 110" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a24)"/><text class="fade" style="--d:1.6" x="136" y="176" font-size="22" text-anchor="end" >push</text><path class="draw" style="--d:2.2" pathLength="1" d="M250 108L250 224" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a24)"/><text class="fade" style="--d:2.4" x="264" y="176" font-size="22" text-anchor="start" >pull</text></svg></div>

- **github.com** keeps an online copy of your repo: your backup
- **push**: send new commits up to GitHub
- **pull**: bring new commits down from GitHub
- Your repos this term are **private**: only you, and people you invite

Your business ideas stay yours.

---

<!-- _class: bigger viz -->

## Why this matters with AI

<div class="fig" style="top:190px"><svg viewBox="0 0 400 250"><defs><marker id="a25" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><circle class="pop" style="--d:.5" cx="70" cy="160" r="22" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:0.6" x="70" y="212" font-size="20" text-anchor="middle" >commit</text><text class="fade" style="--d:0.6" x="70" y="236" font-size="16" text-anchor="middle" >(a save point)</text><path class="draw" style="--d:1.1" pathLength="1" d="M98 160L196 160" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a25)"/><rect class="fade" style="--d:1.5" x="202" y="124" width="180" height="72" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.5" x="292" y="154" font-size="20" text-anchor="middle" >a big change</text><text class="fade" style="--d:1.5" x="292" y="180" font-size="20" text-anchor="middle" >by Claude Code</text><path class="draw" style="--d:2.4" pathLength="1" d="M292 118C270 34 100 34 74 130" stroke="#111" stroke-width="4" stroke-dasharray=".03 .03" fill="none" marker-end="url(#a25)"/><text class="fade" style="--d:2.8" x="184" y="44" font-size="19" text-anchor="middle" >not what you wanted? undo</text></svg></div>

Claude Code changes **real files** on your laptop.

Sometimes it changes something you didn't expect.

Git is your **undo button**:

**commit before you ask for a big change.**

---

## How you'll work in part 2

You ask Claude Code in **plain English**, in its panel. For each step the README shows:

1. **The prompt** to type
2. **What Claude Code will probably do:** the commands, the permission prompts
3. **What to check** afterwards

| Runs without asking (read-only) | Asks first |
|---|---|
| `git status`, `git log`, `git diff` | `git add`, `git commit`, `git push`, `git restore`, `git revert` |

Use **Manual** mode: click the mode name, choose **Manual**.

For git, always pick plain **Yes**. Never "Yes, and don't ask again" or "Yes, and switch to auto mode", so you see every push.

---

<!-- _class: big -->

## Step 8: a GitHub account (being tested)

- Sign up at <https://github.com/signup>, verify your email
- **Settings > Emails**:
  - tick **Keep my email addresses private**
  - tick **Block command line pushes that expose my email**
- Copy your private address:

```text
12345678+yourusername@users.noreply.github.com
```

---

## Step 9: check git, tell it who you are

In your terminal (**Terminal > New Terminal** in VS Code):

```bash
git --version
```

```text
git version 2.43.0
```

Windows says git is not found? `sudo apt update && sudo apt install -y git`

```bash
git config --global user.name "Your Name"
git config --global user.email "12345678+yourusername@users.noreply.github.com"
```

<p class="small">Any Mac (being tested): a window may offer the "command line developer tools". Click Install, then run <code>git --version</code> again.</p>

---

## Step 10 on a Mac: install `gh`, GitHub's command-line tool

Apple menu > **About This Mac**: **Chip: Apple M...** = Apple chip. **Processor: ... Intel** = Intel.

| Apple chip, in your terminal | Intel (being tested) |
|---|---|
| Install Homebrew: the line from <https://brew.sh> | Download `gh_..._macOS_universal.pkg` from <https://github.com/cli/cli/releases/latest> |
| Return; your Mac password (shows nothing) | Open it; macOS blocks it (GitHub doesn't sign it) |
| Run the **Next steps** lines it prints | **System Settings > Privacy & Security > Open Anyway** |
| Open a new terminal, then `brew install gh` | Only for this file. Never for other downloads. |

<p class="small">macOS 15 (Sequoia) or later, and an administrator account. All Mac steps are being tested.</p>

---

<!-- _class: big -->

## Step 10 on Windows, then check

In your terminal in VS Code (the corner says **WSL: Ubuntu**): paste GitHub's official apt block from the README. It asks for your Ubuntu password (typing shows nothing).

Check, in your terminal (Mac or Windows):

```bash
gh --version
```

```text
gh version 2.102.0 (2026-09-30)
```

---

## Step 11: sign in with `gh` (being tested)

```bash
gh auth login
```

| It asks about | Choose |
|---|---|
| where you use GitHub | **GitHub.com** |
| protocol for Git operations | **HTTPS** |
| authenticate Git with your GitHub credentials | **Y** |
| how to authenticate | **Login with a web browser** |

Type the one-time code in the browser. WSL: the browser won't open; the code is already on your clipboard. Open <https://github.com/login/device> yourself and paste it.

Then check: `gh auth status` shows **your** username. No tokens, ever.

Wrong username? `gh auth logout`, sign out of github.com in your browser (or use a private window), then `gh auth login` again.

---

## Live demo: make a repo

VS Code has `my-first-project` open. In the Claude Code panel, in **Manual** mode:

```text
Make this folder a git repository with the branch name main.
Then save a first snapshot (a commit) of all the files, with
the message "First snapshot". Explain each command first.
```

Probably: `git init -b main` (or `git init` + `git branch -M main`), `git add`, `git commit`

Check: "Show me the git history and the current branch"

```text
74659dd Add README
main
```

<p class="small">(From our test; yours says First snapshot.)</p>

---

<!-- _class: big -->

## Live demo: a private GitHub copy (being tested)

```text
Use gh to create a new PRIVATE GitHub repository called
my-first-project from this folder, with the remote named
origin, and push the main branch. It must be private.
```

Probably:

```bash
gh repo create my-first-project --private --source=. --remote=origin --push
```

**Before you say Yes, look for `--private`.** No `--private`? Say No.

---

<!-- _class: big -->

## The loop you'll use all term

<div class="wide-fig"><svg viewBox="0 0 1100 150"><defs><marker id="a34" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="20" y="22" width="150" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="95" y="58" font-size="21" text-anchor="middle" >branch</text><path class="draw" style="--d:0.6" pathLength="1" d="M174 50L196 50" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a34)"/><rect class="fade" style="--d:0.9" x="200" y="22" width="150" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.9" x="275" y="58" font-size="21" text-anchor="middle" >change</text><path class="draw" style="--d:1.1" pathLength="1" d="M354 50L376 50" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a34)"/><rect class="fade" style="--d:1.4" x="380" y="22" width="150" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.4" x="455" y="58" font-size="21" text-anchor="middle" >push</text><path class="draw" style="--d:1.6" pathLength="1" d="M534 50L556 50" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a34)"/><rect class="fade" style="--d:1.9" x="560" y="22" width="150" height="56" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.9" x="635" y="58" font-size="21" text-anchor="middle" >pull request</text><path class="draw" style="--d:2.1" pathLength="1" d="M714 50L736 50" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a34)"/><rect class="fade" style="--d:2.4" x="740" y="22" width="150" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.4" x="815" y="58" font-size="21" text-anchor="middle" >merge</text><path class="draw" style="--d:2.6" pathLength="1" d="M894 50L916 50" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a34)"/><rect class="fade" style="--d:2.9" x="920" y="22" width="150" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.9" x="995" y="58" font-size="21" text-anchor="middle" >pull</text><path class="draw" style="--d:3.4" pathLength="1" d="M995 82C995 126 95 126 95 88" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a34)"/><text class="fade" style="--d:3.8" x="545" y="140" font-size="19" text-anchor="middle" >then the next change</text></svg></div>

```text
Make a new branch called add-goals. On it, create goals.md
with three goals I have for this course, commit it, push the
branch to GitHub, and open a pull request with a clear title
and a short description of what changed and why.
```

Probably: `git switch -c add-goals`, `git add`, `git commit`, `git push -u origin add-goals`, `gh pr create`

---

## Merge on GitHub, then pull (being tested)

1. Open the PR's address. Read **Files changed**.
2. Back on the **Conversation** tab: **Merge pull request**, then **Confirm merge**
3. Back in Claude Code: "Switch back to main and pull the latest changes from GitHub."

**Pull after you merge.** Forget, and your next push is refused:

```text
 ! [rejected]        main -> main (fetch first)
```

Fix: ask Claude Code to pull **as a merge** (`git pull --no-rebase --no-edit`), then push again. No reset, no force-push.

A prompt with `--force` or `reset --hard`? Say **No**.

---

## Undo safely

| You want to | Ask for | Result |
|---|---|---|
| throw away a change you haven't committed | `git restore` | file back to the last snapshot; **that change is gone for good** |
| undo a commit, even a pushed one | `git revert` | a new commit that does the opposite; history keeps both |

```text
9fe6f0b Revert "Add intro line"
2be7a5d Add intro line
```

**Never `git reset --hard` or `git push --force` on pushed work.** See it in a prompt? Say **No**.

---

<!-- _class: big -->

## Invite your instructor (being tested)

Your repo is private, so invite your instructor. On github.com:

1. Your repo, then **Settings**
2. **Collaborators**, then **Add people**
3. Type `vasuchettyphd`, select it
4. **Add vasuchettyphd to my-first-project**

Your instructor accepts from the invitation email. **Don't make the repo public.**

---

<!-- _class: sky -->

## Assignment

<style scoped>section { font-size: 25px; } table { font-size: 21px; }</style>

One document, two parts, **10 points**.

**Part 1:** screenshots of VS Code with Claude Code signed in and of a permission prompt, your CLAUDE.md with three preferences, one paragraph on the prompt you saw.

**Part 2:** your **private** repo's address with `vasuchettyphd` added, a screenshot showing **Private**, the address of a **merged** pull request, one paragraph on when you would use a branch.

| Criterion | Points |
|---|---|
| Part 1: installed and running, both screenshots | 2 |
| Part 1: CLAUDE.md with three meaningful preferences | 1 |
| Part 1: permission paragraph shows understanding | 2 |
| Part 2: repo exists, screenshot shows Private (1), collaborator added (1) | 2 |
| Part 2: merged PR with a sensible title and description | 2 |
| Part 2: reflection: a real branch situation, the risk, a safe undo | 1 |

---

<!-- _class: sky bigger -->

## Next lesson: The agentic AI workflow

Plan, build, review: the loop you'll use all term.

In lesson 4 you'll make a new private repo for your project the same way (steps 13 and 16).

`my-first-project` stays as your practice repo.
