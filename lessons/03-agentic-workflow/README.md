# Lesson 3: The agentic AI workflow

**Goal:** understand the loop you'll use for the rest of this course (plan, build, review), know what the agent does and what you do at each stage, and run the whole loop once on a tiny change.

**Why it matters for your venture:** An agent can write a feature in minutes, so typing speed is no longer what holds you back. What holds you back is choosing the right thing to build and catching what is wrong with it. Founders who skip the plan or the review move fast in the wrong direction.

**Read before class** (about 25 minutes in all):

- [Claude Code: best practices for agentic coding](https://www.anthropic.com/engineering/claude-code-best-practices), Anthropic, about 15 minutes (read the workflow sections; skim the rest).
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic, about 10 minutes (read the first half, on what an agent is).

**Time:** plan for about 45 minutes (an estimate). **Cost:** nothing beyond your Claude plan.

**Tested with:** This lesson is new (written 25 December 2026) and its steps are being tested. They reuse things you did in lesson 2: the permission modes from step 4, and the branch, pull request and merge loop from step 14.

## Before you start

You need lesson 2 done: Claude Code signed in, your practice repo `~/my-first-project` on GitHub, and `gh auth status` showing your own username.

### A chatbot answers. An agent acts.

In lesson 1 you saw that a language model writes one likely word after another. On its own it can only produce text.

An **agent** is that same model working in a loop with **tools**:

1. **Look:** it reads your files, or the result of the last thing it did.
2. **Act:** it edits a file or runs a command.
3. **Check:** it reads what happened, and decides what to do next.

It goes round that loop until the job is done or it needs you. The program that gives the model its tools and asks your permission is called the **harness**. Claude Code is a harness.

**Agentic** just means "done by an agent": you describe the result you want, and the agent works out the steps.

### You are the product manager now

Software companies already build things in stages, with a hand-off between each:

1. A **product manager** decides what to build and writes it up as **tickets**: small, clear pieces of work.
2. **Developers** each take a ticket and build it.
3. **Reviewers and testers** check the work before it goes in. A developer's work is always read by someone else.
4. The manager **signs off**, and it ships.

With agents the process is the same. The team is what changed:

| Step | In a software company | With agents |
|---|---|---|
| Decide what to build | A product manager writes tickets | **You** write the plan and split it into tasks |
| Build it | Developers take a ticket each | An **AI dev team**: one agent per task |
| Check it | Other developers review, testers test | An **AI review team**: fresh agents read the change |
| Ship it | The manager signs off | **You** read the review, decide and merge |
| Time for one feature | Days to weeks | Minutes to hours |

So your seat is the product manager's. You write the tickets, the AI dev team builds them and hands them to the AI review team, and the result comes back to you. You don't need to be able to write the code. You do need to say clearly what you want, and to judge what comes back. Those are the two jobs no agent can take from you.

The time figures are a rough guide, not a measurement: a small feature that takes a team days can take an agent minutes, but checking it still takes you real time.

### The workflow: plan, build, review

An agent that is simply told "build my app" will build something, fast. It may not be what you wanted, and it may be wrong in ways you cannot see. So people who build with agents work in three stages, and you will too:

| Stage | The agent | You | What is left behind | Lesson |
|---|---|---|---|---|
| **Plan** | reads, asks questions, proposes a plan | decide what to build, and what to leave out | a written plan (`PLAN.md`) | 4 |
| **Build** | writes the code and its tests on a branch, and runs them | approve each step, and keep the change small | a branch and a pull request | 5 |
| **Review** | a fresh agent reads the change and lists problems | decide what to fix, then merge | review notes and a merged pull request | 6 |

Then you run what you built (lesson 7), fix what breaks (lesson 8), and go round again with the next small change.

### What goes wrong when you skip a stage

- **No plan:** the agent fills the gaps with guesses. You get a working version of the wrong thing.
- **No small steps:** one huge change that nobody, you included, can read. You end up approving it without understanding it.
- **No review:** bugs, made-up details and leaked passwords go straight into your product. Lesson 1 showed why: the model writes what is likely, not what is true.

### Why the reviewer must be fresh

The agent that wrote the code is the worst one to check it. It has the same blind spots it had while writing, and its long conversation is full of its own reasoning. A **fresh** session has none of that. It reads the change the way a stranger would. In lesson 6 you'll use three fresh reviewers at once.

### Your job changes

You are no longer the typist. You are the person who **decides** (what to build, what to leave out, what to fix) and the person who **checks** (does the plan make sense, does the change do what it says). Those two jobs are what the rest of this course trains.

## Steps

> **Being tested:** These steps are new and have not yet been run on real laptops. If something looks different, tell your instructor.

You'll run the whole loop once, on a change small enough to read in a minute: a file listing the three business ideas you starred in lesson 1.

### 1. Plan

**a.** In your terminal, type `cd ~/my-first-project` and then `claude`.

**b.** Press `Shift + Tab` until the bottom line says `plan mode on`. In plan mode Claude Code reads and thinks, and does not change your files.

**c.** Type this, with your own three ideas:

```text
I want to add a file called ideas.md that lists my three business ideas: [idea 1], [idea 2], [idea 3]. Each idea gets a heading, one sentence on who would use it, and one sentence on why they would pay. Plan it. Don't write anything yet.
```

**d.** Read the plan it shows. Change one thing about it: ask for a different order, a shorter file, or an extra line. This is you **deciding**.

**e.** When it asks whether to go ahead, pick the choice that says **No** or that keeps planning, and press `Shift + Tab` until the bottom line says `manual mode on`. You'll build in the next step, on a branch.

### 2. Build

Type:

```text
Make a branch called add-ideas. Create ideas.md as we planned. Commit it, push the branch and open a pull request.
```

Read each permission prompt and answer plain **Yes**, as in lesson 2. When it finishes, it prints the pull request's address. Keep it.

### 3. Review, with fresh eyes

**a.** Type `/clear`. This wipes the conversation, so the next thing Claude Code reads is the change itself, not its own earlier reasoning.

**b.** Type:

```text
Review the pull request for the add-ideas branch. Read what changed. List anything wrong, unclear or missing. Don't change anything.
```

**c.** Read its list. Pick **one** point. Either ask it to fix that point and push the fix, or decide it isn't worth fixing and write down why. This is you **deciding** again.

### 4. Merge

Open the pull request's address in your browser, read **Files changed**, then merge it as in lesson 2 step 14. Back in Claude Code, type:

```text
Switch to main and pull the latest changes from GitHub.
```

### 5. Write down who did what

For each of the three stages, write one line: what the agent did, and what you decided. You'll hand this in.

## Check it worked

You're done when:

- `ideas.md` is in `~/my-first-project` on the `main` branch, with your three ideas.
- Your `add-ideas` pull request shows as merged on GitHub.
- You have three lines saying what the agent did and what you decided at each stage.

The [assignment](assignment.md) asks for the plan, the merged pull request and a short paragraph. Next lesson, [Planning a project](../04-planning/), you slow the first stage right down: you choose your project for the term and plan it properly.

## Troubleshooting

| What you see | What to do |
|---|---|
| Claude Code starts writing `ideas.md` during step 1 | You weren't in plan mode, or you approved the plan. That's fine: say "Stop. Put this on a branch called add-ideas instead of main", then carry on from step 2. |
| The bottom line never says `plan mode on` | Keep pressing `Shift + Tab`: the modes go round in a circle. Or type `/plan` followed by your prompt. |
| `gh: command not found`, or it can't push | Lesson 2 isn't finished on this laptop. Do lesson 2 steps 10 to 13 first. |
| The review says everything is perfect | Ask a sharper question: "What would a customer find confusing in ideas.md?" A review that finds nothing usually wasn't asked much. |
| After `/clear` it doesn't know what `add-ideas` is | That is the point of `/clear`. It will look: it reads the branch and the pull request for itself. |
