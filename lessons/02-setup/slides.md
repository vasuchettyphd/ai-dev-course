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
---

<!-- _class: lead -->

# Lesson 2: Setting up Claude Code, git and GitHub

From Prompt to Product: Vibe Coding Your Next Venture

<p class="small">Install and first screens tested with Claude Code 2.1.296 on Ubuntu Linux (in a container), 10 October 2026. Steps 3e-6 (except finishing sign-in) tested in Ubuntu on WSL 2 (Windows) with Claude Code 2.1.312, 29 October 2026. The Mac steps and the Windows steps that turn on WSL (3a-3d) are being tested on real laptops.</p>

---

<!-- _class: why big -->

## Why it matters for your venture

An AI agent can change files on your laptop. Knowing what you are approving is the difference between a tool you control and one you hope behaves.

Git keeps every version you save, so a change that goes wrong can be undone.

<style scoped>section { font-size: 29px; }</style>

**This lesson's readings:**

- Terminal guide for new users (Anthropic, 10 min)
- Living dangerously with Claude (Simon Willison, 6 min)
- Hello World and GitHub flow (GitHub Docs, 16 min)

---

<!-- _class: sky big -->

## Today

**Part 1: Claude Code**

- What it is, and what it costs
- Installing it: Mac, and Windows with WSL
- First session, permission prompts and modes
- CLAUDE.md, staying safe, and VS Code to see your files

**Part 2: Git and GitHub**

- What they are, and why they matter with AI
- A GitHub account, git, the GitHub CLI (`gh`), signing in
- A repo, a private GitHub copy, a pull request, a safe undo

---

<!-- _class: big -->

## What Claude Code is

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

<!-- _class: big -->

## The terminal in 2 minutes

A window where you **type** commands and press **Enter**.

| You type | It means |
|---|---|
| `~` | your home folder |
| `cd ~` | go into a folder (here, home) |
| `mkdir my-first-project` | make a new folder |

Paste: `Cmd + V` on a Mac; `Ctrl + Shift + V` or right-click in Ubuntu.

---

<!-- _class: big -->

## Two install paths

| Mac | Windows |
|---|---|
| Open **Terminal** (`Cmd + Space`, "Terminal") | **PowerShell** as administrator: `wsl --install` |
| | Restart, create Ubuntu username + password |
| In Terminal: the install line | In the **Ubuntu** window: the same install line |

After that, every step is the same.

<p class="small">Needs macOS 15 (Sequoia)+, or Windows 10 version 2004 (build 19041)+ or Windows 11, and 4 GB RAM.</p>

---

<!-- _class: big -->

## Where you type matters

| Window | How you can tell | Used for |
|---|---|---|
| Terminal (Mac) | opened from Spotlight | everything |
| PowerShell | line starts with `PS C:\` | only `wsl --install` and WSL fixes |
| Ubuntu | not `PS`; line ends with `$` | everything else on Windows |

The install line belongs in **Ubuntu**, not PowerShell.

---

## Live demo: install

In Terminal (Mac) or the Ubuntu window (Windows):

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Look for: `✔ Claude Code successfully installed!`

Open a **new** terminal, then:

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
- See your Ubuntu files in File Explorer:

```bash
explorer.exe .
```

- `Exec format error`? You're on WSL 1. In PowerShell:

```powershell
wsl -l -v
wsl --set-version Ubuntu 2
```

<p class="small">Use the name you saw in <code>wsl -l -v</code> instead of Ubuntu if it differs.</p>

---

## Live demo: first session

```bash
cd ~
mkdir my-first-project && cd my-first-project && claude
```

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

Recent versions often start in **auto**: fewer questions.

For today: press **`Shift + Tab`** until it says `manual mode on`.

```text
auto -> manual -> accept edits -> plan -> auto
```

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

<!-- _class: big -->

## When to say No

- You don't understand what it wants to do
- It wants to delete or change files you didn't mention
- It wants to work outside your project folder
- Anything with passwords, keys or money

You can always say No, then ask **"What would that do?"**

---

<!-- _class: big -->

## Permission modes

| Bottom line | Without asking, it... |
|---|---|
| `manual mode on` | only reads. Asks before every change and most commands. |
| `accept edits on` | reads and edits files, and creates, moves or deletes files in this folder. Asks for the rest. |
| `plan mode on` | only reads and plans, changes nothing |
| `auto mode on` | does most things, with safety checks |

While learning: **manual**. You see every change first.

---

<!-- _class: big -->

## CLAUDE.md: standing instructions

Each session starts fresh. CLAUDE.md is a note it reads **every time**.

1. Type `/init` to create one
2. Add three preferences:
   - Explain things in plain English
   - Ask before deleting files
   - Keep answers short
3. `/exit`, start `claude` again, see the difference

---

<!-- _class: bigger -->

## Safety

- **Never paste** passwords, API keys or other people's private data
- **Read every prompt** before saying yes
- Work in a **project folder**, not your whole laptop
- `Esc` stops it. `/exit` leaves.

---

<!-- _class: big -->

## VS Code: see your files (being tested)

Claude Code does the writing. **VS Code** is where you look.

- Free, from Microsoft: `code.visualstudio.com`
- **Mac:** drag it to Applications, then **File > Open Folder**
- **Windows:** install it in Windows, add the **WSL** extension, then in Ubuntu:

```bash
cd ~/my-first-project
code .
```

Click `hello.md` in the list on the left. That is step 7.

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

<!-- _class: big -->

## Git: snapshots and history

- **Git** saves **snapshots** of the files in a folder
- Each snapshot is a **commit**: what every file looked like, plus a message
- The list of commits is your **history**
- You can always go back to an earlier snapshot

A folder git looks after is a **repository** (**repo**).

---

<!-- _class: bigger -->

## Branches and pull requests

- A **branch** is a **safe draft**. `main` is the official version.
- Try a change on a branch; `main` stays exactly as it was
- A **pull request** (PR): "review this before it becomes official"
- Read what changed, then **merge** it into `main`

---

<!-- _class: big -->

## GitHub: the online copy

- **github.com** keeps an online copy of your repo: your backup
- **push**: send new commits up to GitHub
- **pull**: bring new commits down from GitHub
- Your repos this term are **private**: only you, and people you invite

Your business ideas stay yours.

---

<!-- _class: bigger -->

## Why this matters with AI

Claude Code changes **real files** on your laptop.

Sometimes it changes something you didn't expect.

Git is your **undo button**:

**commit before you ask for a big change.**

---

## How you'll work in part 2

You ask Claude Code in **plain English**. For each step the README shows:

1. **The prompt** to type
2. **What Claude Code will probably do:** the commands, the permission prompts
3. **What to check** afterwards

| Runs without asking (read-only) | Asks first |
|---|---|
| `git status`, `git log`, `git diff` | `git add`, `git commit`, `git push`, `git restore`, `git revert` |

Use **manual mode**: `Shift + Tab` until `manual mode on`.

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

In your terminal:

```bash
git --version
```

```text
git version 2.43.0
```

Ubuntu says git is not found? `sudo apt update && sudo apt install -y git`

```bash
git config --global user.name "Your Name"
git config --global user.email "12345678+yourusername@users.noreply.github.com"
```

<p class="small">Any Mac (being tested): a window may offer the "command line developer tools". Click Install, then run <code>git --version</code> again.</p>

---

## Step 10 on a Mac: install `gh`, GitHub's command-line tool

Apple menu > **About This Mac**: **Chip: Apple M...** = Apple chip. **Processor: ... Intel** = Intel.

| Apple chip, in Terminal | Intel (being tested) |
|---|---|
| Install Homebrew: the line from <https://brew.sh> | Download `gh_..._macOS_universal.pkg` from <https://github.com/cli/cli/releases/latest> |
| Return; your Mac password (shows nothing) | Open it; macOS blocks it (GitHub doesn't sign it) |
| Run the **Next steps** lines it prints | **System Settings > Privacy & Security > Open Anyway** |
| Reopen Terminal, then `brew install gh` | Only for this file. Never for other downloads. |

<p class="small">macOS 15 (Sequoia) or later, and an administrator account. All Mac steps are being tested.</p>

---

<!-- _class: big -->

## Step 10 on Windows, then check

In the **Ubuntu window** (never PowerShell): paste GitHub's official apt block from the README. It asks for your Ubuntu password (typing shows nothing).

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

```bash
cd ~/my-first-project && claude
```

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

**branch -> change -> push -> pull request -> merge -> pull**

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

**Part 1:** screenshots of `claude --version` and a permission prompt, your CLAUDE.md with three preferences, one paragraph on the prompt you saw.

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
