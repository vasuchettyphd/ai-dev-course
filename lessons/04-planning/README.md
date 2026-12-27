# Lesson 4: Planning a project

**Goal:** choose the small tool you'll build this term, give it its own private GitHub repo, plan it with Claude Code's plan mode, have the plan questioned hard with `/grill-me`, save the result as `PLAN.md` through a pull request, and turn it into tickets on a board in Obsidian. You also learn what skills and plugins are, and write a small skill of your own.

**Why it matters for your venture:** Many ventures fail because they build something nobody needs, not because they build it badly. A small, written, challenged plan is the cheapest place to be wrong.

**Read before class** (about 25 minutes in all):

- [Shape Up, chapter 3: Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03), Ryan Singer, about 10 minutes.
- [My LLM codegen workflow atm](https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/), Harper Reed, about 15 minutes (skim past the tool names).

**Time:** plan for about 3 hours (an estimate), spread over two class sessions: part 1 in the first, part 2 at the start of the next; the grilling can take longer if your idea is big. **Cost:** nothing beyond your Claude plan. The add-in and the app you install are free.

## Before you start

You need:

- Lesson 2 done: git set up with your name and email, `gh` signed in to **your** GitHub account (in your terminal, `gh auth status` shows your username), and the branch, pull request and merge loop from [lesson 2](../02-setup/) step 14.
- Claude Code signed in with your Claude account (lesson 2).
- Two or three rough ideas for a tool you'd find useful. Step 2 helps you pick one.

"Your terminal" means **Terminal** on a Mac and the **Ubuntu window** on Windows, as in lesson 2. Every command below says where to type it: **in your terminal**, or **in Claude Code** (the `claude` session, which looks the same on every laptop). On Windows, nothing in this lesson goes in PowerShell.

### How you'll work this lesson

As in lesson 2, you ask Claude Code in plain English. For each step this README shows **the prompt** to type, **what Claude Code will probably do** (its exact words will differ), and **what to check** afterwards. For git commands, always pick plain **Yes**, never "Yes, and don't ask again" or "Yes, and switch to auto mode", so you see every push.

## Part 1: Plan your project

Part 1 is one class session: choose your idea, make the repo, plan it, get grilled, and merge `PLAN.md`. The assignment is due after part 1.

### 1. Why plan first

Claude Code will build almost anything you describe. That's the problem: describe a tool in a hurry and it builds exactly what you said, which is rarely what you meant, and you find out only after the work is done. Twenty minutes of planning saves hours of building the wrong thing.

In this lesson you plan in three layers:

| Layer | What it does | What you get |
|---|---|---|
| **Plan mode** | Claude Code reads and thinks, but can't change files. It proposes a plan. | A first draft of the plan, on screen |
| **`/grill-me`** | Claude questions your plan, round by round, until every hidden assumption is decided | Sharper decisions, in your head and on screen |
| **`PLAN.md`** | Claude writes the decisions into a file with a fixed outline, and you merge it through a pull request | The plan, saved in your project repo |

Next lesson, [Building with AI](../05-building-with-ai/), you build the first steps of `PLAN.md`.

For much more on `/grill-me` (how it chooses its questions, and how to get real value out of it), read [the `/grill-me` and Superpowers tutorial](../../advanced/grill-me-superpowers/): a longer walkthrough, written for an earlier version. Where it says to restart the session after installing, use `/reload-plugins` instead.

### 2. Pick your idea

Your project is a **small tool**: something useful for your work, studies or a business idea, which you build up lesson by lesson and demo in lesson 14. Later lessons add AI to it (calling a model in lesson 9, searching your own documents in lesson 10), so an idea with a part where AI could help (summarising, sorting, drafting, answering questions) is a good sign.

**The checklist.** A good idea:

- does **one job** for **one kind of person** (you count),
- fits in one sentence: "It takes ___ and gives me ___",
- works with data you can **type in, make up, or are allowed to use** (a small spreadsheet is plenty),
- has **3 to 5 must-haves**, not 20,
- could be shown working in **3 minutes** at the lesson 14 demo.

**Start with one piece.** A venture is many pieces. This term you build the first one, and it has to work. Keep the big idea; pick the piece of it that one person could use next week.

These parts come later, after the first piece works:

- several kinds of users (buyers and sellers, students and tutors), sign-ups or logins
- payments, or a phone app store
- live data copied automatically from websites, or other people's private data

| Your venture | The piece you build this term |
|---|---|
| An app that runs my whole small business | A tool that turns my weekly sales spreadsheet into a one-page summary |
| A marketplace that matches tutors and students | A study planner that spreads my revision over the days before each exam |
| An AI financial adviser | A budget checker that flags spending categories over my own monthly limits (typed in, no bank connection) |
| A social network for student clubs | An event budget planner for one club's events |
| A real estate investing platform | A rental deal screener that says whether one listing meets my rules (the class example) |

**Stuck for an idea?** Here are some first pieces:

1. **Rental deal screener:** type in a listing's numbers, get cash flow and returns, and a pass or fail against your rules. This is the class example: see [`example-project/`](../../example-project/).
2. **Freelance quote calculator:** hours, materials and your margin in; a price and a short quote out.
3. **Club event budget planner:** a list of costs and expected attendance in; a ticket price that breaks even.
4. **Sales summary:** a spreadsheet export (made up, or your own that you're allowed to use) in; the week's totals and top products out.
5. **Job application tracker:** the roles you've applied for in; which ones need a follow-up this week, with a draft note.
6. **Product description writer:** a few facts about a product in; a short shop description in your brand's voice.
7. **Café reorder checker:** stock counts and usual weekly use in; what to reorder and how much.
8. **Customer feedback sorter:** public or made-up reviews in; the main themes and an example of each.

**Keep sensitive personal data out.** Your project must not use:

- health or medical information,
- financial account, card or ID numbers (Social Security numbers, passport numbers, bank details),
- other people's private information: customer lists, employee records, classmates' grades, private messages,
- passwords, keys or sign-in codes,
- anything your employer, school or anyone else hasn't allowed you to use.

Use made-up data, public data, or your own non-sensitive data instead. A budget checker with made-up amounts is fine; one connected to your real bank account isn't. This matters again in lesson 13, Security and responsible use.

Write your idea down in one sentence before you go on. You'll type it in step 4.

### 3. Make your project repo (private)

Your project gets its **own new private repo**, and it lives in the **course organization** on GitHub, not under your own username. An organization is a shared space on GitHub: your instructor owns this one, so they can open every project in it without an invitation, and you can't see your classmates' projects. This semester's is called `uvu-mgmt4940r-s27`. Your practice repo from lesson 2, `my-first-project-yourusername`, is in the same organization.

**You joined the organization in lesson 2** (step 8c). If you didn't, do it now: open <https://github.com/uvu-mgmt4940r-s27> while signed in to GitHub and click **Join** on the invitation banner (or use the link in GitHub's invitation email). If there's no invitation, tell your instructor your GitHub username. (The invitation may look a little different.)

**a. Make the folder and start Claude Code.** In your terminal, type:

```bash
cd ~ && mkdir semester-project && cd semester-project && claude
```

Claude Code asks `Trust this folder?` (older versions: `Quick safety check: Is this a project you created or one you trust?`). It's your own new, empty folder: press the down arrow to choose **Yes, I trust this folder**, then press Enter (Enter alone picks **No, exit**, which quits). Then check the bottom line, and press `Shift + Tab` until it says `manual mode on`. Ours started in `auto mode on`, so one press was enough; yours may differ (for example on a class Team seat). Check the bottom line each time you start `claude`.

**b. The prompt.** In Claude Code, type this, with your own one-sentence idea in place of the example:

```text
Create README.md with the title "Semester project" and this one-sentence description of my idea: "A tool that turns my weekly sales spreadsheet into a one-page summary." Make this folder a git repository with the branch name main, and commit README.md with the message "Start project". Then use gh to create a new PRIVATE GitHub repository called uvu-mgmt4940r-s27/semester-project-yourusername from this folder, with the remote named origin, and push the main branch. It must be private.
```

Put your own GitHub username where it says `yourusername`. The part before the `/` puts the repo in the course organization, and your username on the end keeps its name different from everyone else's. Your folder on your laptop is still called `semester-project`.

**What Claude Code will probably do:**

- create `README.md` (an edit prompt, or as part of one shell command)
- run `git init -b main` (or `git init` then `git branch -M main`), `git add` and `git commit -m "Start project"`
- run a command like this one:

```bash
gh repo create uvu-mgmt4940r-s27/semester-project-yourusername --private --source=. --remote=origin --push
```

Read each prompt and choose plain **Yes**. **Before you say Yes to `gh repo create`, look for two things** in the command: `--private`, and `uvu-mgmt4940r-s27/` in front of the repo's name. If you see `--public`, or no `--private`, choose **No** and tell it: "It must be private." If the organization's name is missing, choose **No** and tell it: "Create it in the uvu-mgmt4940r-s27 organization."

**c. What to check.** Claude Code should show the new repo's address, like `https://github.com/uvu-mgmt4940r-s27/semester-project-yourusername`. Open it in your browser. You should see `README.md`, the organization's name and **your** username in the address, and a **Private** label next to the repo's name. If it's public, or under your own account and not the organization, stop and see the troubleshooting table.

**d. Nothing to invite.** Because the repo is in the course organization, your instructor can already open it. Don't add collaborators, and don't make the repo public.

### 4. Plan in plan mode

In **plan mode**, Claude Code reads files and thinks, then proposes a plan. It doesn't edit your files until you approve the plan. The docs: "Plan mode tells Claude to research and propose changes without making them."

**a. Switch to plan mode.** Still in Claude Code in `semester-project`, press `Shift + Tab` and watch the bottom line. Keep pressing until it says `plan mode on` (from manual mode it's two presses; from auto mode, three). The order, from lesson 2:

```text
auto mode on  ->  manual mode on  ->  accept edits on  ->  plan mode on  ->  back to auto
```

(Or skip the key presses: type `/plan` followed by your prompt. This switches on plan mode, and it stays on until you press `Shift + Tab`.)

**b. The prompt.** In Claude Code, type this, with your own idea:

```text
I want to build this for my semester project: "A tool that turns my weekly sales spreadsheet into a one-page summary." I'm not a programmer, and I have about eight weeks to build it, a few hours a week. Don't build anything yet. Propose a plan: who it's for, the 3 to 5 must-haves, what to leave out of the first version, what data it uses, and the first three build steps. Keep it small, and point out anything that looks too big.
```

**What Claude Code will probably do:** read the folder, maybe ask you a question or two, then show a plan and ask how to proceed.

**c. Don't approve it for building.** Claude Code shows the plan and asks `Would you like to proceed?`. Ours showed the choices `1. Yes, and use auto mode`, `2. Yes, manually approve edits` and `3. Tell Claude what to change`. Your labels may differ (for example on a class Team seat, which may have no auto mode). The Yes options mean "start building now": the docs say "approving a plan exits plan mode ... so Claude starts editing". You're not building in this lesson. So:

- To change something: choose **Tell Claude what to change**, type what to change, and press Enter. It updates the plan and asks again.
- When the plan looks reasonable: press `Esc`. The question closes and the bottom line still says `plan mode on`. Then press `Shift + Tab` until it says `manual mode on` (for us, two presses: `auto mode on`, then `manual mode on`).
- Don't press `Shift + Tab` while the question is on screen: there it means "approve with this feedback".

Optional: press `Ctrl + G` while the plan is shown to open it in a text editor and change it yourself.

Claude Code keeps its own copy of plans in a hidden folder on your laptop (`~/.claude/plans/`). That copy isn't part of your project, which is why you write `PLAN.md` in step 6.

### 5. Install `/grill-me` and get grilled

`/grill-me` comes in **`mattpocock-skills`**, a free add-in (a **plugin**) by Matt Pocock, from Anthropic's official marketplace (<https://github.com/mattpocock/skills>). You install it once, and it works in every folder. (Step 8 explains what skills and plugins are.) An add-in runs with Claude Code's permissions, so [tools and versions](../../TOOLS.md) says why this one, and the others in the course, are on our list. It's the same on Mac and Windows: you type it inside Claude Code.

**a. Install it.** In Claude Code, type:

```text
/plugin install mattpocock-skills@claude-plugins-official
```

This doesn't install straight away: it opens the plugin's details so you can choose where it applies. Choose **Install for you (user scope)**. Don't choose project scope: that changes settings inside your project repo. If the summary says `Run /reload-plugins to apply.`, type:

```text
/reload-plugins
```

**Or from your terminal** (open a second terminal window, or type `/exit` first):

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

Ours printed:

```text
Installing plugin "mattpocock-skills@claude-plugins-official"...✔ Successfully installed plugin: mattpocock-skills@claude-plugins-official (scope: user)
```

If it says the plugin was **not found in marketplace**, add Anthropic's official marketplace first, then run the install again. In your terminal:

```bash
claude plugin marketplace add anthropics/claude-plugins-official
```

Ours ended with `✔ Successfully added marketplace: claude-plugins-official (declared in user settings)`. (Inside Claude Code, the same thing is `/plugin marketplace add anthropics/claude-plugins-official`.) If you installed from the terminal while Claude Code was open, type `/reload-plugins` in Claude Code.

**b. Check it's installed.** In Claude Code, type `/grill` and look at the list that appears: you should see `/mattpocock-skills:grill-me (grill-me)`. Typing `/grill-me` works. Or, in your terminal, type `claude plugin list`. Ours showed:

```text
Installed plugins:

  ❯ mattpocock-skills@claude-plugins-official
    Version: 1.2.3
    Scope: user
    Status: ✔ enabled
```

Your version number may be higher.

**c. Start the grilling.** Make sure the bottom line says `manual mode on`. In Claude Code, type:

```text
/grill-me Grill me on the plan you just proposed for my semester project. I'm not a programmer and I have about eight weeks to build it.
```

If `/grill-me` isn't in the list, type `/mattpocock-skills:grill-me` instead. If you closed Claude Code since step 4, put your one-sentence idea in place of "the plan you just proposed".

**What it does** (from the skill's own instructions, at <https://github.com/mattpocock/skills>):

- It asks in **rounds**. Each round is a batch of **numbered questions**, and each question comes with Claude's **recommended answer**. Your answers unlock the next round.
- **Reply by number**, in one message. For example: `1 yes. 2 no, only me for the first version. 3 I don't know yet, put it in open questions.`
- **Facts are Claude's job, decisions are yours.** It may look something up before asking (if it asks to search the web or read a file, plain **Yes** is fine). What your tool does, who it's for and what to leave out are your calls. Push back when a recommendation is wrong for you.
- **It changes no files.** If it asks to edit or create a file during the grilling, choose **No**.

**As you go, copy the three questions you find hardest, and your answers, into a note.** The assignment asks for them.

**d. How it ends.** It finishes when there are no open questions left, and it asks you to confirm that you both agree. Read what it says it has understood, correct anything that's wrong, then confirm. It asks something like `Is that a shared understanding, so I can treat the plan as final? I won't build anything until you say so.` Reply, for example: `Yes, we agree.`

**To stop early** (you're out of time, or it's going round in circles), type:

```text
Stop grilling, summarise the decisions so far
```

Anything not decided goes under "Open questions" in your plan.

If you have to stop before the grilling is finished (for example, at the end of class), first type `Stop grilling, summarise the decisions so far` and copy the reply into your note. Claude Code does not keep the grilling for you. Next time, start `claude` in `~/semester-project`, type `/grill-me`, paste your summary, and add `Carry on grilling me from here.`

### 6. Write `PLAN.md` and merge it through a pull request

`/grill-me` writes no file, so now you ask Claude to write the decisions down. Every `PLAN.md` in this course uses the same outline:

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

See the instructor's worked example: [`example-project/PLAN.md`](../../example-project/PLAN.md).

**a. Write it on a branch.** Check the bottom line says `manual mode on`. In Claude Code, type:

```text
Make a new branch called add-plan. On it, write PLAN.md from our grilling session, with a title line "# Plan: <my project's name>" and exactly these seven headings, in this order: Goal, Who it's for, Must-haves, Not in this version, Data it uses, First three build steps, Open questions. Use my answers, not your own ideas. Be specific: numbers, names and examples. Keep it to about one page. Show it to me before you commit.
```

If you closed Claude Code since the grilling, paste your summary before this prompt. (In a new session, check the bottom line and press `Shift + Tab` until it says `manual mode on`.)

**What Claude Code will probably do:** `git switch -c add-plan` (or `git checkout -b add-plan`), then create `PLAN.md` (an edit prompt). Choose plain **Yes**.

**b. Read it, and make it specific.** Open `PLAN.md` (or ask "Show me PLAN.md"). Check:

- Every heading is there, in order.
- It says what **you** decided. If something's wrong, tell Claude: "Change the must-haves: ..."
- It's specific. "Must-have: easy to use" is vague. "Must-have: shows the week's total sales in dollars, and the top 3 products" is specific.
- No sensitive personal data (step 2): no real customer names, account numbers or passwords.

**c. Commit, push and open the pull request.** In Claude Code, type:

```text
Commit PLAN.md on the add-plan branch, push the branch to GitHub, and open a pull request titled "Add project plan" with a short description of what the plan covers.
```

It will probably run `git add PLAN.md`, `git commit`, `git push -u origin add-plan` and `gh pr create ...`. Plain **Yes** to each. It prints the pull request's address. Copy it: you hand it in.

**d. Merge on GitHub, then pull.** As in [lesson 2](../02-setup/) step 14: open the PR's address, read **Files changed**, then on the **Conversation** tab click **Merge pull request** and **Confirm merge** (or "Squash and merge"). Then, in Claude Code:

```text
Switch back to main and pull the latest changes from GitHub.
```

Check: ask "Is PLAN.md in this folder, and what branch am I on?". `PLAN.md` should be there, on `main`.

## Part 2: Tickets, skills, and two other ways to plan

Part 2 opens the next class session, before lesson 5's build. You need part 1 done: `PLAN.md` merged into `main` of your `semester-project` repo. Nothing in part 2 is handed in, but lesson 5 starts from your ticket board.

**Do step 7a at home first:** install Obsidian before the session, so class time goes on the tickets.

### 7. Turn the plan into tickets

In lesson 3 you saw that a product manager hands work to the team as **tickets**: small, clear pieces of work. `PLAN.md` says what you're building. Tickets split it into pieces you can build and check one at a time, and a **board** shows which are still to do, which you're doing, and which are done.

You'll keep your tickets in **Obsidian**, a free notes app. Each ticket is a short note, and Obsidian shows them as a board with three columns.

**a. Install Obsidian.** Go to <https://obsidian.md/download> and download the installer for your laptop.

- **Mac:** open the downloaded file and drag **Obsidian** into **Applications**. Then open it from Applications.
- **Windows:** run the installer. This is a normal Windows app: install it in Windows, not in Ubuntu.

![Obsidian's first screen, with three choices: Create new vault, Open folder as vault, and Open vault from Obsidian Sync](shots/obsidian-start.png)

**b. Make a vault for your tickets.** Obsidian calls a folder of notes a **vault**. Next to **Create new vault**, click **Create**.

- **Vault name:** `project-tickets`
- **Location:** click **Browse** and choose where the folder goes.
  - **Mac:** choose **Documents**.
  - **Windows:** click the address bar at the top of the window, type `%USERPROFILE%` and press Enter, then click **Select Folder**. That is your own user folder, for example `C:\Users\yourname`.

Then click **Create vault**. Obsidian opens the new, empty vault.

![The Create local vault form: the vault name is project-tickets, with a Browse button for the location and a Create vault button](shots/obsidian-create-vault.png)

**c. Let Claude Code reach the vault.** Claude Code only works inside the folder you start it in. The vault is a different folder, so you name it when you start. In Claude Code, type `/exit`. Then, in the same terminal, in `~/semester-project`, type the line for your laptop.

Mac:

```bash
claude --add-dir ~/Documents/project-tickets
```

Windows (in the Ubuntu terminal). First find your Windows user name:

```bash
ls /mnt/c/Users
```

Then start Claude Code, with your own name in place of `yourname`:

```bash
claude --add-dir /mnt/c/Users/yourname/project-tickets
```

`/mnt/c` is how Ubuntu sees your Windows `C:` drive.

**d. Ask Claude Code to write the tickets.** Check you're in manual mode, then paste this. On Windows, change the vault's address in the first line to the one you used in step c.

```text
Read PLAN.md. Turn it into tickets in my Obsidian vault at ~/Documents/project-tickets. Don't change anything in this project folder.

1. In the vault, make a folder called tickets.
2. Write one note per piece of work, in the order I should build them, named "Ticket 1 - short title.md", "Ticket 2 - short title.md" and so on. Tickets 1, 2 and 3 must be the three steps under "First three build steps" in PLAN.md, in that order. At most eight tickets.
3. Start every note with these three lines, exactly:
---
status: todo
---
4. Then a heading "## What to build" with two or three plain sentences, and a heading "## Done when" with one check I can do myself.
5. In the top folder of the vault, write a file called Board.base with exactly this content:

filters:
  and:
    - file.inFolder("tickets")
views:
  - type: kanban
    name: Board
    groupBy:
      property: note.status
      direction: ASC
    groupOrder:
      - todo
      - doing
      - done
    order:
      - file.name

When you finish, list the tickets you wrote.
```

Claude Code asks before it writes each file. Read the first ticket before you say Yes: is it a piece of **your** plan? For the deal screener, Claude Code wrote six tickets. The first three are the plan's first three build steps: "Calculator for one listing", "Buy-box check" and "Simple way to run it".

**e. Open the board.** Go back to Obsidian. In the list on the left you now see a `tickets` folder and a file called **Board**. Click **Board**. If it looks empty at first, wait a few seconds or click it again.

![The board in Obsidian: three columns called todo, doing and done. All six tickets are in todo](shots/obsidian-board.png)

Every ticket starts in **todo**. Click a ticket to open it and read it.

![One ticket open in Obsidian: its status is todo, then the headings What to build and Done when](shots/obsidian-ticket.png)

**f. Read every ticket, and fix what's wrong.** You are the product manager: these are your tickets, not Claude Code's. For each one, ask:

- Is it small enough to build and check in one sitting?
- Could you tell, yourself, whether it's done?
- Is anything from "Not in this version" in there? Delete that ticket.

You can type straight into a ticket in Obsidian, or ask Claude Code to change one.

**g. Move a ticket.** Drag **Ticket 1** from **todo** to **doing**. That's all it takes: Obsidian changes the `status` line in that note for you. In lesson 5 you'll build ticket by ticket: into **doing** when you start one, into **done** when its pull request is merged.

![The board after dragging Ticket 1 into the doing column](shots/obsidian-board-doing.png)

Drag it back to **todo** for now.

Your tickets live in the vault on your laptop, not in your GitHub repo. `PLAN.md` is the part your instructor can see on GitHub, so keep it up to date when a ticket changes what you're building.

### 8. Skills, plugins, a skill of your own, and your own marketplace

You've now used a skill (`/grill-me`) and installed a plugin (`mattpocock-skills`). This step explains what those are, then you write a skill yourself.

**a. What a skill is.** A **skill** is a saved set of instructions, kept in a file called `SKILL.md`. When you type `/` and the skill's name, Claude Code loads those instructions and follows them. That's why `/grill-me` behaves so differently from an ordinary question: it comes with a page of instructions about how to question you.

You've met three ways to give Claude Code instructions. They differ in **when** they apply:

| | What it is | When it applies |
|---|---|---|
| **`CLAUDE.md`** (lesson 2) | Standing instructions for a project | Always, in every session in that folder |
| **A skill** | Instructions for one kind of job | When you call it by name. Claude Code can also pick one up by itself, when its description fits what you asked |
| **A plugin** | A bundle of skills, and sometimes other things, that you install in one go | Its skills work like any other skill, once it's installed |

A skill lives in one of three places:

- `.claude/skills/skill-name/SKILL.md` inside a project: it works in that project, and it travels with the repo.
- `~/.claude/skills/skill-name/SKILL.md`: it works in all your projects on this laptop.
- Inside a plugin. Then its full name has the plugin's name in front, like `/mattpocock-skills:grill-me`.

**b. Plugins and the marketplace.** A **plugin** is a folder that can hold skills, agents (lesson 6), hooks (lesson 13) and connectors to other tools (lesson 11). Claude Code installs all of it as one unit.

A **marketplace** is a catalog: a list of plugins and where to fetch each one. It isn't a shop, and nothing in it costs money. Anthropic's official one is called `claude-plugins-official`, and Claude Code adds it for you. That's where `mattpocock-skills` and Superpowers come from.

In Claude Code, type `/plugin` to look around. It opens a panel with tabs:

- **Discover:** the plugins in your marketplaces. Type to search.
- **Installed:** what you have. Turn a plugin off, update it or uninstall it here.
- **Marketplaces:** the catalogs you're connected to.

When you install a plugin, Claude Code asks who it's for. In this course, choose **Install for you (user scope)**.

**Plugins can run code.** Claude Code's own documentation says: "Plugins can run code on your computer, with access to your files and shell. Make sure you trust a plugin before installing, updating, or using it." Before you install one, read the details pane: its **Will install** section lists what the plugin brings with it. In this course, install only the plugins a lesson names; [tools and versions](../../TOOLS.md) says why each is on our list.

**c. Write a skill.** You'll make a skill called `plain-english`. It explains a file, or a change, in words a non-programmer can follow. You'll use it all term.

In Claude Code, in `~/semester-project`, in manual mode, paste this:

```text
Create the file .claude/skills/plain-english/SKILL.md with exactly this content, and nothing else:

---
name: plain-english
description: Explain a file or a change in plain English for someone who is not a programmer. Use when I ask what something is, what it does, or what just changed.
---

Explain $ARGUMENTS for someone who is not a programmer.

1. Start with one sentence: what it is for.
2. Then at most three short bullet points: what it does.
3. End with one line that starts "Check:" and names one thing I should look at myself.

Use everyday words. If you must use a technical word, say what it means in a few words. Do not change any files.
```

Read the edit prompt, then say Yes. The file has two parts:

- **The top block**, between the two `---` lines. `name` is what you type after the `/`. `description` tells Claude Code when this skill is the right one.
- **Everything below it**: the instructions. `$ARGUMENTS` stands for whatever you type after the skill's name.

**d. Run it.** In Claude Code, type:

```text
/plain-english PLAN.md
```

Not in the list when you type `/plain`? Type `/reload-skills`, then try again.

Ours answered with one sentence, three bullet points and a line starting `Check:`, exactly as the skill asks. It began:

```text
PLAN.md is the plan for a small tool that tells a first-time property investor, in under a minute, whether a rental listing is worth a closer look.
```

**e. Change it, and run it again.** A skill is only instructions, and they're yours to change. In VS Code, open `.claude/skills/plain-english/SKILL.md` (in the file list on the left, open `.claude`, then `skills`, then `plain-english`). Under line 3 of the instructions, add:

```text
4. Finish with one question for me.
```

Save the file. Back in Claude Code, type `/plain-english PLAN.md` again. This time the answer ends with a question. You didn't restart anything: Claude Code reads the file again each time.

Now make one change of your own. Shorter? A different order? A rule about tone? Run it once more to see what your change did.

**f. Keep it with your project.** The skill is a file in your repo, so save it the usual way. In Claude Code:

```text
Make a new branch called add-skill. Commit .claude/skills/plain-english/SKILL.md on it, push the branch, and open a pull request titled "Add plain-english skill".
```

Merge the pull request on GitHub, then ask Claude Code: "Switch back to main and pull the latest changes from GitHub."

From now on, whenever Claude Code does something you don't follow, type `/plain-english the change you just made`.

**g. Put your skill in your own marketplace (about 10 minutes).** Your skill lives in one project. Packed into a plugin, it works in every project, and you can share it. A marketplace is only a folder with a list in it, so you can make one.

Open a **second terminal window** (on Windows, a second Ubuntu window) and type:

```bash
mkdir ~/my-marketplace
cd ~/my-marketplace
claude
```

In that Claude Code, in manual mode, paste this, with your own name in both places:

```text
Make this folder a Claude Code plugin marketplace. Create exactly these three files and nothing else.

1. .claude-plugin/marketplace.json with this content:

{
  "name": "my-marketplace",
  "description": "Skills I wrote",
  "owner": { "name": "Your Name" },
  "plugins": [
    {
      "name": "my-tools",
      "source": "./plugins/my-tools",
      "description": "Skills I wrote in class"
    }
  ]
}

2. plugins/my-tools/.claude-plugin/plugin.json with this content:

{
  "name": "my-tools",
  "description": "Skills I wrote in class",
  "version": "1.0.0",
  "author": { "name": "Your Name" }
}

3. plugins/my-tools/skills/plain-english/SKILL.md: an exact copy of ~/semester-project/.claude/skills/plain-english/SKILL.md
```

It asks to read your skill file from the project folder, then to create each file. Read each prompt, then say Yes. Then type `/exit`.

The folder now looks like this:

```text
my-marketplace/
  .claude-plugin/marketplace.json      the catalog: one plugin listed
  plugins/my-tools/
    .claude-plugin/plugin.json         the plugin's name and version
    skills/plain-english/SKILL.md      your skill
```

In the same terminal window, type these one at a time:

```bash
cd ~
claude plugin validate ./my-marketplace
claude plugin marketplace add ./my-marketplace
claude plugin install my-tools@my-marketplace
```

The first ends with `Validation passed`. The second says `Successfully added marketplace: my-marketplace`. The third says `Successfully installed plugin: my-tools@my-marketplace`.

Back in the Claude Code in your project, type `/reload-plugins`, then:

```text
/my-tools:plain-english PLAN.md
```

A plugin's skill is called by the plugin's name, a colon, then the skill's name. You now have the skill twice: `/plain-english` belongs to this project, and `/my-tools:plain-english` works in every project on your laptop.

Two things to know:

- **Sharing it.** Put the `my-marketplace` folder on GitHub as its own repo, and anyone who can see that repo adds it with `/plugin marketplace add` and the repo's owner and name. This is how `superpowers` reached you.
- **Removing it.** `claude plugin marketplace remove my-marketplace` takes the marketplace and its plugin off your laptop. The folder stays.

Short on time? Skip step g. Nothing later depends on it.

### 9. Try two other ways to plan: Superpowers and AI-DLC

Plan mode with `/grill-me` is one way to plan. Two others are worth knowing, because you'll meet them again: **Superpowers**, which you build with from next lesson, and **AWS AI-DLC**, a fuller process made for teams. Your instructor demonstrates both in class on the deal screener. Then you try each one yourself for about ten minutes, in a throwaway folder, to see what its planning looks like. You stop early: you're not planning your project again, and nothing in this step is handed in.

- **Superpowers** is a full process, like AI-DLC, not only a planner. It runs in five stages: brainstorm (a design you approve), plan (small tasks, saved in a file), build (test first, one agent per task), review (a fresh agent checks each task) and finish (run the tests, open a pull request). It won't start building until you've approved a design. Its brainstorming asks one question at a time, offers two or three approaches, and gets your approval section by section. You see the planning half in this lesson and use all of it from lesson 5.
- **AI-DLC** runs a whole project through five phases: Initialization, Ideation, Inception, Construction and Operation. It stops at a gate after each stage for you to approve, revise or skip, and it writes a record of every stage. That is heavier than you need this term.

| | Plan mode + `/grill-me` (this lesson) | Superpowers | AWS AI-DLC |
|---|---|---|---|
| **What it is** | A Claude Code mode plus a free plugin (`mattpocock-skills`) | A free plugin (`superpowers`, by Jesse Vincent, <https://github.com/obra/superpowers>) that gives Claude a careful build process | A free, open-source workflow from AWS (`awslabs/aidlc-workflows`) that runs inside Claude Code and other AI tools |
| **How it plans** | Plan mode drafts a plan; `/grill-me` asks rounds of numbered questions with recommended answers | Brainstorming asks one question at a time, proposes 2 or 3 approaches, then gets your approval section by section | Runs through phases (Initialization, Ideation, Inception, Construction, Operation), one stage at a time, and stops for your approval at each gate |
| **What it produces** | Nothing by itself; you ask for `PLAN.md` | A design (in the chat, or a file under `docs/superpowers/specs/`) and then a step-by-step build plan | A folder of records for each stage under `aidlc/`, plus a `.claude/` folder with about 40 AI-DLC skills |
| **What it covers** | Planning only | Plan, build, review and finish | An idea through to running it |
| **When to use it** | Any idea, even with no software at all. Best for deciding what to build | When you're ready to build software and want it built in small, tested steps | Team software projects that want a full, documented process |

Both Superpowers and AI-DLC are made for building software, and both write many files. **Use a throwaway folder for both, never your project repo**, and start only after your `PLAN.md` pull request is merged.

**Next lesson you build with Superpowers**, so you'll install it then anyway.

#### Activity: plan with Superpowers (about 10 minutes)

**Try it only after your `PLAN.md` pull request is merged.** A plugin installed "for you" (user scope) is switched on in **every** folder, including `semester-project`, and Superpowers' brainstorming can start by itself whenever you ask Claude to build or change something. So try it, then remove it until next lesson (see the end of this part).

**a. Make a throwaway folder and start Claude Code there.** In your terminal:

```bash
mkdir -p ~/planning-sandbox && cd ~/planning-sandbox && git init && claude
```

It asks the trust question again: press the down arrow to choose **Yes, I trust this folder**, then press Enter (Enter alone picks **No, exit**, which quits).

**b. Install it,** the same way as `mattpocock-skills` (choose **Install for you (user scope)**, then `/reload-plugins` if asked). In Claude Code:

```text
/plugin install superpowers@claude-plugins-official
```

**c. Try it.** In Claude Code, type:

```text
/superpowers:brainstorming I want to plan a tool that turns my weekly sales spreadsheet into a one-page summary.
```

It asks **one question at a time**, and says why it's asking. Ours began:

```text
Who reads this summary each week, and what do they do after reading it?
```

(It may offer to show mockups in a browser tab. You can say no.)

Answer three or four questions, the way you would for a real tool. Then stop it. Type:

```text
Stop here. Don't build anything.
```

Left alone, it would go on to offer two or three approaches, get your approval section by section, and write a design file under `docs/superpowers/specs/`. You'll let it do that next lesson.

**What to notice.** `/grill-me` asked rounds of numbered questions and gave a recommended answer for each. How was this different? Write one sentence.

**d. Remove it when you're done.** In Claude Code, type `/plugin uninstall superpowers@claude-plugins-official`. It opens the plugin screen with `✔ Uninstalled superpowers. Applies when you close this menu.` Press `Esc`, then type `/reload-plugins`. Or in your terminal:

```bash
claude plugin uninstall superpowers@claude-plugins-official
```

Ours printed `✔ Successfully uninstalled plugin: superpowers (scope: user)`. If Claude Code is open, type `/reload-plugins`. You install it again next lesson.

#### Activity: plan with AI-DLC (about 10 minutes)

> **Note:** AI-DLC comes from <https://github.com/awslabs/aidlc-workflows>.

AI-DLC also gives Claude Code a very broad edit permission. That's another reason to keep it in a throwaway folder.

**a. Install it.** In your terminal (on Windows, in the **Ubuntu window**, never PowerShell), paste this line. It is the install line from AI-DLC's README, pointed at version 2.11.0, the one this page is written for:

```bash
curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/download/v2.11.0/install.sh | sh
```

Want the newest version? Use this line instead:

```bash
curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh | sh
```

Your instructor usually runs the newest, but it may behave differently from this page ([tools and versions](../../TOOLS.md)).

Ours ended with:

```text
PASS installed AI-DLC 2.11.0 with all harness runtimes
Next: aidlc config
```

**b. Set it up in a throwaway folder.** In your terminal, make the folder (if you haven't already) and set AI-DLC up in it:

```bash
mkdir -p ~/aidlc-sandbox && cd ~/aidlc-sandbox && git init
aidlc config --harness claude && aidlc doctor
```

`aidlc config` writes its files (`aidlc/` and `.claude/`) into this folder.

For us, `aidlc config` printed `configured ... for Claude Code 2.11.0; next: open Claude Code in this project ...` and `aidlc doctor` ended with:

```text
0 problems, 4 warnings.
Warnings are advisory - if everything works, ignore them.
```

**c. Run it.** Start Claude Code in that folder (`claude`; if it was already open there, type `/exit` and start it again). Then, in Claude Code:

```text
/aidlc Plan a tool that turns my weekly sales spreadsheet into a one-page summary
```

It asks the trust question for this new folder: choose **Yes, I trust this folder**. Say Yes to its prompts in this throwaway folder.

**First it asks how big a process you want.** Ours offered a table of ready-made plans:

```text
| Plan       | Size      |
| poc        | 4 stages  |
| bugfix     | 5 stages  |
| express    | 6 stages  |
| classic    | 14 stages |
| mvp        | 19 stages |
| feature    | 29 stages |
| enterprise | 29 stages |
```

(The real table has a few more rows.) That's the difference in one picture: AI-DLC is a process you size to the job, from a four-stage proof of concept to a 29-stage enterprise project. Reply:

```text
poc
```

**Then it writes its questions into a file** and asks how you want to answer them. Choose **1. Guide me**, so it asks them here one at a time. Ours had four, each with lettered choices. The first was:

```text
Q1. What is the main pain with the weekly sales spreadsheet today, and why tackle it now?
A. Writing the weekly summary by hand takes too long
B. The spreadsheet is too detailed for the people who need the headline numbers
...
```

Answer them with a letter each.

**Then you reach the first gate.** It lists what it took from your answers and asks:

```text
Does this all look correct before I generate the artifact?
1. Looks correct
2. Request changes
3. Other
```

That's an approval gate: nothing is written until you say so. **Stop here.** Type `/exit`.

**What to notice.** Ask Claude Code nothing more. In your terminal, type `ls aidlc` and `ls .claude`: AI-DLC has already filled this folder with its own records and settings, before any plan exists. Write one sentence: who is this much process for?

When you're done: `cd ~ && rm -rf ~/aidlc-sandbox ~/planning-sandbox` (in your terminal). The `aidlc` command stays in `~/.local/bin`; to remove it, see AI-DLC's README. On an Intel Mac the AI-DLC installer may fail; if it does, skip this optional part.

### 10. Check it worked

You're done with **part 1** when:

- `https://github.com/uvu-mgmt4940r-s27/semester-project-yourusername` exists and is marked **Private**, in the course organization, with **your** username at the end of its name.
- Your "Add project plan" pull request's page on GitHub shows it was merged. (The exact label may differ.)
- `PLAN.md` is on `main`, on GitHub and in `~/semester-project` on your laptop, with all seven headings, in order.
- You've noted the three hardest `/grill-me` questions and your answers.

You're done with **part 2** when:

- Obsidian shows your tickets on the board, all in **todo**, and you've read each one.
- `/plain-english PLAN.md` works, with at least one change of your own in the skill, and its pull request is merged. (You don't hand the skill in. You'll use it all term.)

The [assignment](assignment.md) covers part 1: the repo's address, a screenshot, the merged PR's address and your three hardest questions. Part 2 has nothing to hand in.

## Troubleshooting

| What you see | What to do |
|---|---|
| The board in Obsidian is empty | Wait a few seconds, then click **Board** again. Still empty? Open the `tickets` folder: each note must start with the three `status` lines from step 7d. |
| The board has a fourth column, or a ticket is missing | That ticket's status isn't exactly `todo`, `doing` or `done`. Open the ticket and fix its status. |
| Windows: Claude Code can't find the vault folder | Check your Windows user name with `ls /mnt/c/Users`, then check the vault is inside it: `ls /mnt/c/Users/yourname`. Start Claude Code again with that address (step 7c). |
| `/plain-english` isn't in the list when you type `/plain` | Type `/reload-skills`. Still missing? Check the file is at `.claude/skills/plain-english/SKILL.md`, with that exact name, and that it starts with a `---` line. |
| `/grill-me` isn't in the list when you type `/grill` | Type `/reload-plugins`, then try again. Still missing? Type `/mattpocock-skills:grill-me`. Still missing? In your terminal, type `claude plugin list` and check `mattpocock-skills` is there and enabled; if not, do step 5a again. |
| `Plugin "mattpocock-skills" not found in marketplace "claude-plugins-official"` | Add the official marketplace first: in your terminal, `claude plugin marketplace add anthropics/claude-plugins-official`, then install again (step 5a). (It may also suggest `marketplace update`; use `marketplace add` as here.) |
| The `/plugin` screen asks where to install | Choose **Install for you (user scope)**, not project scope. |
| In plan mode, Claude asks to edit or create a file in your project folder | Choose **No**. Check the bottom line says `plan mode on`. Plan mode shouldn't edit files until you approve a plan. |
| You approved the plan by mistake, and Claude is building | Press `Esc` to stop it. Choose **No** to any edit prompt. Approving switches the mode, so press `Shift + Tab` until the bottom line says `manual mode on`. Then ask: "What files did you create or change? Don't change anything else." If it made changes you don't want, ask in office hours before you delete anything. |
| The grilling goes on and on | Type `Stop grilling, summarise the decisions so far`. If it keeps opening new topics round after round, the piece you picked is probably still several pieces: go back to "Start with one piece" in step 2. |
| It answers its own questions, or decides for you | Tell it: "The decisions are mine. Ask me, with your recommendation." |
| Claude asks to edit a file during the grilling | Choose **No**. `/grill-me` writes no files. You write `PLAN.md` in step 6. |
| `gh repo create` shows `--public`, or no `--private` | Choose **No** and say: "It must be private." |
| The repo is public | On github.com, open the repo, then **Settings**. In the **Danger Zone** at the bottom, click **Change visibility**, choose private, and follow the confirmation steps until you click **Make this repository private**. |
| `gh repo create` says you can't create a repository in `uvu-mgmt4940r-s27` | You haven't joined the organization yet, or `gh` signed in before you joined. Accept the invitation at <https://github.com/uvu-mgmt4940r-s27> and try again. If it still fails, tell your instructor: the organization may need a setting changed on their side. |
| The repo was made under your own username, not in the organization | On github.com, open the repo, then **Settings**. In the **Danger Zone**, click **Transfer**, choose `uvu-mgmt4940r-s27` as the new owner and give it the name `semester-project-yourusername`. Then ask Claude Code: "Point origin at https://github.com/uvu-mgmt4940r-s27/semester-project-yourusername and check it with git remote -v." |
| The repo is under the wrong GitHub account | Type `/exit`, then in your terminal `gh auth logout`. Sign out of github.com in your browser (or use a private window) and sign in with your own account. Then `gh auth login` (lesson 2 step 11), start `claude` in `~/semester-project` again, and ask it to create the repo again. Tell your instructor about the repo on the wrong account. |
| `gh repo create` says `Name already exists on this account` | The repo already exists in the organization. Open `https://github.com/uvu-mgmt4940r-s27/semester-project-yourusername` and check it's **Private**. Then ask Claude Code: "Connect this folder to my existing private GitHub repository uvu-mgmt4940r-s27/semester-project-yourusername as origin and push main, instead of creating a new one. Don't force-push." Say **No** to any prompt with `--force`. |
| `PLAN.md` was committed on `main`, not on `add-plan` | Don't undo it, and say **No** to `reset --hard` or `--force`. Ask Claude Code to push `main`. Then make your next change to `PLAN.md` (for example, answer one open question) on a new branch and through a pull request, as in step 6, and hand in that PR. |
| `PLAN.md` has headings missing or in a different order | Ask Claude Code: "Rewrite PLAN.md with exactly these seven headings, in this order: ..." and paste the outline from step 6. |
| `! [rejected]        main -> main (fetch first)` | You merged on GitHub and didn't pull. Ask Claude Code: "Pull the latest changes from GitHub as a merge (git pull --no-rebase --no-edit), then push again. Don't reset or force-push." |
| `aidlc: command not found` | Close your terminal and open it again, then try again. On Windows, check you're in the **Ubuntu window**, not PowerShell. |
| You tried Superpowers or AI-DLC in your project repo, or Superpowers started brainstorming there (new files under `docs/superpowers/`) | Ask Claude Code: "Show me git status." Don't commit those files. Ask in office hours how to remove them safely. To stop Superpowers starting by itself in this lesson, remove it (step 9, the Superpowers activity, part d). |
