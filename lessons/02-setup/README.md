# Lesson 2: Setting up Claude Code, git and GitHub

**Goal:** set up VS Code and Claude Code on your own laptop, run your first session, approve (or refuse) its requests with confidence, and give it a CLAUDE.md file with your own preferences. Then save versions of your work with git, keep a private copy of it on GitHub, make a change through a pull request, and undo a change safely, all by asking Claude Code in plain English.

**Why it matters for your venture:** An AI agent can change files on your laptop. Knowing what you are approving is the difference between a tool you control and one you hope behaves. Git keeps every version you save, so a change that goes wrong can be undone. That is what lets you move fast without betting the business on each change.

**Read before class** (about 32 minutes in all):

- [Terminal guide for new users](https://code.claude.com/docs/en/terminal-guide), Anthropic, about 10 minutes (skip the troubleshooting section).
- [Living dangerously with Claude](https://simonwillison.net/2025/Oct/22/living-dangerously-with-claude/), Simon Willison, about 6 minutes (a few technical terms; read for the main idea).
- [Hello World](https://docs.github.com/en/get-started/using-github/hello-world), GitHub Docs, about 10 minutes.
- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow), GitHub Docs, about 6 minutes.

**Time:** plan for about 3 hours (an estimate), spread over two class sessions: part 1 in the first, part 2 in the second. Add a restart on Windows, and installing Homebrew on a Mac can make it longer. **Cost:** nothing: your instructor provides your Claude seat (see step 1), and VS Code and a GitHub account are free.

**Tested with:** On 25 December 2026 the lesson changed so that you type everything in the terminal panel inside VS Code instead of in a separate terminal window. The commands are the same ones we tested, but they were tested in separate terminal windows; running them inside VS Code, and steps 2, 3e to 3g and 5a, are being tested. Part 1 (Claude Code): Install and first screens tested with Claude Code 2.1.296 on Ubuntu Linux (in a container), 10 October 2026. Steps 3e-6 tested in Ubuntu on WSL 2 (Windows) with Claude Code 2.1.312, 29 October 2026, on a Max plan, except finishing sign-in (4d). The Mac steps, the Windows steps that turn on WSL (3a-3d), sign-in, and anything that may differ on a class Team seat (the starting mode, the `/usage` screen) are being tested on real laptops. On 23 December 2026, on an Apple chip Mac (macOS 27.2) with Claude Code 2.1.357 already installed, we confirmed where it lives (`~/.local/bin/claude`), the `claude --version` output and where Terminal is; the Mac install itself and the sign-in screens are still being tested. On the same Mac and day we captured Claude Code 2.1.357's first screens in an empty folder: the trust question, `auto mode on` changing to `manual mode on` with one `Shift + Tab`, and the question before creating a file, with its three choices (step 4i). That Mac was already signed in, and not on a class Team seat. The `/sandbox` part of step 7 follows Anthropic's sandboxing page and is being tested. Part 2 (git and GitHub): git 2.43.0 and GitHub CLI (`gh`) 2.102.0 on Ubuntu 24.04 Linux (in a container), 12 October 2026. We tested installing git and `gh`, and every git step that runs on your own computer, using a stand-in for GitHub: creating a repository, saving snapshots, a branch, comparing versions, discarding a change, reverting a commit and a rejected push. Everything that needs a real GitHub account, and the Mac install steps, follow GitHub's, Homebrew's and Apple's docs and are being tested on real Mac and Windows laptops. The git steps and the `gh auth login` questions were also tested in Ubuntu on WSL 2 (Windows) with git 2.53.0 and `gh` 2.102.0, 29 October 2026, again with a stand-in for GitHub. On 23 December 2026, on an Apple chip Mac (macOS 27.2) with Apple's git 2.54.0, Homebrew 7.0.21 and `gh` 2.107.0, we ran every git step that stays on your own computer (first commit, branch, merge, revert, restore) and the outputs matched this page, apart from the two Mac differences now noted in steps 9 and 12; installing Homebrew and `gh` is still being tested on a Mac. The same day, on the same Mac, we ran the GitHub steps for real with `gh`: creating the private repo from the folder, pushing a branch, `gh pr create`, the merge, the pull and the revert in step 15. Still being tested on a Mac: signing in with `gh auth login`, joining the class organization and creating a repo in it from a student's account (steps 8d and 13), doing these steps through Claude Code's prompts, and GitHub's pages in a browser (we merged with `gh`, not the Merge button). On 25 December 2026, on the same Mac with Claude Code 2.1.358 running in VS Code, we ran steps 5f to 7 and 12 to 15 through Claude Code's prompts against real GitHub, and took the screenshots on this page. That Mac was already set up and signed in, so the install and sign-in steps, everything on Windows, and clicking the Merge button in a browser are still being tested.

## Before you start

You need:

- A laptop with **macOS 15 (Sequoia) or later**, or **Windows 10 version 2004 (build 19041) or later**, or **Windows 11**. To check: on a Mac, Apple menu > About This Mac; on Windows, press `Win + R`, type `winver` and press Enter.
- At least **4 GB of memory (RAM)** and an internet connection.
- About 3 hours in all (your first install may take longer), with a time when you can restart your laptop (Windows).
- On a Mac: an **administrator** account on the Mac. If your Mac is older than macOS 15, or it's a work or school Mac where you aren't an administrator, tell your instructor now: the course's Mac steps need both.
- An email address you can open now, to create a GitHub account.

Nothing from lesson 1 is needed. This is your first time in a terminal, and that's fine: every command is below, exactly as you type it, with what you should see.

### What Claude Code is

In lesson 1 you used AI in a web page. Claude Code is different in one important way: it works with **files in a folder on your computer**. You ask it, in plain English, to create, read or change files, and it does the work there. Before it acts, it can stop and ask you: "May I do this?". You decide.

That's the difference from the claude.ai chat website. The chat can only talk to you; Claude Code can actually change things on your laptop. That's what makes it useful for the rest of the course, and why this lesson spends time on saying yes and no.

Claude Code needs a paid Claude plan. **The free claude.ai plan does not include Claude Code.**

### One window for everything: VS Code

**VS Code** (Visual Studio Code) is a free editor from Microsoft. In this course you do everything in it. You don't need to write code in it. Two parts of its window matter:

| Part | Where it is | What you do there |
|---|---|---|
| **Explorer** | the list of files down the left side | click a file to open and read it |
| **Terminal panel** | along the bottom, opened from the menu **Terminal > New Terminal** | run Claude Code, and type the few other commands this course needs |

A **terminal** is a place where you type commands instead of clicking. You type a line, press **Enter**, and the computer answers with text. **"Your terminal"** in this course always means **the Terminal panel inside VS Code**. Claude Code runs there: you type `claude`, then ask for things in plain English.

- **Paste a command:** `Cmd + V` on a Mac, `Ctrl + V` on Windows.
- **You can't click around** in the text you're typing. Use the arrow keys.
- **Typing a password shows nothing at all**, not even dots. That's normal.

Three things you'll type in this lesson:

| You type | It means |
|---|---|
| `~` | Your **home folder**, the folder that belongs to you. |
| `cd ~` | "Change directory": go into a folder, here your home folder. |
| `mkdir my-first-project` | "Make directory": create a new, empty folder called `my-first-project`. |

**Windows students:** you'll also use **PowerShell** once, in step 3, to turn on Ubuntu. After that, everything is in VS Code.

## Part 1: Claude Code

### 1. Join the class's Claude team

> **Being tested:** the invitation steps below follow Anthropic's help pages, read on 23 December 2026. The screens may look a little different.

Your instructor pays for a Claude **Team** plan for the class and invites your **UVU email address** to it. Every seat on it includes Claude Code, so there is nothing for you to buy.

**a. Accept the invitation.** Look in your UVU inbox for an email from Anthropic inviting you to your instructor's team, and click its button. (An invitation lasts 21 days. If you can't find it, check your junk folder, then ask your instructor to send it again.) Create your account, or sign in, **with your UVU address**.

**b. Already have a Claude account with that address?** Claude asks what to do with it. Choose **Keep both accounts**. Don't choose "Use your organization only": that closes your personal account and can't be undone. With both, you switch between them from the account menu in Claude.

**c. Check it.** At <https://claude.ai>, your account menu should show your instructor's team.

What it covers: Claude Code, at no cost to you. Lessons 9 to 14 also use an API key that your instructor's account pays for (lesson 9 sets it up). Your seat has usage limits: a limit for each session of a few hours and a weekly one, and step 7 shows you how to check how much you've used. If you often run out, the way to get more is your own Claude plan, at your own cost.

**Using your own Claude Pro or Max plan instead?** Tell your instructor, so they don't hold a seat for you. Everything in the course works the same way; in step 5, sign in with your own account.

Remember which email you used. You'll sign in with it in step 5.

### 2. Install VS Code

> **Being tested:** this step has not yet been run on real laptops. If something looks different, tell your instructor.

Go to <https://code.visualstudio.com> and click the download button.

- **Mac:** open the file that downloads, then drag **Visual Studio Code** into your **Applications** folder. Open it from there. If macOS asks whether you're sure you want to open an app downloaded from the internet, click **Open**.
- **Windows:** run the installer **in Windows**. Keep **Add to PATH** ticked when it asks, then finish and open VS Code.

Mac students: skip to step 4.

### 3. Windows only: turn on Ubuntu and connect VS Code to it

> **Being tested:** this step is being tested on a real Windows laptop. If something looks different, tell your instructor.

On Windows, your project files and tools live inside **WSL**, the Windows Subsystem for Linux. It's a small Linux computer built into Windows, called **Ubuntu**. With it, every command in this course is the same for you as for a Mac student. You set it up once, here, and then VS Code talks to it for you.

**a. Open PowerShell as administrator.** Click Start, type `PowerShell`, right-click **Windows PowerShell** and choose **Run as administrator**. Click Yes if Windows asks for permission. The line where you type starts with `PS C:\`; that `PS` tells you you're in PowerShell.

**b. Install WSL.** In PowerShell, type:

```powershell
wsl --install
```

This turns on WSL and installs Ubuntu. It can take several minutes.

If Windows says WSL is already installed (or prints a long help text instead of installing; this wording is being tested), click Start and type `Ubuntu`. If Ubuntu is there, open it and go to step d (if it already shows a line ending in `$`, go to step e). If there is no Ubuntu, run this in PowerShell as administrator, then continue with step c:

```powershell
wsl --install -d Ubuntu
```

If that fails too, bring your laptop to office hours.

**c. Restart your computer** when it finishes.

If PowerShell itself asks for a new UNIX username right after `wsl --install`, create it there (same rules as in step d), then restart.

**d. Create your Ubuntu user.** After the restart an Ubuntu window opens by itself (if it doesn't, click Start and type `Ubuntu`). Wait while it finishes setting up. Then it asks you to create a **username** and a **password**:

- The username: short, lowercase, no spaces, for example your first name.
- The password: **typing it shows nothing at all**, not even dots. That's normal. Type it and press Enter, then type it again when asked.

Write the password down somewhere safe. Ubuntu asks for it when you install things. This password is only for Ubuntu on your laptop; it's not your Claude or Windows password.

When you see a line ending in `$`, Ubuntu is ready. Close that window. You won't need it again: from here on you reach Ubuntu through VS Code.

**e. Add the WSL extension to VS Code.** Open VS Code. Press `Ctrl + Shift + X` to open the Extensions list, type `WSL` in the search box, pick the one from **Microsoft** and click **Install**.

**f. Connect VS Code to Ubuntu.** Press `F1`, type `WSL: Connect to WSL` and press Enter. The window reloads. Look at the **bottom left corner** of the window: it should now show **WSL: Ubuntu**. (The first time, VS Code spends a minute installing a small helper inside Ubuntu.)

**Check that corner every time you open VS Code for this course.** If it doesn't say WSL, you're working in plain Windows, where your project and your tools are not. Press `F1` and choose `WSL: Connect to WSL` again.

**g. Open your terminal.** In the menu, choose **Terminal > New Terminal**. A panel opens along the bottom with a line that ends in `$` and doesn't start with `PS`. That's Ubuntu. Type:

```bash
uname
```

It should answer `Linux`.

### 4. Install Claude Code

> **Tested in a separate terminal window:** the install line was tested on Ubuntu (WSL 2). Running it in VS Code's terminal panel, and the Mac install, are being tested. If something looks different, tell your instructor.

**a. Open your terminal.** In VS Code's menu, choose **Terminal > New Terminal**. A panel opens along the bottom with a blinking cursor. (Windows: the bottom left corner of the window must say **WSL: Ubuntu**, and the line must end in `$`.)

**b. Install.** Paste this line into your terminal and press Enter:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Wait; it can take a minute or two. When it finishes, look for this line:

```text
✔ Claude Code successfully installed!
```

You may also see a "Setup notes" warning that `~/.local/bin` is not in your PATH. That's fine for now; step c deals with it. (In our Linux test the installer printed its messages twice. If yours does too, that's harmless.)

- **Mac:** if a window pops up asking to install Apple's "command line developer tools", click Install, wait for it to finish, then run the install line again.
- **Windows:** if you see something like `curl: command not found`, run this, then run the install line again. `sudo` means "do this as the administrator", so it asks for the Ubuntu password you created in step 3d.

  ```bash
  sudo apt update && sudo apt install -y curl
  ```

**c. Check it worked.** Open a fresh terminal: click the **bin icon** at the top right of the terminal panel to close this one, then choose **Terminal > New Terminal** again. Type:

```bash
claude --version
```

You should see a version number followed by `(Claude Code)`. In our test it was:

```text
2.1.296 (Claude Code)
```

Your number will probably be higher, because Claude Code updates itself. Any number is fine.

![VS Code's terminal after typing claude --version: it prints 2.1.358 (Claude Code)](shots/s04-version.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

If instead you see `command not found`, run the line for your laptop, then try `claude --version` again:

```bash
# Mac
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
# Windows (Ubuntu)
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc
```

Windows: if you see `cannot execute binary file: Exec format error`, your Ubuntu is running on the older WSL 1. See the troubleshooting table at the bottom.

### 5. Your first session

> **Tested in a separate terminal window:** these screens were checked in Ubuntu on WSL 2 with Claude Code 2.1.312, except finishing sign-in (5d). On a Mac, the trust question (5e), the mode line and the file question (5i) were checked with 2.1.357. Opening the folder (5a) and how all of it looks inside VS Code are being tested.

From here on, Mac and Windows are the same.

**a. Make a practice folder, open it, and start Claude Code.** Always start Claude Code inside a folder made for the job, so it works there and not across your whole laptop.

- **Mac:** in the menu choose **File > Open Folder...**. Go to your home folder (press `Cmd + Shift + H`), click **New Folder**, name it `my-first-project`, click **Create**, then **Open**.
- **Windows:** in your terminal, type:

  ```bash
  mkdir ~/my-first-project && code -r ~/my-first-project
  ```

  This makes the folder inside Ubuntu and opens it in this window (`-r` means "reuse this window"). The corner should still say **WSL: Ubuntu**.

If VS Code asks whether you trust the authors of the files in this folder, choose the **Yes** answer: it's your own new, empty folder.

The top of the Explorer, on the left, now says `MY-FIRST-PROJECT`. Choose **Terminal > New Terminal**: a terminal opened this way starts inside the folder you have open. Type:

```bash
claude
```

**b. Pick a theme.** The first screen says "Welcome to Claude Code" and "Choose the text style that looks best with your terminal". Any choice is fine. Use the arrow keys if you like, then press Enter. (You can change it later with `/theme`.)

**c. Choose how to sign in.** The next screen says "Select login method:". Choose:

```text
1. Claude account with subscription · Pro, Max, Team, or Enterprise
```

It's already highlighted, so press Enter.

**d. Sign in in the browser.** The terminal shows "Opening browser to sign in…" and a browser tab should open. Sign in with the account your instructor invited: your **UVU email address**. If the page asks which account or plan to use, choose the class's **Team** one, not a personal one, then click **Authorize**. (The exact screens are being tested.)

- **The browser didn't open?** (Common on Windows.) The terminal shows "Browser didn't open? Use the url below to sign in (c to copy)". Press `c` to copy the link, paste it into your browser's address bar and sign in there. If pressing `c` doesn't copy, select the link with the mouse and copy it.
- **The browser shows a code instead of finishing?** After signing in from a copied link, the browser normally shows a code to paste back. Copy the code, go back to your terminal, paste it at `Paste code here if prompted >` and press Enter.

When it works, the terminal shows `Login successful`. Press Enter. You only need to sign in once on this laptop.

**e. Trust the folder.** Claude Code asks "Trust this folder?" and warns that files in it can run code without asking (older versions ask "Quick safety check: Is this a project you created or one you trust?"). Press the down arrow to choose **Yes, I trust this folder**, then press Enter (Enter alone picks **No, exit**, which quits). It's your own new, empty practice folder, so that's safe. (For a folder someone else gave you, think first.)

**f. Look at the bottom of the screen.** You now see the Claude Code prompt, where you type. At the bottom, a short line shows the **permission mode**, for example `auto mode on`. Read what yours says; don't assume. Recent versions often start in **auto** mode, which asks you fewer questions.

![Claude Code's first screen in VS Code's terminal. The bottom line says auto mode on](shots/s05-first-screen.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**g. Switch to manual mode.** For this exercise you want Claude Code to ask before every change. Press `Shift + Tab` and watch the bottom line change. Keep pressing until it says `manual mode on`. The order is:

```text
auto mode on  ->  manual mode on  ->  accept edits on  ->  plan mode on  ->  back to auto
```

(If your session started in manual mode, you're already there. If auto mode isn't available to you, the cycle simply skips it.)

`Shift + Tab` changes the mode for this session only. Every new session starts in its default again (often auto), so check the bottom line each time you start `claude`.

![After one Shift + Tab, the bottom line says manual mode on](shots/s05-manual.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**h. Ask for something.** Type this and press Enter:

```text
Create a file called hello.md with three tips for staying organised, then explain what you did
```

![The request typed at the Claude Code prompt, before pressing Enter](shots/s05-ask.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**i. Meet a permission prompt.** Before creating the file, Claude Code stops and asks you to approve. You'll see the file it wants to create, then a question such as `Do you want to create hello.md?` with choices like these:

| Choice | What it means |
|---|---|
| **Yes** | Do this one thing. It will ask again next time. |
| **Yes, and switch to accept edits ...** (for a file) or **Yes, and don't ask again for ...** (for a command) | Do this, and stop asking about this kind of action. For a file, it switches the whole session to accept edits mode (the bottom line changes to `accept edits on`) until you press `Shift + Tab` or end the session. For some commands the choice is saved for this folder. |
| **No** | Don't do it. Claude Code stops and you can tell it what to do differently. |

Other wording, such as "Yes, and switch to auto mode", may appear for some actions. In this lesson, always pick plain **Yes** or **No**. The exact wording changes with the action (running a command vs editing a file); the meanings are the same.

Use the arrow keys to pick **Yes** and press Enter. Note what the prompt showed you; the assignment asks about it. Claude Code creates `hello.md` and explains what it did. Then ask:

```text
Explain what hello.md says, in two sentences.
```

**When to say No:** say No whenever you don't understand what it wants to do, when it wants to delete or change files you didn't ask about, when it wants to work outside your project folder, or when anything involves passwords, keys or money. You can always say No and ask "What would that do?" first.

![The permission prompt: the contents of hello.md, then Do you want to create hello.md? with Yes selected](shots/s05-permission.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**j. See the file.** `hello.md` is now in the Explorer, the list on the left side of VS Code. Click it to read it.

![After choosing Yes: hello.md appears in the Explorer on the left, and Claude Code explains what it did](shots/s05-created.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

#### The permission modes

| Bottom line shows | Mode | What Claude Code does without asking |
|---|---|---|
| `manual mode on` | Manual | Only reads files. Asks before every change and before most commands. |
| `accept edits on` | Accept edits | Reads and edits files, and runs file commands such as creating, moving or deleting files in this folder without asking. Asks for the rest. |
| `plan mode on` | Plan | Only reads and plans. It won't change anything until you approve its plan. If you approve a plan, check the bottom line again; it may switch mode. |
| `auto mode on` | Auto | Most things, with automatic safety checks in the background. Asks least often. |

Press `Shift + Tab` at any time to switch. While you're learning, **manual** is the safest choice: you see every change before it happens.

### 6. CLAUDE.md: your standing instructions

> **Tested on Windows (WSL):** These screens were checked in Ubuntu on WSL 2 with Claude Code 2.1.312. The Mac check is still being done; if something looks different, tell your instructor.

Every Claude Code session starts fresh: it doesn't remember your last conversation. **CLAUDE.md** is a plain text file where you write instructions that it reads at the start of every session in that folder. Think of it as a note you leave for a new assistant each morning.

Where it lives:

- `CLAUDE.md` in your project folder (here, `~/my-first-project/CLAUDE.md`): instructions for this project.
- `~/.claude/CLAUDE.md`: personal preferences for all your projects. You don't need this one yet.

**a. Create it with `/init`.** In your Claude Code session, type:

```text
/init
```

Claude Code looks at what's in the folder and creates a starting `CLAUDE.md`. It may ask you a few questions, ask permission to create the file (read the prompt and say Yes), or write a longer file than you expect. That's fine: keep the file, and make sure your three preferences end up in it (step b).

If `/init` doesn't do anything useful, skip it and type this instead:

```text
Create a CLAUDE.md with these three rules: Explain things in plain English. Ask before deleting files. Keep answers short.
```

If you used this, your three preferences are already in: skip step b.

![After /init, Claude Code shows the CLAUDE.md it wants to create and asks Do you want to create CLAUDE.md?](shots/s06-init.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**b. Add three personal preferences.** Type this (change the three preferences to your own if you like) and press Enter:

```text
Add a section called "My preferences" to CLAUDE.md with these three rules: Explain things in plain English. Ask before deleting files. Keep answers short.
```

Approve the edit when asked. Good preferences are specific and about how you want to work. Other ideas: "Use US spelling", "Give me one step at a time", "Tell me what a command does before you run it".

![The edit to CLAUDE.md: the new My preferences lines are shown in green, then Do you want to make this edit to CLAUDE.md?](shots/s06-prefs.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**c. Leave and start again.** Type `/exit` to leave Claude Code. Then, in your terminal, start a new session in the same folder:

```bash
claude
```

**d. See the effect.** Ask:

```text
Explain what a CSV file is
```

The answer should follow your preferences: plain English and short. If it doesn't seem to, ask "What preferences do you have for working with me?"; it should list your three. Leave with `/exit`.

![A new session answers Explain what a CSV file is in short, plain English](shots/s06-restart.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

### 7. Cost and safety

> **Tested on Windows (WSL):** These screens were checked in Ubuntu on WSL 2 with Claude Code 2.1.312. The Mac check is still being done; if something looks different, tell your instructor.

**Cost.** Your class seat covers Claude Code. To see how much of your plan you've used: in your terminal, with `my-first-project` open in VS Code, type `claude` to start a session, then type:

```text
/usage
```

It shows your plan's usage bars. The breakdown below them only counts use on this laptop. Limits depend on your plan; see <https://claude.com/pricing>. If you reach one, Claude Code shows a message such as "You've hit your session limit" (there is also a weekly limit). Starting a fresh conversation with `/clear` between unrelated tasks helps your usage go further.

The top of the `/usage` screen may also show a "Total cost" in dollars for this session. That is what the same use would cost on the API; your class seat does not charge it.

**Safety.** Claude Code can change real files on your laptop, so:

- **Never paste passwords, API keys or other people's private data** into Claude Code, or into any AI tool. If a task seems to need one, stop and ask your instructor.
- **Read every permission prompt before saying yes.** If you're not sure, choose No and ask what it would do.
- **Work in a project folder**, not your whole home folder or Desktop.
- **To leave**, type `/exit` (or press `Ctrl + D` twice). To stop Claude Code in the middle of something, press `Esc`.

#### The sandbox: a fence around commands

> **Tested on a Mac:** we ran this part on a Mac with Claude Code 2.1.358 on 25 December 2026. The Windows step (a) follows Anthropic's sandboxing page (<https://code.claude.com/docs/en/sandboxing>) and is being tested.

Permission prompts rely on **you** reading carefully. A **sandbox** is a second protection that doesn't: it's a set of limits your computer puts on the commands Claude Code runs. It's off until you turn it on.

**a. Windows only: install two small tools first.** At your terminal's normal line (leave Claude Code with `/exit`), type this, then start `claude` again:

```bash
sudo apt-get install bubblewrap socat
```

On a Mac there is nothing to install.

**b. Turn it on.** In Claude Code, type:

```text
/sandbox
```

A panel opens with three choices. Pick the middle one:

| Choice | What it means |
|---|---|
| Sandbox commands, with auto-allow | Commands run inside the fence **without asking you**. Not in this lesson. |
| **Sandbox commands, with regular permissions** | Commands run inside the fence, and Claude Code still asks as before. **Pick this one.** |
| No sandbox | The fence is off. |

![The /sandbox panel with the arrow on Sandbox commands, with regular permissions](shots/s07-sandbox-menu.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

It should confirm with `✓ Sandbox enabled with regular bash permissions.`

**c. What the fence does.** With it on, a command that Claude Code runs:

- can **write** only inside the folder you started in (and a temporary folder). Writing anywhere else on your laptop fails.
- can't reach a **website** you haven't allowed. In manual mode you get a question titled **Network request outside of sandbox**; **Yes** allows that site for this session.

**We tried it.** With the sandbox on, we asked Claude Code to run `touch ~/sandbox-test.txt`, which makes an empty file in the home folder, outside `my-first-project`. The fence stopped it, and no file was made. Then Claude Code asked to run the same command again **outside** the fence. That second prompt has the word `unsandboxed` in its title. **When you see `unsandboxed`, choose No** unless you're sure the command should reach outside your folder.

![The sandbox blocked a command that wrote outside the folder. Claude Code then asks to run it again, and the prompt is labelled unsandboxed](shots/s07-sandbox-blocked.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**d. What it doesn't do.** Anthropic's own page says the sandbox "isn't a security boundary": it limits accidents, and it doesn't make Claude Code safe to leave alone. It also covers only commands. When Claude Code creates or edits a file itself, the permission prompt is still your check. Keep reading every prompt.

**e. Turn it off again for part 2.** Type `/sandbox` and choose **No sandbox**. Git keeps some of its settings in files the fence protects, so the git steps in part 2 are written, and were tested, with the sandbox off. Your choice is remembered for this folder only. Later lessons say when to turn it on.

In our run, the first press of the down arrow did nothing; we pressed it again. Check the arrow `❯` is on **No sandbox** before you press Enter. It should confirm with `○ Sandbox disabled`.

![The /sandbox panel with the arrow moved down to No sandbox](shots/s07-sandbox-off.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

## Part 2: Git and GitHub

You need part 1 done: Claude Code installed and signed in, and your practice folder `my-first-project` with `hello.md` and `CLAUDE.md` in it.

Open VS Code on that folder (**File > Open Recent**). **"Your terminal"** means the Terminal panel inside VS Code: in the menu, **Terminal > New Terminal**. On Windows, check first that the bottom left corner of the window says **WSL: Ubuntu** (step 3f); the line in your terminal then ends in `$`. Nothing in part 2 goes in PowerShell.

### What git and GitHub are

**Git** saves **snapshots** of the files in a folder. Each snapshot is called a **commit**: a picture of what all your files looked like at that moment, with a short message saying what changed and why. The list of commits is your project's **history**, and you can always go back to an earlier one.

A folder that git looks after is a **repository**, or **repo** for short.

A **branch** is a safe draft. You make a branch, try a change on it, and your main version (the branch called `main`) stays exactly as it was. If you like the draft, you bring it into `main`. If you don't, you throw the draft away and nothing is lost.

**GitHub** (github.com) is a website that keeps an online copy of your repo. It's your backup, and the place where others can see your work if you let them. Your repos this term are **private**, in the class's organization on GitHub: only you and your instructor can see them. Your business ideas stay yours.

A **pull request** (PR) is how a change on a branch asks to join `main` on GitHub. It means "review before it becomes official": you, or a teammate, read exactly what changed, then click a button to **merge** it.

### Why this matters with AI

Claude Code changes real files on your laptop. Usually that's what you want. Sometimes it changes something you didn't expect, or a good idea turns out badly. Git is your **undo button**: commit before you ask for a big change, and you can always get back to that snapshot.

| Word | Plain meaning |
|---|---|
| repository (repo) | a folder whose history git keeps |
| commit | a saved snapshot, with a message |
| history | the list of snapshots, newest first |
| branch | a safe draft; `main` is the official version |
| push | send your new commits up to GitHub |
| pull | bring new commits down from GitHub |
| pull request (PR) | a request to bring a branch into `main`, reviewed first |
| merge | bring the branch's changes into `main` |

### How you'll work in part 2

You don't need to memorise git commands. You ask Claude Code in plain English, and it runs the commands for you. Only setting up (steps 9 to 11) is typed by you. Type those at your terminal's normal line, not inside Claude Code: leave Claude Code first with `/exit`, or open a second terminal with the **+** at the top right of the terminal panel. For each step, this README shows:

1. **The prompt** to type into Claude Code.
2. **What Claude Code will probably do:** the commands it's likely to run, and the permission prompts it may show. Its exact words and order may differ; the commands should be similar.
3. **What to check** afterwards.

Claude Code runs read-only git commands, such as `git status`, `git log` and `git diff`, without asking. Commands that change something, such as `git add`, `git commit`, `git push`, `git restore` and `git revert`, will show a permission prompt. Read each one before you say Yes. Use **manual mode** (`Shift + Tab` until the bottom line says `manual mode on`) so you see every step.

### 8. Create a GitHub account and keep your email private

**Do this step at home, before the session that covers part 2.** Your instructor has to invite you to the class's space on GitHub (part d), and that takes a day or so.

> **Being tested:** These steps need a real GitHub account and are being tested. If something looks different, tell your instructor.

**a. Sign up.** In your web browser, go to <https://github.com/signup> and follow the prompts. Pick a username you're happy for an employer to see. GitHub asks you to verify your email address; do it, because some basic GitHub tasks don't work without it.

**b. Keep your email private.** Every commit records a name and an email. If you push commits with your personal email, that email becomes visible to anyone who can see the repo. GitHub gives you a private stand-in address instead. On github.com:

1. Click your profile picture (upper right), then **Settings**.
2. In the "Access" section of the sidebar, click **Emails**.
3. Tick **Keep my email addresses private**.
4. Also tick **Block command line pushes that expose my email**.

Near the "Keep my email addresses private" setting, GitHub shows your private address. It looks like `12345678+yourusername@users.noreply.github.com` (a number, a plus sign, your username). Copy it; you need it in step 9. (Exactly where GitHub shows it is being tested.) If you can't find it, look on the same **Emails** page for text ending in `users.noreply.github.com` and copy all of it exactly, including the number. Still can't find it? Ask in office hours.

**c. Send your instructor your GitHub username.** Your course site says where. Send the username exactly as GitHub shows it, not your email address.

**d. Join the class organization.** An **organization** is a shared space on GitHub. Your instructor owns this semester's, called `uvu-mgmt4940r-s27`, so they can open every repo in it without an invitation, and you can't see your classmates' repos. Once your instructor has invited your username, open <https://github.com/uvu-mgmt4940r-s27> while signed in to GitHub and click **Join** on the invitation banner (or use the link in GitHub's invitation email). No invitation yet? Check your instructor has your username. (How the invitation looks is being tested.)

**Optional:** students can apply for the free GitHub Student Developer Pack at <https://github.com/settings/education/benefits>. You don't need it for this course.

### 9. Check git, and tell it who you are

In your terminal (the Terminal panel in VS Code), type:

```bash
git --version
```

> **Being tested, Mac:** On any Mac (Apple chip or Intel) without Apple's developer tools, the first `git --version` may open a window asking to install the "command line developer tools". Click Install, wait for it to finish, then type `git --version` again.

You should see a version number. In our test:

```text
git version 2.43.0
```

Any version is fine. If instead, on Windows, your terminal says git is not found (in our test: `git: command not found`), install it, then try `git --version` again:

```bash
sudo apt update && sudo apt install -y git
```

It asks for your Ubuntu password from step 3. Typing it shows nothing; that's normal.

**Tell git who you are.** Git puts a name and an email address in every snapshot. If you skip this, git on Windows (WSL) refuses to save one, and git on a Mac guesses both from your computer (on our Apple chip Mac it used the account's full name and an address made from the Mac username and the computer's name) and saves that in every commit. In your terminal, type these two lines. Use your own name, and the private `noreply` address you copied in step 8:

```bash
git config --global user.name "Your Name"
git config --global user.email "12345678+yourusername@users.noreply.github.com"
```

They print nothing. To check, type:

```bash
git config --global user.email
```

It should print your `noreply` address.

### 10. Install the GitHub CLI (`gh`)

`gh` is GitHub's own command-line tool. Claude Code uses it to create your GitHub repo and open pull requests, and you use it to sign in to GitHub from your terminal.

#### On a Mac: first, check your chip

Click the Apple menu, then **About This Mac**.

- If it shows **Chip** followed by a name such as `Apple M1`, your Mac has an **Apple chip**. Follow "On a Mac with an Apple chip" below.
- If it shows **Processor** followed by an **Intel** name, it's an **Intel Mac**. Skip Homebrew and follow "On an Intel Mac" below.

(Apple's own page explains this: <https://support.apple.com/en-us/116943>.)

#### On a Mac with an Apple chip: with Homebrew

> **Being tested:** These steps are being tested on a real Mac laptop. If something looks different, tell your instructor.

**Homebrew** is a free installer for Mac tools. It supports macOS 15 (Sequoia) and later, on Macs with Apple chips.

You need an **administrator** account on the Mac. The installer uses `sudo` (a command that asks for administrator rights), so it asks for your Mac login password, and it stops if your account isn't an administrator. If it's a work or school Mac where you aren't an administrator, ask in office hours.

**a. Install Homebrew.** If you already use Homebrew, skip to step c. Otherwise, in your terminal, paste this line exactly (from <https://brew.sh>) and press Enter:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

- It explains what it will do, then pauses. Press **Return** to continue.
- It asks for your Mac login password. Typing it shows nothing; that's normal.
- It can take several minutes.

**b. Run the "Next steps" lines.** At the end, the installer prints **Next steps** with one or more lines to run. Copy and run **exactly the lines it prints**, in your terminal.

Then open a fresh terminal (**Terminal > New Terminal**) and check:

```bash
brew --version
```

It should print `Homebrew` followed by a version number (on our Mac: `Homebrew 7.0.21`). Still `command not found`? Quit VS Code completely (`Cmd + Q`), open it again and try once more in a new terminal. If it's still missing, come to office hours.

**c. Install `gh`.** In your terminal, type:

```bash
brew install gh
```

#### On an Intel Mac: GitHub's installer

> **Being tested:** These Intel Mac steps are being tested. If something looks different, tell your instructor.

Homebrew's installer only works on Macs with Apple chips, so on an Intel Mac you install `gh` with GitHub's own installer instead.

**a. Download it.** In your web browser, open GitHub's official release page for `gh`: <https://github.com/cli/cli/releases/latest>. Scroll down to **Assets** and click the file whose name ends in `_macOS_universal.pkg`. When we checked (release 2.102.0) it was called `gh_2.102.0_macOS_universal.pkg`; your number may be higher.

**b. Open it.** In **Finder**, open your **Downloads** folder and double-click the file. macOS will probably block it, because GitHub doesn't sign this installer at the moment. GitHub's install page (<https://github.com/cli/cli/blob/trunk/docs/install_macos.md>) says: "As of May 29th, Mac OS installer .pkg are unsigned with efforts prioritized in cli/cli#9139 to support signing them." Close the warning, but don't delete the file.

**c. Allow it, this once.** Click the Apple menu, then **System Settings**, then **Privacy & Security** in the sidebar. Scroll down to **Security** and click **Open Anyway** (Apple says the button is there for about an hour after you tried to open the file). Enter your Mac login password if asked. The installer opens; follow its steps to the end.

This is the one exception in this course. It's safe here because the file comes from GitHub's own release page, and GitHub's own docs say it isn't signed. Apple warns that overriding security settings "is the most common way that a Mac gets infected with malware", so **never** click Open Anyway for other downloads, for files from emails or chat messages, or for websites you don't know.

**d. Check it.** Open a fresh terminal in VS Code (**Terminal > New Terminal**) and do "Check it worked" below. If `gh` isn't found, quit VS Code completely (`Cmd + Q`) and open it again first.

#### On Windows: in your terminal in VS Code

On Windows you install `gh` inside Ubuntu (WSL), with GitHub's official steps. Type it in your terminal in VS Code, with **WSL: Ubuntu** showing in the bottom left corner, never in PowerShell.

**a. Install `gh`.** In your terminal, paste this whole block (`Ctrl + V`) and press Enter. It comes from GitHub's install page, <https://github.com/cli/cli/blob/trunk/docs/install_linux.md>:

```bash
(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
	&& sudo mkdir -p -m 755 /etc/apt/keyrings \
	&& out=$(mktemp) && wget -nv -O$out https://cli.github.com/packages/githubcli-archive-keyring.gpg \
	&& cat $out | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
	&& sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
	&& sudo mkdir -p -m 755 /etc/apt/sources.list.d \
	&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
	&& sudo apt update \
	&& sudo apt install gh -y
```

It asks for your Ubuntu password. Lots of text scrolls past; near the end, look for a line like `Setting up gh (2.102.0) ...` (your number may be higher).

If the paste stops partway (for example after the password, or with an error), paste the whole block again. If that still fails, paste it one line at a time.

#### Check it worked (Mac and Windows)

In your terminal, type:

```bash
gh --version
```

You should see two lines like these. Your numbers will probably be higher; any version is fine:

```text
gh version 2.102.0 (2026-09-30)
https://github.com/cli/cli/releases/tag/v2.102.0
```

![VS Code's terminal after git --version and gh --version](shots/s09-versions.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

### 11. Sign in to GitHub with `gh`

> **Being tested:** Signing in needs a real GitHub account, so the browser sign-in is being tested. The questions below were checked on Windows (WSL) with `gh` 2.102.0. If something looks different, tell your instructor.

In your terminal, type:

```bash
gh auth login
```

It asks a few questions. Use the arrow keys and Enter, and choose:

| It asks about | Choose |
|---|---|
| where you use GitHub | **GitHub.com** |
| your preferred protocol for Git operations | **HTTPS** |
| whether to authenticate Git with your GitHub credentials | **Y** (yes) |
| how to authenticate | **Login with a web browser** |

(If `gh` has been set up before, it may skip the question about authenticating Git.)

Then it shows a **one-time code** and asks you to press Enter to open github.com in your browser. Press Enter, sign in to GitHub in the browser if asked, type the code, and approve.

- **On Windows (WSL):** the browser may not open by itself (it did not on our Ubuntu 26.04 test). `gh` copies the code to your Windows clipboard and may print `! Failed opening a web browser at https://github.com/login/device`. If no browser opens, that's fine: go to <https://github.com/login/device> in your normal Windows browser and paste (or type) the code there.
- **On Windows (WSL), being tested:** `gh` may say it saved your sign-in in a plain-text file, because Ubuntu here has no credential store. That's expected here; carry on.
- Never create, copy or paste a "personal access token" for this course. The browser sign-in is all you need.

**Check who you're signed in as.** In your terminal, type:

```bash
gh auth status
```

It should show that you're logged in to github.com, with **your** GitHub username, in a line like `✓ Logged in to github.com account yourusername`. (The rest of that line after a browser sign-in is being tested.) If you're not signed in, you'll see:

```text
You are not logged into any GitHub hosts. To log in, run: gh auth login
```

If it shows someone else's username (for example on a shared laptop), type `gh auth logout`. Before signing in again, sign out of github.com in your browser (or use a private window), then sign in there with your own account. Then type `gh auth login` again.

### 12. Make `my-first-project` a git repository

> **Tested on a Mac:** we ran this step through Claude Code's prompts on a Mac with Claude Code 2.1.358 on 25 December 2026. The prompts were also checked on Windows (WSL). The git output below is from an earlier test.

**a. Start Claude Code in your folder.** VS Code should have `my-first-project` open: the top of the Explorer says `MY-FIRST-PROJECT` (if not, **File > Open Recent**). Open a terminal (**Terminal > New Terminal**) and type:

```bash
claude
```

Check the bottom line, and press `Shift + Tab` until it says `manual mode on`.

**b. The prompt.** Type this into Claude Code and press Enter:

```text
Make this folder a git repository with the branch name main. Then save a first snapshot (a commit) of all the files, with the message "First snapshot". Explain each command before you run it.
```

**What Claude Code will probably do:**

- run `git init -b main`, or `git init` followed by `git branch -M main` (both give you a branch called `main`)
- run `git add` to choose the files for the snapshot, then `git commit -m "First snapshot"`

Each of these shows a permission prompt. Read it: the command should start with `git`, and it should stay in your `my-first-project` folder. Choose **Yes**.

Claude Code may also add a line like `Co-Authored-By: Claude ...` to each commit message. That's normal: it records that Claude helped.

For git commands, always pick plain **Yes**. Never pick "Yes, and don't ask again" or "Yes, and switch to auto mode" for git, so you see every push. (Claude Code's permissions page, <https://code.claude.com/docs/en/permissions>, lists these options; "don't ask again" for a command is saved for this repo for good.)

In our run it also asked to run `git config user.name; git config user.email`, to check that git knows who you are (you set that in step 9). That's fine to approve.

![Claude Code explains git init -b main, then asks Do you want to proceed? with plain Yes selected](shots/s12-init.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

![The permission prompt for the first commit, with the Co-Authored-By line in the message](shots/s12-commit.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

Why `main`: on many computers plain `git init` names the first branch `master` and prints a long `hint:` about branch names (Apple's git on a Mac already uses `main`). GitHub calls its main branch `main`, so you want `main` from the start.

**c. What to check.** Ask Claude Code:

```text
Show me the git history and the current branch.
```

It will probably run `git log` (maybe `git log --oneline`) and `git branch --show-current`, and may describe the history in its own words instead of showing the raw lines. You should see one commit in the history: a code, then your message. The code is different for everyone. In our test, a first commit looked like this:

```text
74659dd Add README
```

(From our test; yours says `First snapshot`.)

and the branch:

```text
main
```

![Claude Code describes the history: the branch is main and there is one snapshot, First snapshot](shots/s12-history.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**d. A second snapshot.** Ask:

```text
Add a fourth tip to hello.md, then commit it with a short message that says what changed.
```

Approve the edit and the commit. Then ask "Show me the git history" again. Now there are two lines, newest first. That list is your history: two snapshots you can always go back to.

![The prompt for the second commit. Choice 2 is Yes, and don't ask again: pick plain Yes instead](shots/s12-second.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**Good habit:** before you ask Claude Code for a big change, ask it to commit first. Then your undo button is ready.

### 13. Put it on GitHub, as a private repo in the class organization

> **Tested on a Mac, from the instructor's account:** we ran this step through Claude Code's prompts, against real GitHub, on a Mac with Claude Code 2.1.358 on 25 December 2026. The screenshots show the instructor's username, `vasuchettyphd`, where yours shows your own. Creating the repo from a student's account is being tested.

Your repo goes in the class organization (step 8d), not under your own username. Its name ends with your GitHub username, so every student's repo has a different name. Below, put your own username where it says `yourusername`.

**a. The prompt.** In Claude Code, type:

```text
Use gh to create a new PRIVATE GitHub repository called uvu-mgmt4940r-s27/my-first-project-yourusername from this folder, with the remote named origin, and push the main branch. It must be private, and it must be in the uvu-mgmt4940r-s27 organization.
```

**What Claude Code will probably do:** run a command like this one, and show you a permission prompt for it:

```bash
gh repo create uvu-mgmt4940r-s27/my-first-project-yourusername --private --source=. --remote=origin --push
```

In our run it first asked to run `gh auth status`, which only checks that you're signed in. That's fine to approve.

![The permission prompt: gh repo create uvu-mgmt4940r-s27/my-first-project-vasuchettyphd --private --source=. --remote=origin --push](shots/s13-create.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

In our run the command began with two read-only checks, `git remote -v` and `git status`, joined to `gh repo create` with `&&`. Read the whole line.

**Before you say Yes, look for two things** in the command: `--private`, and `uvu-mgmt4940r-s27/` in front of the repo's name. If you see `--public`, or no `--private`, choose **No** and tell it: "It must be private." If `uvu-mgmt4940r-s27/` is missing, choose **No** and tell it: "Create it in the uvu-mgmt4940r-s27 organization." The first check keeps your work from going public by mistake. The second is how your instructor sees it.

When it finishes, Claude Code should show the new repo's address, like `https://github.com/uvu-mgmt4940r-s27/my-first-project-yourusername`.

![Claude Code reports the new repo's address and that GitHub confirms it is private](shots/s13-done.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**b. What to check.** Open that address in your browser. You should see your files (`hello.md`, `CLAUDE.md`), a **Private** label next to the repo's name, and `uvu-mgmt4940r-s27` in front of the name at the top of the page. If it isn't private, fix it now: see "The repo is public" in the troubleshooting table.

![The repo's page on GitHub: uvu-mgmt4940r-s27 in front of the name, a Private label next to it, and the files](shots/s13-repo.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

### 14. Change something through a pull request

> **Tested on a Mac:** we ran this step through Claude Code's prompts, against real GitHub, on a Mac with Claude Code 2.1.358 on 25 December 2026. The GitHub pages are from the same run, but we merged from the command line, so clicking **Merge pull request**, **Confirm merge** and **Delete branch** is still being tested.

This is the loop you'll use all term: **branch, change, push, pull request, merge, pull.**

**a. Make a change on a branch, and open a PR.** In Claude Code, type:

```text
Make a new branch called add-goals. On it, create goals.md with three goals I have for this course, commit it, push the branch to GitHub, and open a pull request with a clear title and a short description of what changed and why.
```

**What Claude Code will probably do:**

- `git switch -c add-goals` (makes the branch and moves onto it; in our test, with a branch called `feature-intro`, it printed `Switched to a new branch 'feature-intro'`)
- create `goals.md` (an edit prompt), then `git add` and `git commit`
- `git push -u origin add-goals` (sends the branch to GitHub)
- `gh pr create --title "..." --body "..."` (opens the pull request)

![The prompt for git switch -c add-goals](shots/s14-branch.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

![The prompt for gh pr create, with the title and description of the pull request](shots/s14-pr.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

It may ask you what your three goals are; tell it. When `gh pr create` works, it prints the pull request's address. Copy it: you hand it in.

![Claude Code reports that the pull request is open and prints its address](shots/s14-done.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**b. Review and merge on GitHub.** Open the PR's address in your browser.

1. Read the title and description. Click **Files changed** to see exactly what's different. This is the "review before it becomes official" part.

   ![The pull request's page on GitHub: the title, an Open label, and the description under What changed and Why](shots/s14-prpage.png)

   *From our run on a Mac, 25 December 2026. Yours will have different words and names.*

   ![The Files changed tab: goals.md with every new line in green](shots/s14-files.png)

   *From our run on a Mac, 25 December 2026. Yours will have different words and names.*

2. Go back to the **Conversation** tab. At the bottom of it, click **Merge pull request**, then **Confirm merge**. (Depending on the repo's settings the button may say "Squash and merge" instead; that's fine too.)
3. GitHub offers **Delete branch**. You can click it: the draft's work is now in `main`.

![Near the bottom of the Conversation tab: No conflicts with base branch, and the green Merge pull request button](shots/s14-merge.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

![After merging: a purple Merged label, the message Pull request successfully merged and closed, and a Delete branch button](shots/s14-merged.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**c. Pull the merged result back to your laptop.** The merge happened on GitHub, so your laptop doesn't have it yet. In Claude Code, type:

```text
Switch back to main and pull the latest changes from GitHub.
```

It will probably run `git switch main` then `git pull`. Then check: ask "Is goals.md in this folder, and what does the history look like now?". `goals.md` should be there, on `main`.

![Claude Code reports that you are back on main and that goals.md is now part of main](shots/s14-pull.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**Rule of thumb: pull after you merge.** If you forget and commit on `main`, GitHub will refuse your next push with `rejected ... (fetch first)`. The fix is this prompt:

```text
Pull the latest changes from GitHub as a merge (git pull --no-rebase --no-edit), then push again. Don't reset or force-push.
```

In our test (against a stand-in for GitHub), `git pull --no-rebase --no-edit` printed `Merge made by the 'ort' strategy.` and the push that followed worked.

### 15. Undo safely

Two kinds of undo, and Claude Code should use exactly these:

| You want to | Ask for | What it does |
|---|---|---|
| throw away a change you haven't committed yet | `git restore` | puts the file back to the last snapshot. **That change is gone for good.** |
| undo a change you already committed (and maybe pushed) | `git revert` | makes a new commit that does the opposite. History keeps both, so nothing is lost. |

**Never let it use `git reset --hard` or `git push --force` on work you've pushed.** Those can delete history. If a permission prompt shows either one, choose **No** and ask for `git revert` instead.

**a. Discard an uncommitted change.** In Claude Code, type:

```text
Add a line saying "Oops, a mistake" to the end of hello.md. Don't commit it.
```

Approve the edit. Then ask "What does git status say?". It should say `hello.md` is modified. In our test, `git status` looked like this:

```text
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   hello.md

no changes added to commit (use "git add" and/or "git commit -a")
```

(Your repo is on GitHub by now, so your `git status` also shows a line such as `Your branch is up to date with 'origin/main'.` after the first line, here and in the next listing.)

(Yours says `hello.md`.) Now type:

```text
Throw away my uncommitted change to hello.md with git restore.
```

It will probably run `git restore hello.md`. Check the command names `hello.md` only; if you see `.` or `git clean`, choose **No**. Otherwise approve it. `git restore` asks no question and has no undo, so only use it on changes you really don't want. Ask "What does git status say?" again. In our test:

```text
On branch main
nothing to commit, working tree clean
```

In our run Claude Code put the checks and the restore into one command, joined with `&&`. Read the whole line: the only thing that changes a file should be `git restore hello.md`.

![The permission prompt for git restore hello.md. Choice 2 is Yes, and don't ask again: pick plain Yes](shots/s15-restore.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

![Claude Code reports git status before the restore (modified: hello.md) and after it (nothing to commit, working tree clean)](shots/s15-clean.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**b. Revert a commit.**

> **Tested on a Mac:** we ran this step through Claude Code's prompts, against real GitHub, on a Mac with Claude Code 2.1.358 on 25 December 2026.

First make a small commit to undo. In Claude Code, type:

```text
Add a line saying "This line will be undone" to hello.md, commit it, and push main to GitHub.
```

Approve the edit, the commit and the push. Now undo it:

```text
Undo my last commit with git revert, so the history keeps a record. Don't use reset. Then push main to GitHub.
```

It will probably run `git revert HEAD --no-edit` (or `git revert --no-commit HEAD` followed by a `git commit`), then `git push`. In our test, a revert printed:

```text
[main 9fe6f0b] Revert "Add intro line"
 Date: Mon Oct 12 13:17:27 2026 +0000
 1 file changed, 1 deletion(-)
```

![The permission prompt for git revert, followed by a commit](shots/s15-revert.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

**What to check:** ask "Show me the git history". The newest line starts with `Revert "`, and the commit it undid is still listed below it. In our test:

```text
9fe6f0b Revert "Add intro line"
2be7a5d Add intro line
74659dd Add README
```

![Claude Code shows the history as a table: the newest line starts with Revert, and the commit it undid is below it](shots/s15-history.png)

*From our run on a Mac, 25 December 2026. Yours will have different words and names.*

The line is gone from `hello.md`, and the history shows both what you did and that you undid it.

### 16. Your instructor can already see it

There is nothing to do here. Your repo is in the class organization, so your instructor can open it without an invitation. Don't add collaborators, and don't change the repo to public.

## Check it worked

You're done when:

- VS Code opens `my-first-project` and its Explorer shows `hello.md` and `CLAUDE.md`. On Windows, the bottom left corner says **WSL: Ubuntu**.
- `claude --version` in your terminal prints a version number followed by `(Claude Code)`.
- Typing `claude` in your terminal, with `my-first-project` open, starts a session signed in with your class account.
- `CLAUDE.md` has your three preferences.
- `gh auth status` in your terminal shows you're signed in with your own GitHub username. Type `/exit` to leave Claude Code first (or open a second terminal).
- Your repo `https://github.com/uvu-mgmt4940r-s27/my-first-project-yourusername` exists, in the class organization, and is marked **Private**.
- Your `add-goals` pull request's page on GitHub shows it was merged. (The exact label is being tested.)
- `goals.md` is in `my-first-project` on your laptop, on the `main` branch.
- The history (ask Claude Code "Show me the git history") includes a line starting with `Revert "`.

The [assignment](assignment.md) has two parts, one for each part of this lesson. Next lesson, [The agentic AI workflow](../03-agentic-workflow/), you see the plan, build, review loop you'll use all term. In lesson 4 you'll make a new private repo for your project the same way (step 13), in the same organization. `my-first-project` stays as your practice repo.

## Troubleshooting

| What you see | What to do |
|---|---|
| `zsh: command not found: claude` (Mac) or `bash: claude: command not found` (Windows) after installing | First try a new terminal (the bin icon, then **Terminal > New Terminal**) and run `claude --version` again. If it's still missing, run the fix in step 4c. Still missing? Quit VS Code completely, open it again and try once more. |
| `bash: claude: command not found` on a Mac | Your Mac uses Bash instead of zsh. Use the Mac fix from step 4c, but with `~/.bash_profile` instead of `~/.zshrc`. |
| (being tested) Windows: the bottom left corner doesn't say **WSL: Ubuntu**, or your terminal line starts with `PS` | This VS Code window is in plain Windows. Press `F1`, run `WSL: Connect to WSL`, then open `my-first-project` again from **File > Open Recent**. |
| `Invoke-WebRequest : A parameter cannot be found that matches parameter name 'fsSL'.` (or another red error) after pasting the install line on Windows, and the line starts with `PS C:\` | Same cause as the row above: you're in PowerShell, not Ubuntu. Connect VS Code to WSL first. PowerShell is only for `wsl --install` and the WSL fixes below. |
| `mkdir` says something like `File exists` (or the folder is already there from an earlier try) | That's fine, the folder exists. Open it: **File > Open Folder...** on a Mac, or `code -r ~/my-first-project` in your terminal on Windows. |
| `wsl --install` fails, or mentions virtualization | Virtualization is turned off in your laptop's settings (BIOS or UEFI). See Microsoft's guide at <https://learn.microsoft.com/en-us/windows/wsl/troubleshooting> and come to office hours; we'll do it together. |
| `wsl --install` seems stuck at 0.0% | Close that PowerShell window, open a new one as administrator, and run `wsl --install --web-download -d Ubuntu` (from Microsoft's install page, <https://learn.microsoft.com/en-us/windows/wsl/install>). |
| `cannot execute binary file: Exec format error` when you install or run `claude` on Windows, or `WSL: Connect to WSL` says it needs WSL 2 | You're on WSL 1. In **PowerShell**, run `wsl -l -v` to see your Ubuntu's name (for example `Ubuntu`) and its VERSION. Then run `wsl --set-version Ubuntu 2`, using the name you saw. Connect VS Code to WSL again and try once more. If `wsl --set-version` fails, see the virtualization row above. |
| `curl: command not found` on Windows | In your terminal run `sudo apt update && sudo apt install -y curl`, type your Ubuntu password (it shows nothing), then run the install line again. |
| The browser doesn't open when you sign in (Windows) | Press `c` in the terminal to copy the sign-in link, paste it into your browser, and sign in there. |
| You signed in, but the terminal never says `Login successful` | The browser should show a code. Copy it and paste it at `Paste code here if prompted >` in the terminal, then press Enter. If pasting does nothing, try right-click to paste. |
| A message about your plan, or the sign-in won't accept your account | Claude Code needs a paid plan; the free plan has no Claude Code. You are probably signed in with a personal free account. Accept the team invitation sent to your UVU email (step 1), then type `/login` in Claude Code and choose the class's Team account. |
| (being tested) A Mac window asks to install "command line developer tools" (on any Mac, for example on your first `git --version`) | Click Install, wait for it to finish, then run the command again. |
| Typing your password shows nothing | That's normal in the terminal. Type it carefully and press Enter. |
| You never see a permission prompt | You're probably in auto or accept edits mode. Look at the bottom line and press `Shift + Tab` until it says `manual mode on`, then ask again. |
| `Author identity unknown` and `*** Please tell me who you are.` | Git doesn't know your name and email yet. Do "Tell git who you are" in step 9, then ask Claude Code to commit again. |
| On a Mac, a commit says `Your name and email address were configured automatically` | Git guessed who you are, and that commit carries the guess. Do "Tell git who you are" in step 9 before you commit anything else. If you haven't pushed yet, ask Claude Code: "Fix the author of my last commit with `git commit --amend --reset-author --no-edit`." |
| `fatal: not a git repository (or any of the parent directories): .git` | You're not inside a repo. Open `my-first-project` in VS Code (**File > Open Recent**), start `claude` in a new terminal there, and do step 12 if you haven't. |
| The branch is called `master`, not `main` (for example `git switch main` says `fatal: invalid reference: main`) | Ask Claude Code: "Rename this branch to main with `git branch -M main`." Do this before you push to GitHub. |
| `fatal: No configured push destination.` | This folder isn't connected to GitHub yet. Do step 13. |
| `! [rejected]        main -> main (fetch first)` with `Updates were rejected because the remote contains work that you do not have locally` | GitHub has commits your laptop doesn't, usually because you merged a PR. Ask Claude Code: "Pull the latest changes from GitHub as a merge (git pull --no-rebase --no-edit), then push again. Don't reset or force-push." Say **No** to any prompt that contains `--force` or `reset --hard`. |
| `Need to specify how to reconcile divergent branches` | Same cause and same fix. Ask Claude Code: "Pull the latest changes from GitHub as a merge (git pull --no-rebase --no-edit), then push again. Don't reset or force-push." |
| The repo is public | (being tested) On github.com, open the repo, then **Settings**. In the **Danger Zone** at the bottom, click **Change visibility**, choose private, and follow the confirmation steps until you click **Make this repository private**. |
| `gh auth status` shows the wrong username | (being tested) Type `gh auth logout` and answer the questions it asks (which account, and to confirm). Before signing in again, sign out of github.com in your browser (or use a private window), then sign in there with your own account. Then type `gh auth login`. |
| `You are not logged into any GitHub hosts. To log in, run: gh auth login` | Do step 11. |
| A push is refused with a message about exposing your private email | (being tested) Your commits use your personal email. Do step 8b and "Tell git who you are" in step 9 with your `noreply` address, then ask Claude Code: "Change the author email on my commits that are not on GitHub yet to my noreply address, without losing any files. Don't force-push and don't use reset --hard." Say **No** to any prompt that contains `--force` or `reset --hard`. If you're unsure, stop and ask in office hours. |
| `! Failed opening a web browser at https://github.com/login/device` during `gh auth login` (WSL) | Expected in WSL. The code is already on your clipboard. Open <https://github.com/login/device> in your Windows browser and paste the code. |
| `gh repo create` says `Name already exists on this account` (for example after a first try that failed) | The repo was already made on GitHub. First open `https://github.com/uvu-mgmt4940r-s27/my-first-project-yourusername` in your browser and check it says **Private** (if not, see "The repo is public"). Then ask Claude Code: "Connect this folder to my existing private GitHub repository uvu-mgmt4940r-s27/my-first-project-yourusername as origin and push main, instead of creating a new one. Don't force-push." Say **No** to any prompt that contains `--force`. Or choose a new name. |
| (being tested) `gh repo create` says you can't create a repository in `uvu-mgmt4940r-s27` | You haven't joined the organization yet, or `gh` signed in before you joined. Accept the invitation at <https://github.com/uvu-mgmt4940r-s27> (step 8d), then in your terminal type `gh auth refresh` and try again. Still refused? Tell your instructor. |
| The repo was made under your own username, not in the organization | (being tested) On github.com, open the repo, then **Settings**. In the **Danger Zone**, click **Transfer**, choose `uvu-mgmt4940r-s27` as the new owner, and name it `my-first-project-yourusername`. Then ask Claude Code: "Point origin at uvu-mgmt4940r-s27/my-first-project-yourusername." |
| `gh: command not found` (or `brew: command not found` on a Mac) | Apple-chip Mac: run the "Next steps" lines the Homebrew installer printed (step 10b), open a new terminal, then `brew --version`; still not found? Quit VS Code, open it again and try once more, then come to office hours. Intel Mac: quit VS Code and open it again; still not found? Come to office hours. Windows: make sure the corner says **WSL: Ubuntu** and your terminal line doesn't start with `PS`, then redo step 10. |
| (being tested) A Mac warning says the `gh` installer can't be opened (Intel Mac) | Expected: GitHub doesn't sign it. Do step 10 "On an Intel Mac", part c (**Open Anyway** in **Privacy & Security**). Only for this file from GitHub's release page. |
| (being tested) `CONFLICT` or `Automatic merge failed` | Ask Claude Code to explain the conflict and show both versions before changing anything. Don't reset. If you're unsure, stop and ask in office hours. |
| Claude Code wants to run `git reset --hard` or `git push --force` | Choose **No**. Ask it to undo with `git revert` instead (step 15). |
| You merged on GitHub but `goals.md` isn't on your laptop | You haven't pulled. Ask Claude Code: "Switch to main and pull the latest changes from GitHub." |
