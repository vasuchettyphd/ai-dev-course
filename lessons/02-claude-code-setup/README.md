# Lesson 2: Setting up Claude Code

**Goal:** install Claude Code on your own laptop, run your first session, approve (or refuse) its requests with confidence, and give it a CLAUDE.md file with your own preferences.

**Why it matters for your venture:** An AI agent can change files on your laptop. Knowing what you are approving is the difference between a tool you control and one you hope behaves.

**Read before class** (about 16 minutes in all):

- [Terminal guide for new users](https://code.claude.com/docs/en/terminal-guide), Anthropic, about 10 minutes (skip the troubleshooting section).
- [Living dangerously with Claude](https://simonwillison.net/2025/Oct/22/living-dangerously-with-claude/), Simon Willison, about 6 minutes (a few technical terms; read for the main idea).

**Time:** plan for about 90 minutes, plus a restart on Windows; your first install may take longer. **Cost:** nothing: your instructor provides your Claude seat (see step 1).

**Tested with:** Install and first screens tested with Claude Code 2.1.296 on Ubuntu Linux (in a container), 10 October 2026. Steps 3e-6 tested in Ubuntu on WSL 2 (Windows) with Claude Code 2.1.312, 29 October 2026, on a Max plan, except finishing sign-in (4d). The Mac steps, the Windows steps that turn on WSL (3a-3d), sign-in, and anything that may differ on a class Team seat (the starting mode, the `/usage` screen) are being tested on real laptops. On 23 December 2026, on an Apple chip Mac (macOS 27.2) with Claude Code 2.1.357 already installed, we confirmed where it lives (`~/.local/bin/claude`), the `claude --version` output and where Terminal is; the Mac install itself and the sign-in screens are still being tested. On the same Mac and day we captured Claude Code 2.1.357's first screens in an empty folder: the trust question, `auto mode on` changing to `manual mode on` with one `Shift + Tab`, and the question before creating a file, with its three choices (step 4i). That Mac was already signed in, and not on a class Team seat.

## Before you start

You need:

- A laptop with **macOS 15 (Sequoia) or later**, or **Windows 10 version 2004 (build 19041) or later**, or **Windows 11**. To check: on a Mac, Apple menu > About This Mac; on Windows, press `Win + R`, type `winver` and press Enter.
- At least **4 GB of memory (RAM)** and an internet connection.
- About 90 minutes (your first install may take longer), at a time when you can restart your laptop (Windows).

Nothing from lesson 1 is needed. This is your first time in a terminal, and that's fine: every command is below, exactly as you type it, with what you should see.

### What Claude Code is

In lesson 1 you used AI in a web page. Claude Code is different in one important way: it works with **files in a folder on your computer**. You ask it, in plain English, to create, read or change files, and it does the work there. Before it acts, it can stop and ask you: "May I do this?". You decide.

That's the difference from the claude.ai chat website. The chat can only talk to you; Claude Code can actually change things on your laptop. That's what makes it useful for the rest of the course, and why this lesson spends time on saying yes and no.

Claude Code needs a paid Claude plan. **The free claude.ai plan does not include Claude Code.**

### The terminal in 2 minutes

A **terminal** is a window where you type commands instead of clicking. You type a line, press **Enter**, and the computer answers with text.

- **Open it on a Mac:** press `Cmd + Space` to open Spotlight, type `Terminal`, press Enter.
- **Open it on Windows:** you'll use the **Ubuntu** window, which you install in step 3.
- **Paste a command:** `Cmd + V` on a Mac. In the Ubuntu window, `Ctrl + Shift + V` or a right-click.
- **You can't click around** in the terminal. Use the arrow keys.

Three things you'll type in this lesson:

| You type | It means |
|---|---|
| `~` | Your **home folder**, the folder that belongs to you. |
| `cd ~` | "Change directory": go into a folder, here your home folder. |
| `mkdir my-first-project` | "Make directory": create a new, empty folder called `my-first-project`. |

**Where to type matters.** Each command below says where it goes: **in Terminal** (Mac), **in PowerShell** (Windows, only for setting up WSL) or **in the Ubuntu window** (Windows, everything else).

## Steps

### 1. Join the class's Claude team

> **Being tested:** the invitation steps below follow Anthropic's help pages, read on 23 December 2026. The screens may look a little different.

Your instructor pays for a Claude **Team** plan for the class and invites your **UVU email address** to it. Every seat on it includes Claude Code, so there is nothing for you to buy.

**a. Accept the invitation.** Look in your UVU inbox for an email from Anthropic inviting you to your instructor's team, and click its button. (An invitation lasts 21 days. If you can't find it, check your junk folder, then ask your instructor to send it again.) Create your account, or sign in, **with your UVU address**.

**b. Already have a Claude account with that address?** Claude asks what to do with it. Choose **Keep both accounts**. Don't choose "Use your organization only": that closes your personal account and can't be undone. With both, you switch between them from the account menu in Claude.

**c. Check it.** At <https://claude.ai>, your account menu should show your instructor's team.

What it covers: Claude Code, at no cost to you. Lessons 9 to 14 also use an API key that your instructor's account pays for (lesson 9 sets it up). Your seat has usage limits: a limit for each session of a few hours and a weekly one, and step 6 shows you how to check how much you've used. If you often run out, the way to get more is your own Claude plan, at your own cost.

**Using your own Claude Pro or Max plan instead?** Tell your instructor, so they don't hold a seat for you. Everything in the course works the same way; in step 4, sign in with your own account.

Remember which email you used. You'll sign in with it in step 4.

### 2. Install on a Mac

> **Being tested:** These steps are being tested on a real Mac laptop. If something looks different, tell your instructor.

Windows students: skip to step 3.

**a. Open Terminal.** Press `Cmd + Space`, type `Terminal`, press Enter. A window with a blinking cursor appears.

**b. Install.** In Terminal, paste this line and press Enter:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Leave the window open and wait; it can take a minute or two. When it finishes, look for this line:

```text
✔ Claude Code successfully installed!
```

Above or below it you may also see a "Setup notes" warning that `~/.local/bin` is not in your PATH. If you do, that's fine for now; step c deals with it. (In our Linux test the installer printed its messages twice. If yours does too, that's harmless.)

If a window pops up asking to install Apple's "command line developer tools", click Install, wait for it to finish, then run the install line again.

**c. Check it worked.** Close Terminal completely (`Cmd + Q`), open it again, then in Terminal type:

```bash
claude --version
```

You should see a version number followed by `(Claude Code)`. In our test it was:

```text
2.1.296 (Claude Code)
```

Your number will probably be higher, because Claude Code updates itself. Any number is fine.

If instead you see something like `zsh: command not found: claude`, run these two lines in Terminal, then try `claude --version` again:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

Mac students: go to step 4.

### 3. Install on Windows (with WSL)

> **Being tested:** Steps a-d (turning on WSL) are being tested on a real Windows laptop. Steps e-g were tested in Ubuntu on WSL 2. If something looks different, tell your instructor.

On Windows you'll run Claude Code inside **WSL**, the Windows Subsystem for Linux. It's a small Linux computer built into Windows, and it opens as a window called **Ubuntu**. Once it's set up, your steps are the same as a Mac student's.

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

From now on, open Ubuntu from the Start menu (type `Ubuntu`) whenever this course says "the Ubuntu window". Its lines end with a `$` and don't start with `PS`.

**e. Install Claude Code.** In the **Ubuntu window** (not PowerShell), paste this line (`Ctrl + Shift + V` or right-click) and press Enter:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Wait. When it finishes, look for:

```text
✔ Claude Code successfully installed!
```

You may also see a "Setup notes" warning that `~/.local/bin` is not in your PATH; step f deals with it. In our Linux test the messages printed twice, which is harmless.

If you see something like `curl: command not found` instead, run this in the Ubuntu window, then run the install line again:

```bash
sudo apt update && sudo apt install -y curl
```

`sudo` means "do this as the administrator", so it asks for the Ubuntu password you created in step d. Again, typing shows nothing. Type it and press Enter.

**f. Check it worked.** Close the Ubuntu window, open a new one from the Start menu, then in the Ubuntu window type:

```bash
claude --version
```

You should see a version number followed by `(Claude Code)`. In our test:

```text
2.1.296 (Claude Code)
```

Your number will probably be higher; any number is fine.

If you see something like `bash: claude: command not found`, run this in the Ubuntu window, then try `claude --version` again:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc
```

If you see `cannot execute binary file: Exec format error` when you install or run `claude`, your Ubuntu is running on the older WSL 1. See the troubleshooting table at the bottom.

**g. See your Ubuntu files in File Explorer.** In the Ubuntu window, type:

```bash
explorer.exe .
```

The dot means "the folder I'm in now". A normal File Explorer window opens on that folder, so you can see and open the files Claude Code creates. You'll use this in step 4.

### 4. Your first session

> **Tested on Windows (WSL):** These screens were checked in Ubuntu on WSL 2 with Claude Code 2.1.312, except finishing sign-in (4d), which is being tested. On a Mac, the trust question (4e), the mode line and the file question (4i) were checked with 2.1.357, and the rest is still being checked; if something looks different, tell your instructor.

From here on, Mac and Windows are the same. "Your terminal" means **Terminal** on a Mac and the **Ubuntu window** on Windows.

**a. Make a practice folder and start Claude Code.** In your terminal, type these two lines:

```bash
cd ~
mkdir my-first-project && cd my-first-project && claude
```

This goes to your home folder, makes a new folder called `my-first-project`, goes into it and starts Claude Code. Always start Claude Code inside a folder made for the job, so it works there and not across your whole laptop.

**b. Pick a theme.** The first screen says "Welcome to Claude Code" and "Choose the text style that looks best with your terminal". Any choice is fine. Use the arrow keys if you like, then press Enter. (You can change it later with `/theme`.)

**c. Choose how to sign in.** The next screen says "Select login method:". Choose:

```text
1. Claude account with subscription · Pro, Max, Team, or Enterprise
```

It's already highlighted, so press Enter.

**d. Sign in in the browser.** The terminal shows "Opening browser to sign in…" and a browser tab should open. Sign in with the account your instructor invited: your **UVU email address**. If the page asks which account or plan to use, choose the class's **Team** one, not a personal one, then click **Authorize**. (The exact screens are being tested.)

- **The browser didn't open?** (Common on Windows/WSL.) The terminal shows "Browser didn't open? Use the url below to sign in (c to copy)". Press `c` to copy the link, paste it into your browser's address bar and sign in there. If pressing `c` doesn't copy, select the link with the mouse and copy it.
- **The browser shows a code instead of finishing?** After signing in from a copied link, the browser normally shows a code to paste back. Copy the code, go back to your terminal, paste it at `Paste code here if prompted >` and press Enter.

When it works, the terminal shows `Login successful`. Press Enter. You only need to sign in once on this laptop.

**e. Trust the folder.** Claude Code asks "Trust this folder?" and warns that files in it can run code without asking (older versions ask "Quick safety check: Is this a project you created or one you trust?"). Press the down arrow to choose **Yes, I trust this folder**, then press Enter (Enter alone picks **No, exit**, which quits). It's your own new, empty practice folder, so that's safe. (For a folder someone else gave you, think first.)

**f. Look at the bottom of the screen.** You now see the Claude Code prompt, where you type. At the bottom, a short line shows the **permission mode**, for example `auto mode on`. Read what yours says; don't assume. Recent versions often start in **auto** mode, which asks you fewer questions.

**g. Switch to manual mode.** For this exercise you want Claude Code to ask before every change. Press `Shift + Tab` and watch the bottom line change. Keep pressing until it says `manual mode on`. The order is:

```text
auto mode on  ->  manual mode on  ->  accept edits on  ->  plan mode on  ->  back to auto
```

(If your session started in manual mode, you're already there. If auto mode isn't available to you, the cycle simply skips it.)

`Shift + Tab` changes the mode for this session only. Every new session starts in its default again (often auto), so check the bottom line each time you start `claude`.

**h. Ask for something.** Type this and press Enter:

```text
Create a file called hello.md with three tips for staying organised, then explain what you did
```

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

**j. See the file.** Open a second terminal window (on a Mac, `Cmd + N` in Terminal; on Windows, open Ubuntu again from the Start menu) and type `cd ~/my-first-project`. Then type `open .` on a Mac (a Finder window opens) or `explorer.exe .` on Windows (a File Explorer window opens). Double-click `hello.md` to read it. If it asks which app to use, pick TextEdit (Mac) or Notepad (Windows).

#### The permission modes

| Bottom line shows | Mode | What Claude Code does without asking |
|---|---|---|
| `manual mode on` | Manual | Only reads files. Asks before every change and before most commands. |
| `accept edits on` | Accept edits | Reads and edits files, and runs file commands such as creating, moving or deleting files in this folder without asking. Asks for the rest. |
| `plan mode on` | Plan | Only reads and plans. It won't change anything until you approve its plan. If you approve a plan, check the bottom line again; it may switch mode. |
| `auto mode on` | Auto | Most things, with automatic safety checks in the background. Asks least often. |

Press `Shift + Tab` at any time to switch. While you're learning, **manual** is the safest choice: you see every change before it happens.

### 5. CLAUDE.md: your standing instructions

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

**b. Add three personal preferences.** Type this (change the three preferences to your own if you like) and press Enter:

```text
Add a section called "My preferences" to CLAUDE.md with these three rules: Explain things in plain English. Ask before deleting files. Keep answers short.
```

Approve the edit when asked. Good preferences are specific and about how you want to work. Other ideas: "Use US spelling", "Give me one step at a time", "Tell me what a command does before you run it".

**c. Leave and start again.** Type `/exit` to leave Claude Code. Then, in your terminal, start a new session in the same folder:

```bash
claude
```

**d. See the effect.** Ask:

```text
Explain what a CSV file is
```

The answer should follow your preferences: plain English and short. If it doesn't seem to, ask "What preferences do you have for working with me?"; it should list your three. Leave with `/exit`.

### 6. Cost and safety

> **Tested on Windows (WSL):** These screens were checked in Ubuntu on WSL 2 with Claude Code 2.1.312. The Mac check is still being done; if something looks different, tell your instructor.

**Cost.** Your class seat covers Claude Code. To see how much of your plan you've used: in your terminal, in `~/my-first-project`, type `claude` to start a session, then type:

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

## Check it worked

You're done when:

- `claude --version` in your terminal prints a version number followed by `(Claude Code)`.
- Typing `claude` in `~/my-first-project` starts a session, signed in with your class account.
- `~/my-first-project/CLAUDE.md` exists and has your three preferences.

The [assignment](assignment.md) asks for screenshots of the first two and the text of the third. Next lesson, [Git and GitHub](../03-git-and-github/), you'll learn to save versions of your work so you can always undo a change.

## Troubleshooting

| What you see | What to do |
|---|---|
| `zsh: command not found: claude` (Mac) or `bash: claude: command not found` (Ubuntu) after installing | First try a new terminal: close it, open a new one, and run `claude --version` again. If it's still missing, run the fix. Mac: run `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc` then `source ~/.zshrc`. Ubuntu: run `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc`. Then `claude --version` again. |
| `bash: claude: command not found` on a Mac | Your Mac uses Bash instead of zsh. Use the Mac fix from the row above, but with `~/.bash_profile` instead of `~/.zshrc` in both lines. |
| `mkdir` says something like `File exists` (or the folder is already there from an earlier try) | That's fine, the folder exists. Run `cd ~/my-first-project && claude` instead. |
| `Invoke-WebRequest : A parameter cannot be found that matches parameter name 'fsSL'.` (or another red error) after pasting `curl -fsSL https://claude.ai/install.sh \| bash` on Windows, and the line starts with `PS C:\` | You're in PowerShell, not Ubuntu. Close it, open **Ubuntu** from the Start menu, and paste the line there. PowerShell is only for `wsl --install` and the WSL fixes below. |
| `wsl --install` fails, or mentions virtualization | Virtualization is turned off in your laptop's settings (BIOS or UEFI). See Microsoft's guide at <https://learn.microsoft.com/en-us/windows/wsl/troubleshooting> and come to office hours; we'll do it together. |
| `wsl --install` seems stuck at 0.0% | Close that PowerShell window, open a new one as administrator, and run `wsl --install --web-download -d Ubuntu` (from Microsoft's install page, <https://learn.microsoft.com/en-us/windows/wsl/install>). |
| `cannot execute binary file: Exec format error` when you install or run `claude` in Ubuntu | You're on WSL 1. In **PowerShell**, run `wsl -l -v` to see your Ubuntu's name (for example `Ubuntu`) and its VERSION. Then run `wsl --set-version Ubuntu 2`, using the name you saw. Open a new Ubuntu window and try `claude` again. If `wsl --set-version` fails, see the virtualization row above. |
| `curl: command not found` in Ubuntu | In the Ubuntu window run `sudo apt update && sudo apt install -y curl`, type your Ubuntu password (it shows nothing), then run the install line again. |
| The browser doesn't open when you sign in (WSL) | Press `c` in the terminal to copy the sign-in link, paste it into your browser, and sign in there. |
| You signed in, but the terminal never says `Login successful` | The browser should show a code. Copy it and paste it at `Paste code here if prompted >` in the terminal, then press Enter. If pasting does nothing, try right-click to paste. |
| A message about your plan, or the sign-in won't accept your account | Claude Code needs a paid plan; the free plan has no Claude Code. You are probably signed in with a personal free account. Accept the team invitation sent to your UVU email (step 1), then type `/login` in Claude Code and choose the class's Team account. |
| (being tested) A Mac window asks to install "command line developer tools" | Click Install and wait for it to finish, then run the install line again. |
| Typing your password shows nothing | That's normal in the terminal. Type it carefully and press Enter. |
| You never see a permission prompt | You're probably in auto or accept edits mode. Look at the bottom line and press `Shift + Tab` until it says `manual mode on`, then ask again. |
