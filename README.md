# AI Development Course

A hands-on course at Utah Valley University on building useful tools with AI, for students with little or no coding experience. You'll learn how modern AI works, set up Claude Code, and spend the semester building a small AI-powered tool of your own: planning it, building it, reviewing it, running it, then adding AI features and measuring how well they work.

## Get the course

**Open the lessons in your browser.** Every lesson is a page on GitHub: find it in the [schedule](#schedule) below and click it. That is all you need for the first few sessions, on a Mac or on Windows, with nothing installed.

**A copy on your laptop is optional until lesson 6**, which walks you through it ([step 3b](lessons/06-reviewing-code/#3-make-the-three-reviewers)). If you already use git:

```bash
git clone https://github.com/vasuchettyphd/ai-dev-course.git
cd ai-dev-course
```

The material comes in 14 lesson folders. Follow each lesson's README, one step at a time. Class sessions are 2.5 hours, so some sessions cover two lesson folders: the schedule below says which.

## Costs

**Nothing to buy.** Your instructor provides both things the course needs:

- **A seat on the class's Claude team**, which includes Claude Code. You join with your UVU email address ([lesson 2, step 1](lessons/02-setup/#1-join-the-classs-claude-team)).
- **A space of your own in the class's API account, with a small monthly limit**, used in lessons 9 to 14 (and the optional Wordle agent) when your own code calls a model. Each call costs a fraction of a cent. You create your own key in it in lesson 9.

Already paying for your own Claude Pro or Max plan? You can use that for Claude Code instead of a class seat: tell your instructor before the second class. And if you often run out of usage on the class seat, the way to get more is your own plan, at your own cost.

Lessons 9 to 12 each also have a `gemini.md` page, the same lesson on Google's free tier (18 or older), for anyone whose instructor puts them on it.

[Tools and versions](TOOLS.md) lists every add-in the lessons install, the version each was tested with, and why we trust it. You may use newer versions (your instructor usually does), but a screen may then differ from the page.

Some advanced topics need their own API key and credit, which the class's account doesn't cover; the table under Advanced topics says which. Keep API keys in a `.env` file: the course's `.gitignore` keeps `.env` files out of commits.

## Before the first class

A laptop running macOS 15 (Sequoia) or later, or Windows 10 (version 2004 or later) or Windows 11, with at least 4 GB of memory, where you can install software: you need administrator rights on both Mac and Windows. Chromebooks won't work.

Bring the laptop to the first class, and do one thing **before** it:

1. **Join the class's Claude team**: accept the invitation sent to your UVU email address ([lesson 2, step 1](lessons/02-setup/#1-join-the-classs-claude-team)). You use it in the first class to build a small tool in your browser. The free plan has no Claude Code.

### Before the second class

The second class sets up almost everything you need for the semester, so do these things **before** it. Each takes a few minutes, but some need waiting time you don't want to spend in class:
2. **Install VS Code**, the free editor you'll do all your work in ([lesson 2, step 2](lessons/02-setup/#2-install-vs-code)).
3. **Windows only: install WSL** the day before class ([lesson 2, step 3, parts a to d](lessons/02-setup/#3-windows-only-turn-on-ubuntu-and-connect-vs-code-to-it)). It needs a restart and can take a while. Stop once you have created your Ubuntu username and password; we connect VS Code to it and install Claude Code together in class.
4. **Create a GitHub account and verify your email address** ([lesson 2, step 8a](lessons/02-setup/#8-create-a-github-account-and-join-the-class-organization)). The verification email can take a few minutes. Then send your instructor your GitHub username, on the accounts form on the course site: they use it to invite you to the course's organization on GitHub, where your project will live.
5. **Mac only: install Apple's developer tools.** Open VS Code, choose **Terminal > New Terminal** in the menu, type `xcode-select --install` and press Enter, click **Install**, and wait until it says the software was installed. It's a large download you don't want to wait for on campus wifi. If it says the tools are already installed, you're done.

## Schedule

Spring 2027, Thursdays, 2.5 hours a session. This table is the plan. The class moves as fast as it's ready to, so a session may cover more or fewer lessons than the table says, and we may reach the advanced topics sooner. The course site has the current plan and the real due dates.

| Session | Date | In class | Lessons | Planned due date (11:59 p.m.) |
|---|---|---|---|---|
| 1 | Jan 14 | What AI is, then build your first business tool in the browser | [1. What AI is](lessons/01-what-is-ai/) | Lesson 1: Wed Jan 20 |
| 2 | Jan 21 | Setup: VS Code, the terminal, Claude Code and its permission prompts | [2. Setting up Claude Code, git and GitHub](lessons/02-setup/) part 1 (steps 1 to 7) | |
| 3 | Jan 28 | Git and GitHub, your first repo and pull request, then the plan, build, review workflow | [2. Setting up Claude Code, git and GitHub](lessons/02-setup/) part 2 (steps 8 to 16; do step 8 at home first), [3. The agentic AI workflow](lessons/03-agentic-workflow/) | Lessons 2 and 3: Tue Feb 2 |
| 4 | Feb 4 | Choose and plan your project | [4. Planning a project](lessons/04-planning/) part 1 (steps 1 to 6) | Lesson 4: Tue Feb 9 |
| 5 | Feb 11 | Tickets and skills, then build the first version, with time in class to start the build | [4. Planning a project](lessons/04-planning/) part 2 (steps 7 to 9; do step 7a at home first), [5. Building with AI](lessons/05-building-with-ai/) | Lesson 5: Wed Feb 17 |
| 6 | Feb 18 | Review your build with three reviewers and fix what they find | [6. Reviewing code](lessons/06-reviewing-code/) | Lesson 6: Tue Feb 23 |
| 7 | Feb 25 | Run it in Docker, then the midterm peer demo | [7. Running what you build](lessons/07-running-with-docker/), [8. Debugging with AI, and midterm check-in](lessons/08-debugging/) | Lessons 7 and 8: Tue Mar 2 |
| 8 | Mar 4 | Add an AI feature | [9. Calling a model from code](lessons/09-calling-a-model/) | Lesson 9: Tue Mar 9 |
| 9 | Mar 11 | Search your own documents by meaning | [10. Embeddings and RAG](lessons/10-embeddings-and-rag/) | Lesson 10: Tue Mar 23 (after spring break) |
| | Mar 18 | No class: spring break (Mar 15 to 21) | | |
| 10 | Mar 25 | Give your feature a tool | [11. Tools, agents and MCP](lessons/11-tools-agents-mcp/) | Lesson 11: Tue Mar 30 |
| 11 | Apr 1 | Measure how well it works | [12. Evaluation](lessons/12-evaluation/) | Lesson 12: Tue Apr 6 |
| 12 | Apr 8 | Attack your own project, safely | [13. Security and responsible use](lessons/13-security-and-responsible-use/) | Lesson 13: Tue Apr 13 |
| 13 | Apr 15 | Advanced: three add-ins, then get your project ready for demo day and rehearse | [Add-ins tour](#add-ins-tour), then [14. Final demos](lessons/14-final-demos/) steps 1 to 5 | Two advanced topics, and the final project on `main` with `FINAL.md`: Tue Apr 20 |
| 14 | Apr 22 | Final demos | [14. Final demos](lessons/14-final-demos/) | The demo itself, in class |

When a session covers two lesson folders, finish whatever class didn't, in lesson order, by that session's due date. On top of class time, plan for about 2 to 3 hours of your own time a week, more after sessions 4 and 7.

## Your project

In lesson 4 you choose a small tool to build, something useful for your work, studies or a business idea. Every lesson after that you apply what you learned to it, and in lesson 14 you demo it. The class examples use a shared project, a rental property deal screener. From lesson 4 it will live in `example-project/`, with a git tag (`lesson-04` to `lesson-14`) marking its finished state at the end of each lesson.

## Grading

The course is worth 180 points.

| What | Points |
|---|---|
| Lessons 1 to 13: one assignment each, with a rubric in that lesson's `assignment.md` | 130 |
| Oral walkthrough (below) | 10 |
| Two advanced topics, 5 points each | 10 |
| Final project, lesson 14 | 30 |

When a session covers two lesson folders, both assignments are due on the same day. For the advanced grade, try two advanced topics and, for each, hand in a screenshot of it working and two or three sentences on what it did well and what it got wrong. Any two count: the ones shown in class in session 13 are fine. You don't have to wait for session 13. Do a topic whenever you have what its "You need" column lists, and hand it in then: the last week is busy with the final project, so try to have at least one done before it.

### How grading works

The lesson assignments, the advanced topics and the final project (the demo included) are graded on doing the work, not on doing it perfectly. The goal is that you learn the skills and finish each lesson, without worrying about points.

- **Turn in every part of an assignment, with real effort, and you get its points.** Each rubric describes what good work looks like, so you know what to aim for.
- **Honest mistakes come back as feedback.** If you did the work with care and something could still be better (a plan that needs sharpening, a setting that isn't quite right, a feature that doesn't work yet), you'll hear what to improve, and it won't cost you points.
- **Sloppy or low-effort work does lose points.** A one-line reflection, a part rushed through without following the lesson's steps, or work you clearly didn't check gets marked down. The rubric shows what was expected.
- **A missing part gets no points:** one that wasn't handed in, or wasn't really attempted. Really attempted means it comes from your own project, it answers what was asked, and it is more than a placeholder. Something that doesn't work yet still counts if you show what you tried. The [late work rule](#due-dates-and-late-work) and the [attendance rule](#attendance) still apply.
- **Two safety problems put that lesson's points on hold until they're fixed:** a real key anywhere in your repo's history, and a project repo that is public. Fix it (delete the leaked key in the Console and make a new one, or make the repo private), tell your instructor, and you get those points in full, with no late penalty if you fix it within a week of being told. Nobody is marked down for making the mistake; fixing it is the skill.
- **The [AI policy](#ai-policy) still applies:** hand in work from your own project and be able to explain it.

The oral walkthrough below is the one part scored on skill: you explain how you built something, in your own words, and its short rubric is how it's scored. It is a friendly conversation about your own work.

### Oral walkthrough

Once in the semester, in one of sessions 8 to 11, you spend about 3 minutes with your instructor at your laptop. You pick one merged pull request from your own `semester-project` that changed code and has a test (lesson 5 or later) and, with Claude Code closed, explain it. Four or five students go each session, during work time; the course site has the order.

| Criterion | Points |
|---|---|
| You explain in plain words what the pull request changed and why | 4 |
| You explain what one of its tests checks, and what a failure would mean | 3 |
| You answer one follow-up question about it | 3 |

If you miss your turn, make it up in office hours or at the next session. You lose 1 of the 10 points for each class session that goes by before you do it, so making it up in office hours before the next class costs nothing. A turn missed for a documented reason (see [attendance](#attendance)) is rescheduled with no penalty.

## Course policies

### Due dates and late work

Each assignment is due at 11:59 p.m. on the Tuesday after the session that finishes its lesson. The schedule above has every planned date; if the class moves faster or slower, the dates move with it, and the course site always has the real ones. The exceptions to the rule: when the Monday is a university holiday (Jan 18 and Feb 15), the work is due on Wednesday instead; lesson 10 is due after spring break (planned for Mar 23); and the final project is due the Tuesday before demo day.

Late work loses 10% of the assignment's points for each day or part of a day it's late, weekends included: 1 point a day on a 10-point assignment. After 10 days it's worth nothing. On the final project the rule applies to the project and the write-up; the demo happens in class.

### Attendance

You must be in class for session 7 (the midterm peer demo) and session 14 (final demos): both are graded on what happens in the room. If you have a documented reason to miss either one (such as illness, a family emergency or university-approved travel), tell your instructor before the session, or as soon as you can, and you'll get a make-up.

### Office hours

Mondays, 8:00 to 9:00 p.m., on Zoom, the night before most due dates. The link is on the course site. When Monday is a university holiday (Jan 18 and Feb 15), office hours move to Tuesday at the same time (Jan 19 and Feb 16), and that week's work is due on Wednesday.

### If you join late

Session 2 sets up the tools everything else depends on. If you miss session 1 or 2, catch up before you come:

1. Do everything under [Before the first class](#before-the-first-class), including the list for the second class.
2. Work through [lesson 1](lessons/01-what-is-ai/) and part 1 (steps 1 to 7) of [lesson 2](lessons/02-setup/) on your own. The pages are written to be followed without the lecture.
3. If a step won't work, come to office hours, or ask in class: some of your classmates have used these tools before and can help.

The lesson 1 assignment you missed is due with lessons 2 and 3 (planned for Feb 2), with no late penalty. There is no extension on the lesson 4 plan: it's due with everyone's (planned for Feb 9), because session 5 builds from it. If you join after session 3, talk to your instructor before you start.

### Accessibility

If you need an accommodation (for a disability, permanent or temporary, or another reason the office covers), contact UVU Accessibility Services (<https://www.uvu.edu/accessibility-services/>) as early as you can, so accommodations can be arranged in time. You can also talk to your instructor privately at any time.

### Readings

Each lesson's page lists two short readings under **Read before class**, about 12 to 25 minutes a lesson. They are about the skill and the judgment, not the technical detail, and all are free to read. They are not graded; the class discussion assumes you've read them. When a session covers more than one lesson, read each lesson's list.

### AI policy

This course is about building software with AI, so AI use is **required** for the technical work. Claude Code writes much of the code in your project; your job is to direct it, check it, and decide.

- **Code, tests, reviews and documentation:** AI use is expected. Your git commits, pull requests and `REVIEW.md` are the record of what AI did and what you decided.
- **Written reflections and `FINAL.md`:** you may ask AI to help draft, but the reflection must describe *your own* experience, decisions and evidence, and you are responsible for every claim and number in it. The lesson 14 write-up must include the section "What AI did and what I decided."
- **Never** submit work you cannot explain. Your instructor may ask you to walk through any part of your work, at any time.

## Advanced topics

Each one stands alone. Session 13 shows three add-ins from the tour below in class; everything else, the Wordle agent, Beads and dbt included, is optional, for further study.

| Topic | What you learn | You need |
|---|---|---|
| [dbt with Postgres](advanced/dbt/) | Turn raw CSV data into tested tables with dbt | Docker |
| [Run an LLM locally](advanced/local-llm-docker/) | Serve an open model in Docker (needs an NVIDIA GPU) | Docker, an NVIDIA GPU with 8 GB+ VRAM, the NVIDIA Container Toolkit |
| [Jev](advanced/jev/) | Measure where a narrow classifier is reliable (lesson 12's case study) | Python 3, an OpenRouter API key (a full run costs a few cents) |
| [Wordle agent](advanced/wordle-agent/) | Build an agent with one tool and a validator it can't fake | Python 3.10+, an Anthropic or OpenAI API key (no cost figure given, check your provider's usage page after a game) |
| [`/grill-me` and Superpowers in depth](advanced/grill-me-superpowers/) | The full rental deal screener walkthrough | Claude Code |
| [Beads](advanced/beads/) | Keep an agent's task list across sessions (optional in lesson 5) | Python 3.10+, git, Claude Code (about $1-2 of model usage) |
| [Art with code](advanced/art-with-code/) | How Claude makes pictures with code, shaders and a mouse, and whether the antialgorithm skill makes it more creative | A browser, git, Python 3, Node.js (for one step), Claude Code (about $1-2 per pair for the class exercise) |

### Add-ins tour

Seven add-ins for Claude Code: five are skills, and SolidCraft and xerj are MCP servers that come with skills. In session 13 your instructor demonstrates three of them (Security audit, Ponytail and Archify), and you try one or two yourself. Each folder has its own demo and stands alone, so do them in any order. Security audit, Anatomy and Archify need Node.js 22.20 or later, which you may not have: lesson 5 installs it only if Claude chose Node for your project. Check with `node --version`, and if it's missing or older, follow [lesson 5, step 3d](lessons/05-building-with-ai/#3-pick-your-tools) before you try one of them.

| Topic | What you learn | You need |
|---|---|---|
| [Security audit](advanced/security-audit/) | Run Cloudflare's security-audit skill on a deliberately leaky app and grade it against an answer key | git, Node 22.20+, uv or Python 3.10+, Claude Code (about $2 of model usage) |
| [Ponytail](advanced/ponytail/) | Make the agent write less code, and measure whether it did | Python 3.10+, git, curl, Claude Code (about $0.30) |
| [SolidCraft](advanced/solidcraft/) | Design a parametric 3D part by talking to a CAD app over MCP, then export STL and STEP | Linux or WSL (macOS untested), git, curl, Claude Code (about $0.35) |
| [Anatomy](advanced/anatomy/) | Explain an idea as an interactive isometric machine figure | git, Node 22.20+, Claude Code, Chrome optional (about $1.30) |
| [xerj](advanced/xerj/) | Give the agent a local search engine and memory over MCP, and compare it with plain grep | Linux, macOS or WSL, git, curl, Claude Code (under $0.50) |
| [graphify](advanced/graphify/) | Turn a project into a knowledge graph the agent can query | git, uv, Claude Code (about $0.80) |
| [Archify](advanced/archify/) | Generate architecture, sequence and workflow diagrams from code or a plain description | git, Node 22.20+, Chrome or Chromium (inside Linux on WSL), Claude Code (about $0.90) |

## History

The advanced tutorials started as separate repositories and keep their full commit history here. Run `git log --graph --oneline` to see each tutorial's original commits join the course.
