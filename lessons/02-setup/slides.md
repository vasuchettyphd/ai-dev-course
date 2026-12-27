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
  section :not(pre) > code { white-space: nowrap; }
  section.shot img { display: block; margin: 4px auto 8px; border: 3px solid var(--toner); box-shadow: 8px 8px 0 var(--toner); }
  section.shot p { text-align: center; font-size: 21px; margin: 0; }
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

<p class="small">Tested on a Mac with Claude Code 2.1.358 inside VS Code; the screenshots are from that run. The Windows steps inside VS Code are still being tested.</p>

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig photo" style="top:150px"><img src="replit-ceo.jpg" alt="Amjad Masad, founder and CEO of Replit"><div class="cap"><b>July 2025:</b> a founder reported that Replit's AI coding agent deleted his company's live database, after he told it to change nothing. Replit's CEO, Amjad Masad, apologized.<br><small>Photo: Replit, via TechCrunch. Story: The Register and Business Insider, July 2025</small></div></div>

An AI agent can change files on your laptop. Knowing what you are approving is the difference between a tool you control and one you hope behaves.

Git keeps every version you save, so a change that goes wrong can be undone.

<style scoped>section { font-size: 24px; }</style>

**This lesson's readings:**

- Before part 1: Terminal guide for new users (Anthropic, 10 min)
- Before part 2: GitHub flow (GitHub Docs, 6 min)

---

<!-- _class: sky big -->

## Today

**Part 1: Claude Code**

- What it is, and what it costs
- VS Code: one window for everything
- Setting up: Mac, and Windows with Ubuntu (WSL)
- First session, permission prompts and modes
- CLAUDE.md, staying safe, and the sandbox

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
- Check what you've used: type `/usage` in Claude Code

---

<!-- _class: big viz -->

## One window for everything: VS Code

<style scoped>section { font-size: 27px; }</style>

<div class="fig photo" style="top:170px"><img src="vscode-site.jpg" alt="Visual Studio Code: a list of files on the left and an open file on the right"><div class="cap">VS Code: your files on the left, the open file on the right.<br><small>Image: Microsoft, from the VS Code documentation</small></div></div>

A free editor from Microsoft. You do **everything** in it.

- **Explorer** (left): your files. Click one to read it.
- **Terminal panel** (bottom): where you type
- **Claude Code** runs in that terminal: type `claude`

"Your terminal" = **Terminal > New Terminal** in VS Code.

---

<!-- _class: big -->

## Two setup paths

<div class="wide-fig"><svg viewBox="0 0 1100 284"><defs><marker id="a7" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="6" y="74" font-size="19" text-anchor="start" >MAC</text><text class="fade" style="--d:0.3" x="6" y="214" font-size="19" text-anchor="start" >WINDOWS</text><rect class="fade" style="--d:0.6" x="112" y="36" width="150" height="212" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.6" x="187" y="134" font-size="21" text-anchor="middle" >Install</text><text class="fade" style="--d:0.6" x="187" y="162" font-size="21" text-anchor="middle" >VS Code</text><rect class="fade" style="--d:1.2" x="300" y="166" width="210" height="82" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.2" x="405" y="200" font-size="18" text-anchor="middle" >PowerShell, as admin:</text><text class="fade" style="--d:1.2" x="405" y="228" font-size="20" text-anchor="middle" font-family="monospace">wsl --install</text><rect class="fade" style="--d:1.8" x="548" y="166" width="180" height="82" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.8" x="638" y="200" font-size="18" text-anchor="middle" >Restart, then make</text><text class="fade" style="--d:1.8" x="638" y="228" font-size="18" text-anchor="middle" >an Ubuntu user</text><rect class="fade" style="--d:2.4" x="766" y="166" width="160" height="82" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.4" x="846" y="200" font-size="15" text-anchor="middle" >Add WSL extension,</text><text class="fade" style="--d:2.4" x="846" y="228" font-size="15" text-anchor="middle" >connect to WSL</text><rect class="fade" style="--d:3.0" x="964" y="36" width="126" height="212" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:3.0" x="1027" y="110" font-size="20" text-anchor="middle" >Install</text><text class="fade" style="--d:3.0" x="1027" y="138" font-size="20" text-anchor="middle" >Claude Code</text><text class="fade" style="--d:3.0" x="1027" y="166" font-size="20" text-anchor="middle" >in VS Code's</text><text class="fade" style="--d:3.0" x="1027" y="194" font-size="20" text-anchor="middle" >terminal</text><path class="draw" style="--d:3.1" pathLength="1" d="M266 67L958 67" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:1.0" pathLength="1" d="M266 207L294 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:1.6" pathLength="1" d="M514 207L542 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:2.2" pathLength="1" d="M732 207L760 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/><path class="draw" style="--d:2.8" pathLength="1" d="M930 207L958 207" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a7)"/></svg></div>

After that, every step is the same.

<p class="small">Needs macOS 15 (Sequoia)+, or Windows 10 version 2004 (build 19041)+ or Windows 11, and 4 GB RAM.</p>

---

<!-- _class: big -->

## Where you type matters

<div class="wins"><div><div class="term"><span class="tt">VS Code terminal (Mac)</span><div style="--d:.5"><b>you@Mac my-first-project</b> <u>%</u></div></div><p><b>Mac.</b> <b>Terminal &gt; New Terminal</b> in VS Code. Used for everything.</p></div><div><div class="term"><span class="tt">VS Code terminal (Windows)</span><div style="--d:1.3"><b>you@PC:~/my-first-project</b><u>$</u></div></div><p><b>Windows.</b> The same menu. Line ends in <code>$</code>; the corner says <b>WSL: Ubuntu</b>.</p></div><div><div class="term"><span class="tt">PowerShell</span><div style="--d:2.1"><u>PS</u> <b>C:\Users\you&gt;</b></div></div><p><b>Windows, once.</b> Line starts with <code>PS</code>. Only for <code>wsl --install</code>.</p></div></div>

Inside Claude Code you type **plain English**. At the terminal's own line you type **commands**.

---

## Live demo: install

VS Code first (`code.visualstudio.com`). Windows: `wsl --install`, restart, add the **WSL** extension, then **WSL: Connect to WSL**.

Then in VS Code, **Terminal > New Terminal**:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Look for: `Claude Code successfully installed!`

Open a **new** terminal (bin icon, then **Terminal > New Terminal**):

```bash
claude --version
```

```text
2.1.296 (Claude Code)
```

<p class="small">Your number will be higher. "command not found"? See the PATH fix in the README.</p>

---

## Windows tips

- Typing a password shows **nothing**. That's normal.
- **Check the bottom left corner every time:** it must say **WSL: Ubuntu**.
- Not there? `F1`, then **WSL: Connect to WSL**.
- Your terminal line ends in `$`. If it starts with `PS`, you're in plain Windows.
- `Exec format error`? You're on WSL 1. In PowerShell:

```text
wsl -l -v
wsl --set-version Ubuntu 2
```

<p class="small">Use the name you saw in <code>wsl -l -v</code> instead of Ubuntu if it differs.</p>

---

## Live demo: first session

<style scoped>section { font-size: 27px; }</style>

Make `my-first-project` and open it (VS Code asks if you trust the authors: **Yes**). **Mac:** **File > Open Folder...**, **New Folder**. **Windows:** `mkdir ~/my-first-project && code -r ~/my-first-project`

Then **Terminal > New Terminal**, and type `claude`.

1. Pick a theme (any), press Enter
2. "Select login method": **1. Claude account with subscription**
3. Sign in in the browser with your **UVU email**; pick the class's **Team** if asked
4. `Login successful`, press Enter
5. Trust question: press the down arrow to choose **Yes, I trust this folder**, then press Enter (Enter alone picks **No, exit**, which quits)

---

<!-- _class: big -->

## Signing in on WSL

The browser didn't open?

- Press **`c`** to copy the sign-in link, paste it into your browser

The browser shows a code?

- Paste it at **`Paste code here if prompted >`**, press Enter

You only sign in once per laptop.

---

<!-- _class: big -->

## Read the bottom line

The bottom of the screen shows the **permission mode**.

It starts in **auto**: people were clicking Yes to **97%** of the questions anyway.

**While you learn**, press **`Shift + Tab`** until it says `manual mode on`. Go back to auto when you're comfortable.

<div class="wide-fig"><svg viewBox="0 0 1100 162"><defs><marker id="a13" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="40" y="34" width="200" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="140" y="71" font-size="22" text-anchor="middle" font-family="monospace">auto</text><path class="draw" style="--d:0.7" pathLength="1" d="M246 63L304 63" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a13)"/><rect class="fade" style="--d:1.0" x="310" y="34" width="200" height="58" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.0" x="410" y="71" font-size="22" text-anchor="middle" font-family="monospace">manual</text><path class="draw" style="--d:1.2999999999999998" pathLength="1" d="M516 63L574 63" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a13)"/><rect class="fade" style="--d:1.6" x="580" y="34" width="200" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.6" x="680" y="71" font-size="22" text-anchor="middle" font-family="monospace">accept edits</text><path class="draw" style="--d:1.9" pathLength="1" d="M786 63L844 63" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a13)"/><rect class="fade" style="--d:2.1999999999999997" x="850" y="34" width="200" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.1999999999999997" x="950" y="71" font-size="22" text-anchor="middle" font-family="monospace">plan</text><path class="draw" style="--d:2.8" pathLength="1" d="M950 96V110C950 140 140 140 140 124V100" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:3.3" d="M2 0L-14 -9L-14 9z" transform="translate(140 98) rotate(-90)" fill="#111"/><text class="fade" style="--d:3.2" x="545" y="152" font-size="19" text-anchor="middle" >each press of Shift + Tab moves one step</text><text class="fade" style="--d:1.2" x="410" y="22" font-size="18" text-anchor="middle" >while you learn</text></svg></div>

---

<!-- _class: big shot -->

## On screen: the bottom line

![w:1100](shots/s05-manual-pane.png)

After one `Shift + Tab`: **manual mode on**. Our run on a Mac.

---

<!-- _class: big -->

## Live demo: a permission prompt

```text
Create a file called hello.md with three tips for
staying organised, then explain what you did
```

| Choice | Means |
|---|---|
| **Yes** | do this once, ask next time |
| **Yes, and switch to accept edits ...** / **don't ask again ...** | stop asking about this kind of action |
| **No** | don't; tell it what to do instead |

---

<!-- _class: big shot -->

## On screen: a permission prompt

![h:505](shots/s05-permission-pane.png)

Read what it will create, then choose. Plain **Yes** is choice 1.

---

<!-- _class: big viz -->

## When to say No

<div class="fig" style="top:160px"><div class="term" style="font-size:17px"><span class="tt">Claude Code</span><div style="--d:.5"><i>Create file</i> hello.md</div><div style="--d:1.2"> </div><div style="--d:1.2">Do you want to create hello.md?</div><div style="--d:1.9"><u>&gt; 1. Yes</u></div><div style="--d:2.3">  2. Yes, and switch to accept edits</div><div style="--d:2.7">  3. No</div></div><div class="cap">A sketch of a permission prompt. The wording changes between versions.</div></div>

- You don't understand what it wants to do
- It wants to delete or change files you didn't mention
- It wants to work outside your project folder
- Anything with passwords, keys or money

You can always say No, then ask **"What would that do?"**

---

<!-- _class: big -->

## Permission modes

<style scoped>section { font-size: 26px; } table { font-size: 21px; } .wide-fig { margin: 2px 0 30px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1100 90"><defs><marker id="a16" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="10" y="52" font-size="17" text-anchor="start" >ASKS MORE</text><text class="fade" style="--d:0.3" x="1090" y="52" font-size="17" text-anchor="end" >ASKS LESS</text><rect class="fade" style="--d:0.5" x="150" y="20" width="170" height="52" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.5" x="235" y="54" font-size="21" text-anchor="middle" font-family="monospace">plan</text><path class="draw" style="--d:0.75" pathLength="1" d="M326 46L362 46" stroke="#111" stroke-width="4" fill="none"/><rect class="fade" style="--d:1.0" x="370" y="20" width="170" height="52" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.0" x="455" y="54" font-size="21" text-anchor="middle" font-family="monospace">manual</text><path class="draw" style="--d:1.25" pathLength="1" d="M546 46L582 46" stroke="#111" stroke-width="4" fill="none"/><rect class="fade" style="--d:1.5" x="590" y="20" width="170" height="52" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.5" x="675" y="54" font-size="21" text-anchor="middle" font-family="monospace">accept edits</text><path class="draw" style="--d:1.75" pathLength="1" d="M766 46L802 46" stroke="#111" stroke-width="4" fill="none"/><rect class="fade" style="--d:2.0" x="810" y="20" width="170" height="52" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.0" x="895" y="54" font-size="21" text-anchor="middle" font-family="monospace">auto</text></svg></div>

| Bottom line | Without asking, it... |
|---|---|
| `manual mode on` | only reads. Asks before every change and most commands. |
| `accept edits on` | reads and edits files, and creates, moves or deletes files in this folder. Asks for the rest. |
| `plan mode on` | only reads and plans, changes nothing |
| `auto mode on` | does most things, with safety checks |

While learning: **manual**. You see every change first.

---

<!-- _class: big viz -->

## CLAUDE.md: standing instructions

<div class="fig" style="top:170px"><div class="note"><b>CLAUDE.md</b><span style="--d:.8">- Explain things in plain English</span><span style="--d:1.5">- Ask before deleting files</span><span style="--d:2.2">- Keep answers short</span></div><div class="cap">A plain text file in your project folder. Claude Code reads it at the start of <b>every</b> session.</div></div>

Each session starts fresh. CLAUDE.md is a note it reads **every time**.

1. Type `/init` to create one
2. Add three preferences:
   - Explain things in plain English
   - Ask before deleting files
   - Keep answers short
3. `/exit`, start `claude` again, see the difference

---

<!-- _class: big shot -->

## On screen: an edit to CLAUDE.md

![h:505](shots/s06-prefs-pane.png)

Green lines are what Claude Code wants to add. You approve the edit.

---

<!-- _class: bigger -->

## Safety

- **Never paste** passwords, API keys or other people's private data
- **Read every prompt** before saying yes
- Work in a **project folder**, not your whole laptop
- `Esc` stops it. `/exit` leaves.

---

<!-- _class: big -->

## `/sandbox`: a fence around commands

<style scoped>section { font-size: 27px; }</style>

Prompts rely on **you** reading. A sandbox is a limit your computer enforces.

<div class="wide-fig"><svg viewBox="0 0 1100 310"><defs><marker id="g7" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="30" y="40" width="250" height="230" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="155" y="80" font-size="20" text-anchor="middle">the rest of</text><text class="fade" style="--d:0.4" x="155" y="106" font-size="20" text-anchor="middle">your laptop</text><rect class="fade" style="--d:.9" x="380" y="30" width="340" height="250" fill="var(--butter)" stroke="#111" stroke-width="4" stroke-dasharray="14 8"/><text class="fade" style="--d:0.9" x="550" y="66" font-size="17" text-anchor="middle">THE FENCE</text><rect class="fade" style="--d:1.3" x="430" y="96" width="240" height="120" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.3" x="550" y="140" font-size="20" text-anchor="middle" font-family="monospace">my-first-project/</text><text class="fade" style="--d:1.5" x="550" y="176" font-size="18" text-anchor="middle">commands can</text><text class="fade" style="--d:1.5" x="550" y="200" font-size="18" text-anchor="middle">write here</text><path class="draw" style="--d:2.2" pathLength="1" d="M374 170H292" stroke="#111" stroke-width="4" fill="none" marker-end="url(#g7)"/><path class="draw" style="--d:2.6" pathLength="1" d="M318 150L350 190" stroke="#111" stroke-width="5" fill="none"/><path class="draw" style="--d:2.7" pathLength="1" d="M350 150L318 190" stroke="#111" stroke-width="5" fill="none"/><text class="fade" style="--d:2.8" x="155" y="196" font-size="18" text-anchor="middle">writing here</text><text class="fade" style="--d:2.8" x="155" y="220" font-size="18" text-anchor="middle">is blocked</text><rect class="fade" style="--d:0.6" x="820" y="40" width="250" height="230" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.6" x="945" y="80" font-size="20" text-anchor="middle">the internet</text><path class="draw" style="--d:3.3" pathLength="1" d="M726 170H814" stroke="#111" stroke-width="4" fill="none" marker-end="url(#g7)"/><rect class="fade" style="--d:3.7" x="850" y="130" width="190" height="84" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:3.7" x="945" y="164" font-size="18" text-anchor="middle">a new website:</text><text class="fade" style="--d:3.7" x="945" y="190" font-size="18" text-anchor="middle">asks you first</text></svg></div>

**Windows first**, after `/exit`: `sudo apt-get install bubblewrap socat`. Then `/sandbox`, pick **Sandbox commands, with regular permissions**.

<p class="small">Not a guarantee: keep reading prompts. Turn it off again before part 2. Run on a Mac; the Windows step is being tested.</p>

---

<!-- _class: big shot -->

## On screen: turning the sandbox on

![h:505](shots/s07-sandbox-menu-pane.png)

Type `/sandbox`, move to the **middle** choice, press Enter.

---

<!-- _class: big shot -->

## On screen: the fence at work

![h:505](shots/s07-sandbox-blocked-pane.png)

The fence blocked a write outside the folder. A prompt marked **unsandboxed** asks to go around it: choose **No**.

---

<!-- _class: sky big -->

## Before next session: step 8

1. Create a GitHub account at <https://github.com/signup> and verify your email
2. Send your instructor your **GitHub username** (the course site says where)
3. When the invitation comes, open `github.com/uvu-mgmt4940r-s27` and click **Join**

The invitation takes a day or so, and you can't do part 2 without it.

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
- The assignment, and next lesson

---

<!-- _class: big -->

## Git: snapshots and history

<style scoped>section { font-size: 28px; }</style>

**Git** saves **snapshots** of your folder. Each one is a **commit**.

<div class="wide-fig"><svg viewBox="0 0 1100 340"><defs><marker id="g1" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><path class="draw" style="--d:0.3" pathLength="1" d="M70 262H1030" stroke="#111" stroke-width="4" fill="none"/><rect class="fade" style="--d:0.7" x="110" y="66" width="220" height="118" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.7" x="122" y="92" font-size="16" text-anchor="start" font-family="monospace" fill="#555">my-first-project/</text><text class="fade" style="--d:0.85" x="134" y="122" font-size="19" text-anchor="start" font-family="monospace">hello.md</text><path class="draw" style="--d:1.0" pathLength="1" d="M220 188V240" stroke="#111" stroke-width="3" fill="none" stroke-dasharray=".02 .02"/><circle class="pop" style="--d:1.1" cx="220" cy="262" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:1.2" x="220" y="304" font-size="21" text-anchor="middle">First snapshot</text><text class="fade" style="--d:1.2" x="220" y="328" font-size="16" text-anchor="middle" fill="#555">commit 1</text><rect class="fade" style="--d:1.7" x="440" y="66" width="220" height="118" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.7" x="452" y="92" font-size="16" text-anchor="start" font-family="monospace" fill="#555">my-first-project/</text><text class="fade" style="--d:1.8499999999999999" x="464" y="122" font-size="19" text-anchor="start" font-family="monospace">hello.md</text><text class="fade" style="--d:1.8499999999999999" x="464" y="150" font-size="19" text-anchor="start" font-family="monospace">goals.md</text><path class="draw" style="--d:2.0" pathLength="1" d="M550 188V240" stroke="#111" stroke-width="3" fill="none" stroke-dasharray=".02 .02"/><circle class="pop" style="--d:2.1" cx="550" cy="262" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:2.2" x="550" y="304" font-size="21" text-anchor="middle">Add goals</text><text class="fade" style="--d:2.2" x="550" y="328" font-size="16" text-anchor="middle" fill="#555">commit 2</text><rect class="fade" style="--d:2.7" x="770" y="66" width="220" height="118" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.7" x="782" y="92" font-size="16" text-anchor="start" font-family="monospace" fill="#555">my-first-project/</text><text class="fade" style="--d:2.85" x="794" y="122" font-size="17" text-anchor="start" font-family="monospace" textLength="176" lengthAdjust="spacingAndGlyphs">hello.md (changed)</text><text class="fade" style="--d:2.85" x="794" y="150" font-size="19" text-anchor="start" font-family="monospace">goals.md</text><path class="draw" style="--d:3.0" pathLength="1" d="M880 188V240" stroke="#111" stroke-width="3" fill="none" stroke-dasharray=".02 .02"/><circle class="pop" style="--d:3.1" cx="880" cy="262" r="17" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:3.2" x="880" y="304" font-size="21" text-anchor="middle">Fix a typo</text><text class="fade" style="--d:3.2" x="880" y="328" font-size="16" text-anchor="middle" fill="#555">commit 3</text><path class="draw" style="--d:4.2" pathLength="1" d="M880 56C760 8 340 8 226 54" stroke="#111" stroke-width="3.5" fill="none" stroke-dasharray=".02 .02"/><path class="fade" style="--d:4.7" d="M2 0L-14 -9L-14 9z" transform="translate(226 54) rotate(158)" fill="#111"/><text class="fade" style="--d:4.5" x="552" y="38" font-size="19" text-anchor="middle">you can always go back</text></svg></div>

The list of commits is your **history**. A folder git looks after is a **repository** (**repo**).

---

<!-- _class: big -->

## Branches and pull requests

<div class="wide-fig"><svg viewBox="0 0 1100 330"><defs><marker id="g2" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><path class="draw" style="--d:0.3" pathLength="1" d="M60 270H1040" stroke="#111" stroke-width="5" fill="none"/><text class="fade" style="--d:0.4" x="60" y="312" font-size="20" text-anchor="start">main: the official version</text><circle class="pop" style="--d:0.7" cx="150" cy="270" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><path class="draw" style="--d:1.2" pathLength="1" d="M150 270C230 270 220 110 300 110H760C840 110 830 270 910 270" stroke="#111" stroke-width="5" fill="none"/><text class="fade" style="--d:1.5" x="300" y="76" font-size="20" text-anchor="start">add-goals: a safe draft (a branch)</text><circle class="pop" style="--d:1.9" cx="380" cy="110" r="17" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:2.3" cx="540" cy="110" r="17" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:2.0" x="380" y="156" font-size="17" text-anchor="middle">create goals.md</text><text class="fade" style="--d:2.4" x="540" y="156" font-size="17" text-anchor="middle">commit</text><path class="fade" style="--d:2.9" d="M790 92V112" stroke="#111" stroke-width="3" stroke-dasharray="4 5" fill="none"/><rect class="fade" style="--d:2.9" x="680" y="14" width="220" height="78" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.9" x="790" y="46" font-size="19" text-anchor="middle">pull request:</text><text class="fade" style="--d:2.9" x="790" y="72" font-size="19" text-anchor="middle">read what changed</text><circle class="pop" style="--d:3.6" cx="910" cy="270" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:3.7" x="910" y="312" font-size="20" text-anchor="middle">merge</text><text class="fade" style="--d:0.8" x="150" y="238" font-size="16" text-anchor="middle" fill="#555">start here</text></svg></div>

Try a change on a **branch**. `main` stays exactly as it was until you **merge**.

A **pull request** (PR) means: "review this before it becomes official".

---

<!-- _class: big -->

## GitHub: the online copy

<div class="wide-fig"><svg viewBox="0 0 1100 320"><defs><marker id="g3" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="60" y="60" width="360" height="220" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="240" y="100" font-size="26" text-anchor="middle">Your laptop</text><text class="fade" style="--d:0.4" x="240" y="128" font-size="17" text-anchor="middle">where you work</text><rect class="fade" style="--d:0.8" x="680" y="60" width="360" height="220" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.8" x="860" y="100" font-size="26" text-anchor="middle">GitHub</text><text class="fade" style="--d:0.8" x="860" y="128" font-size="17" text-anchor="middle">the online copy, private</text><circle class="pop" style="--d:1.1" cx="150" cy="210" r="15" fill="#fff" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.3" cx="240" cy="210" r="15" fill="#fff" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.5" cx="330" cy="210" r="15" fill="#fff" stroke="#111" stroke-width="3.5"/><path class="draw" style="--d:1.0" pathLength="1" d="M150 210H330" stroke="#111" stroke-width="4" fill="none"/><circle class="pop" style="--d:1.3" cx="770" cy="210" r="15" fill="#fff" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.5" cx="860" cy="210" r="15" fill="#fff" stroke="#111" stroke-width="3.5"/><path class="draw" style="--d:1.2" pathLength="1" d="M770 210H860" stroke="#111" stroke-width="4" fill="none"/><circle class="pop" style="--d:2.6" cx="950" cy="210" r="15" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><path class="draw" style="--d:2.5" pathLength="1" d="M860 210H950" stroke="#111" stroke-width="4" fill="none"/><path class="draw" style="--d:2.0" pathLength="1" d="M430 130H670" stroke="#111" stroke-width="4" fill="none" marker-end="url(#g3)"/><text class="fade" style="--d:2.2" x="550" y="112" font-size="20" text-anchor="middle">push: send commits up</text><path class="draw" style="--d:3.2" pathLength="1" d="M670 230H430" stroke="#111" stroke-width="4" fill="none" marker-end="url(#g3)"/><text class="fade" style="--d:3.4" x="550" y="266" font-size="20" text-anchor="middle">pull: bring commits down</text></svg></div>

Your backup. **Private**: only you and your instructor. Your business ideas stay yours.

---

<!-- _class: bigger viz -->

## Why this matters with AI

<div class="fig" style="top:190px"><svg viewBox="0 0 400 250"><defs><marker id="a25" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><circle class="pop" style="--d:.5" cx="70" cy="160" r="22" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:0.6" x="70" y="212" font-size="20" text-anchor="middle" >commit</text><text class="fade" style="--d:0.6" x="70" y="236" font-size="16" text-anchor="middle" >(a save point)</text><path class="draw" style="--d:1.1" pathLength="1" d="M98 160L196 160" stroke="#111" stroke-width="4" fill="none" marker-end="url(#a25)"/><rect class="fade" style="--d:1.5" x="202" y="124" width="180" height="72" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.5" x="292" y="154" font-size="20" text-anchor="middle" >a big change</text><text class="fade" style="--d:1.5" x="292" y="180" font-size="20" text-anchor="middle" >by Claude Code</text><path class="draw" style="--d:2.4" pathLength="1" d="M292 118C270 34 100 34 74 130" stroke="#111" stroke-width="4" stroke-dasharray=".03 .03" fill="none" marker-end="url(#a25)"/><text class="fade" style="--d:2.8" x="184" y="44" font-size="19" text-anchor="middle" >not what you wanted? undo</text></svg></div>

Claude Code changes **real files** on your laptop.

Sometimes it changes something you didn't expect.

Git is your **undo button**:

**commit before you ask for a big change.**

---

<!-- _class: big -->

## How you'll work in part 2

<div class="wide-fig"><svg viewBox="0 0 1100 330"><defs><marker id="g4" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="30" y="120" width="190" height="90" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="125" y="156" font-size="20" text-anchor="middle">You:</text><text class="fade" style="--d:0.4" x="125" y="184" font-size="20" text-anchor="middle">plain English</text><path class="draw" style="--d:0.8" pathLength="1" d="M226 165H284" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:1.3" d="M2 0L-14 -9L-14 9z" transform="translate(284 165) rotate(0)" fill="#111"/><rect class="fade" style="--d:1.1" x="290" y="120" width="190" height="90" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.1" x="385" y="172" font-size="22" text-anchor="middle">Claude Code</text><path class="draw" style="--d:1.6" pathLength="1" d="M486 150C526 150 506 70 544 70H574" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:2.1" d="M2 0L-14 -9L-14 9z" transform="translate(574 70) rotate(0)" fill="#111"/><rect class="fade" style="--d:1.9" x="580" y="30" width="300" height="80" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.9" x="730" y="62" font-size="19" text-anchor="middle">looking</text><text class="fade" style="--d:1.9" x="730" y="90" font-size="18" text-anchor="middle" font-family="monospace">git status, log, diff</text><text class="fade" style="--d:2.2" x="990" y="76" font-size="19" text-anchor="middle">runs, no question</text><path class="draw" style="--d:2.6" pathLength="1" d="M486 180C526 180 506 260 544 260H574" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:3.1" d="M2 0L-14 -9L-14 9z" transform="translate(574 260) rotate(0)" fill="#111"/><rect class="fade" style="--d:2.9" x="580" y="220" width="300" height="80" fill="var(--butter)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.9" x="730" y="252" font-size="19" text-anchor="middle">changing</text><text class="fade" style="--d:2.9" x="730" y="280" font-size="18" text-anchor="middle" font-family="monospace">git add, commit, push</text><path class="draw" style="--d:3.3" pathLength="1" d="M886 260H924" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:3.8" d="M2 0L-14 -9L-14 9z" transform="translate(924 260) rotate(0)" fill="#111"/><rect class="fade" style="--d:3.6" x="930" y="226" width="150" height="68" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:3.6" x="1005" y="254" font-size="19" text-anchor="middle">asks you</text><text class="fade" style="--d:3.6" x="1005" y="280" font-size="19" text-anchor="middle">first</text></svg></div>

**Manual mode** while you learn: `Shift + Tab` until `manual mode on`. Pick plain **Yes**, never "Yes, and don't ask again", so you see every push. Switch to auto once this feels routine.

---

<!-- _class: big -->

## Step 8: a GitHub account

- Sign up at <https://github.com/signup>, verify your email
- Pick a username you're happy for an employer to see
- **Send your instructor your username**, then **Join** the class organization

You did this at home. Not a member yet? Tell your instructor **now**.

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
git config --global user.email "you@example.com"
```

Use the email on your GitHub account. In Claude Code? Type `/exit` first, or open a second terminal with **+**.

<p class="small">Any Mac (being tested): a window may offer the "command line developer tools". Click Install, then run <code>git --version</code> again.</p>

---

## Step 10 on a Mac: install `gh`, GitHub's command-line tool

Apple menu > **About This Mac**: **Chip: Apple M...** = Apple chip. **Processor: ... Intel** = Intel.

| Apple chip, in your terminal | Intel (not tested) |
|---|---|
| Install Homebrew: the line from <https://brew.sh> | Download `gh_..._macOS_universal.pkg` from <https://github.com/cli/cli/releases/latest> |
| Return; your Mac password (shows nothing) | Open it; macOS blocks it (GitHub doesn't sign it) |
| Run the **Next steps** lines it prints | **System Settings > Privacy & Security > Open Anyway** |
| Open a new terminal, then `brew install gh` | Only for this file. Never for other downloads. |

<p class="small">macOS 15 (Sequoia) or later, and an administrator account. The Intel steps are not tested: we have no Intel Mac. Tell your instructor if something looks different.</p>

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

## Step 11: sign in with `gh`

```bash
gh auth login
```

| It asks about | Choose |
|---|---|
| where you use GitHub | **GitHub.com** |
| protocol for Git operations | **HTTPS** |
| authenticate Git with your GitHub credentials | **Y** |
| how to authenticate | **Login with a web browser** |

Type the one-time code in the browser. WSL: the browser may not open; the code is already on your clipboard. Open <https://github.com/login/device> yourself and paste it.

Then check: `gh auth status` shows **your** username. No tokens, ever.

Wrong username? `gh auth logout`, sign out of github.com in your browser (or use a private window), then `gh auth login` again.

---

## Live demo: make a repo

VS Code has `my-first-project` open. In a new terminal, type `claude` (manual mode). Sandbox off first: `/sandbox`, **No sandbox**.

```text
Make this folder a git repository with the branch name main.
Then save a first snapshot (a commit) of all the files, with
the message "First snapshot". Explain each command before
you run it.
```

Probably: `git init -b main` (or `git init` + `git branch -M main`), `git add`, `git commit`

Check: "Show me the git history and the current branch"

```text
dacb0d2 First snapshot
main
```

<p class="small">Your code at the start of the line will be different.</p>

---

<!-- _class: big shot -->

## On screen: the first git prompt

![h:505](shots/s12-init-pane.png)

It explains `git init -b main`, then asks. Always plain **Yes** for git.

---

<!-- _class: big -->

## Live demo: a private GitHub copy

```text
Use gh to create a new PRIVATE GitHub repository called
uvu-mgmt4940r-s27/my-first-project-yourusername from this
folder, with the remote named origin, and push the main
branch. It must be private, and it must be in the
uvu-mgmt4940r-s27 organization.
```

Probably:

```text
gh repo create uvu-mgmt4940r-s27/my-first-project-yourusername \
  --private --source=. --remote=origin --push
```

**Before you say Yes, look for `--private` and `uvu-mgmt4940r-s27/`.** Either one missing? Say No.

---

<!-- _class: big shot -->

## On screen: creating the private repo

![h:505](shots/s13-create-pane.png)

Before **Yes**: find `--private` and `uvu-mgmt4940r-s27/` in the command.

---

<!-- _class: big shot -->

## On screen: the repo on GitHub

![h:505](shots/s13-repo.png)

The organization in front of the name, and a **Private** label. Ours was taken at the end of the lesson: yours has two files.

---

<!-- _class: big -->

## The loop you'll use all term

<div class="wide-fig"><svg viewBox="0 0 1100 150"><defs><marker id="a34" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect class="fade" style="--d:0.4" x="20" y="22" width="150" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.4" x="95" y="58" font-size="21" text-anchor="middle" >branch</text><path class="draw" style="--d:0.6" pathLength="1" d="M174 50L196 50" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:1.1" d="M2 0L-14 -9L-14 9z" transform="translate(196 50) rotate(0)" fill="#111"/><rect class="fade" style="--d:0.9" x="200" y="22" width="150" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.9" x="275" y="58" font-size="21" text-anchor="middle" >change</text><path class="draw" style="--d:1.1" pathLength="1" d="M354 50L376 50" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:1.6" d="M2 0L-14 -9L-14 9z" transform="translate(376 50) rotate(0)" fill="#111"/><rect class="fade" style="--d:1.4" x="380" y="22" width="150" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.4" x="455" y="58" font-size="21" text-anchor="middle" >push</text><path class="draw" style="--d:1.6" pathLength="1" d="M534 50L556 50" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:2.1" d="M2 0L-14 -9L-14 9z" transform="translate(556 50) rotate(0)" fill="#111"/><rect class="fade" style="--d:1.9" x="560" y="22" width="150" height="56" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.9" x="635" y="58" font-size="21" text-anchor="middle" >pull request</text><path class="draw" style="--d:2.1" pathLength="1" d="M714 50L736 50" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:2.6" d="M2 0L-14 -9L-14 9z" transform="translate(736 50) rotate(0)" fill="#111"/><rect class="fade" style="--d:2.4" x="740" y="22" width="150" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.4" x="815" y="58" font-size="21" text-anchor="middle" >merge</text><path class="draw" style="--d:2.6" pathLength="1" d="M894 50L916 50" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:3.1" d="M2 0L-14 -9L-14 9z" transform="translate(916 50) rotate(0)" fill="#111"/><rect class="fade" style="--d:2.9" x="920" y="22" width="150" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:2.9" x="995" y="58" font-size="21" text-anchor="middle" >pull</text><path class="draw" style="--d:3.4" pathLength="1" d="M995 82V96C995 128 95 128 95 112V88" stroke="#111" stroke-width="4" fill="none"/><path class="fade" style="--d:3.9" d="M2 0L-14 -9L-14 9z" transform="translate(95 86) rotate(-90)" fill="#111"/><text class="fade" style="--d:3.8" x="545" y="140" font-size="19" text-anchor="middle" >then the next change</text></svg></div>

```text
Make a new branch called add-goals. On it, create goals.md
with three goals I have for this course, commit it, push the
branch to GitHub, and open a pull request with a clear title
and a short description of what changed and why.
```

Probably: `git switch -c add-goals`, `git add`, `git commit`, `git push -u origin add-goals`, `gh pr create`

---

<!-- _class: big shot -->

## On screen: opening the pull request

![h:505](shots/s14-pr-pane.png)

`gh pr create` with a title and a description of what changed and why.

---

<!-- _class: big -->

## Merge on GitHub, then pull

<div class="wide-fig"><svg viewBox="0 0 1100 310"><defs><marker id="g5" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="30" y="86" font-size="19" text-anchor="start">GITHUB</text><text class="fade" style="--d:0.3" x="30" y="246" font-size="19" text-anchor="start">YOUR LAPTOP</text><path class="draw" style="--d:0.5" pathLength="1" d="M240 80H800" stroke="#111" stroke-width="5" fill="none"/><circle class="pop" style="--d:0.7" cx="260" cy="80" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:0.9" cx="440" cy="80" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.6" cx="780" cy="80" r="21" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:1.7" x="780" y="36" font-size="19" text-anchor="middle">merged pull request</text><path class="draw" style="--d:0.5" pathLength="1" d="M240 240H470" stroke="#111" stroke-width="5" fill="none"/><circle class="pop" style="--d:0.8" cx="260" cy="240" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.0" cx="440" cy="240" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="fade" style="--d:2.2" cx="780" cy="240" r="21" fill="none" stroke="#111" stroke-width="3" stroke-dasharray="6 6"/><text class="fade" style="--d:2.3" x="780" y="290" font-size="18" text-anchor="middle">not here yet</text><path class="draw" style="--d:2.8" pathLength="1" d="M780 108V212" stroke="#111" stroke-width="4" fill="none" marker-end="url(#g5)"/><text class="fade" style="--d:3.0" x="800" y="166" font-size="24" text-anchor="start">pull</text><text class="fade" style="--d:3.4" x="960" y="236" font-size="17" text-anchor="middle">forget, and your</text><text class="fade" style="--d:3.4" x="960" y="260" font-size="17" text-anchor="middle">next push is refused</text></svg></div>

<style scoped>section { font-size: 27px; }</style>

1. On GitHub: read **Files changed**, then **Merge pull request**
2. In Claude Code: "Switch back to main and pull the latest changes."

<p class="small">Push refused with <code>(fetch first)</code>? Ask Claude Code to pull as a merge, then push again. Never <code>--force</code>.</p>

---

<!-- _class: big shot -->

## On screen: the pull request on GitHub

![h:505](shots/s14-prpage.png)

Read the title and description, then open **Files changed**.

---

<!-- _class: big shot -->

## On screen: the Merge button

![h:505](shots/s14-merge.png)

At the bottom of the Conversation tab: **Merge pull request**, then **Confirm merge**.

---

<!-- _class: big -->

## Undo safely

<div class="wide-fig"><svg viewBox="0 0 1100 320"><defs><marker id="g6" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text class="fade" style="--d:0.3" x="270" y="34" font-size="19" text-anchor="middle">NOT COMMITTED YET</text><text class="fade" style="--d:0.3" x="830" y="34" font-size="19" text-anchor="middle">ALREADY COMMITTED</text><path class="fade" style="--d:.3" d="M550 16V300" stroke="#111" stroke-width="2.5" stroke-dasharray="7 6"/><path class="draw" style="--d:0.5" pathLength="1" d="M70 150H250" stroke="#111" stroke-width="5" fill="none"/><circle class="pop" style="--d:0.6" cx="90" cy="150" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:0.8" cx="230" cy="150" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><rect class="fade" style="--d:1.3" x="320" y="118" width="150" height="64" fill="var(--hl)" stroke="#111" stroke-width="3" stroke-dasharray="8 6"/><text class="fade" style="--d:1.3" x="395" y="92" font-size="18" text-anchor="middle">a change you don't want</text><path class="draw" style="--d:2.0" pathLength="1" d="M330 124L460 176" stroke="#111" stroke-width="5" fill="none"/><path class="draw" style="--d:2.2" pathLength="1" d="M460 124L330 176" stroke="#111" stroke-width="5" fill="none"/><text class="fade" style="--d:2.6" x="270" y="246" font-size="24" text-anchor="middle" font-family="monospace">git restore</text><text class="fade" style="--d:2.8" x="270" y="278" font-size="18" text-anchor="middle">file back to the last snapshot.</text><text class="fade" style="--d:2.8" x="270" y="302" font-size="18" text-anchor="middle">That change is gone for good.</text><path class="draw" style="--d:0.5" pathLength="1" d="M620 150H1040" stroke="#111" stroke-width="5" fill="none"/><circle class="pop" style="--d:0.6" cx="650" cy="150" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><circle class="pop" style="--d:1.5" cx="790" cy="150" r="17" fill="var(--hl)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:1.6" x="790" y="112" font-size="17" text-anchor="middle">the mistake</text><circle class="pop" style="--d:2.4" cx="990" cy="150" r="17" fill="var(--sky)" stroke="#111" stroke-width="3.5"/><text class="fade" style="--d:2.5" x="990" y="112" font-size="17" text-anchor="middle">the undo</text><path class="draw" style="--d:3.0" pathLength="1" d="M966 176C920 214 850 214 812 178" stroke="#111" stroke-width="3.5" fill="none" stroke-dasharray=".02 .02" marker-end="url(#g6)"/><text class="fade" style="--d:3.3" x="830" y="246" font-size="24" text-anchor="middle" font-family="monospace">git revert</text><text class="fade" style="--d:3.5" x="830" y="278" font-size="18" text-anchor="middle">a new commit that does the opposite.</text><text class="fade" style="--d:3.5" x="830" y="302" font-size="18" text-anchor="middle">History keeps both.</text></svg></div>

**Never `git reset --hard` or `git push --force` on pushed work.** See one in a prompt? Say **No**.

---

<!-- _class: big -->

## Live demo: undo, twice

**Not committed yet:**

```text
Throw away my uncommitted change to hello.md with git restore.
```

The command should name `hello.md` only. That change is gone for good.

**Already committed:**

```text
Undo my last commit with git revert, so the history keeps a
record. Don't use reset. Then push main to GitHub.
```

See `reset --hard` or `--force` in a prompt? Choose **No**.

---

<!-- _class: big shot -->

## On screen: the history after a revert

![h:505](shots/s15-history-pane.png)

The newest line starts with **Revert**. The commit it undid is still there, below it.

---

<!-- _class: big -->

## Your instructor can already see it

Your repo is in the class organization, `uvu-mgmt4940r-s27`.

- Your instructor owns the organization, so they can open every repo in it
- You can't see your classmates' repos
- Nothing to invite, nothing to share

**Don't add collaborators. Don't make the repo public.**

---

<!-- _class: sky -->

## Assignment

<style scoped>section { font-size: 25px; } table { font-size: 21px; }</style>

One document, two parts, **10 points**.

**Part 1:** screenshots of `claude --version` and a permission prompt, your CLAUDE.md with three preferences, one paragraph on the prompt you saw.

**Part 2:** your **private** repo's address in the class organization, a screenshot showing **Private**, the address of a **merged** pull request, one paragraph on when you would use a branch.

| Criterion | Points |
|---|---|
| Part 1: installed and running, both screenshots | 2 |
| Part 1: CLAUDE.md with three meaningful preferences | 1 |
| Part 1: permission paragraph shows understanding | 2 |
| Part 2: repo exists in the class organization (1), screenshot shows Private (1) | 2 |
| Part 2: merged PR with a sensible title and description | 2 |
| Part 2: reflection: a real branch situation, the risk, a safe undo | 1 |

---

<!-- _class: sky bigger -->

## Next lesson: The agentic AI workflow

Plan, build, review: the loop you'll use all term.

In lesson 4 you'll make a new private repo for your project the same way (step 13), in the same organization.

`my-first-project` stays as your practice repo.
