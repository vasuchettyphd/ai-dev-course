# Lesson 2 assignment: Setting up Claude Code, git and GitHub

## What to do

Follow the [lesson 2 README](README.md) on your own laptop. The assignment has two parts, one for each part of the lesson, and you hand them in together.

### Part 1: Claude Code

Collect four things.

**(a) Installed.** A screenshot of your terminal after you run `claude --version`, showing the version number followed by `(Claude Code)`.

**(b) First session.** A screenshot of your first session showing a permission prompt: the moment Claude Code asks you to approve creating `hello.md` (or another action). The choices (Yes, No and so on) should be visible.

**(c) Your CLAUDE.md.** Copy and paste the text of `~/my-first-project/CLAUDE.md`, including your three preferences. To get the text, open the folder as in step 4j of the README (`open .` on a Mac, `explorer.exe .` on Windows) and open `CLAUDE.md` in a text editor (if it asks which app to use, pick TextEdit on a Mac or Notepad on Windows), or ask Claude Code "Show me the contents of CLAUDE.md" and copy it from the terminal.

Make the preferences **meaningful**: specific, and about how you want Claude Code to work with you (how you like explanations, what it must check with you first, how long answers should be). Filler like "Be helpful" or "Do a good job" doesn't count. The README's examples are fine; your own are better.

**(d) One short paragraph** on the permission prompt: which prompt you saw (what did Claude Code want to do?), what you chose, and why. Would you have chosen differently if it had wanted to delete a file, or work outside your project folder?

Never include a password, an API key or your sign-in code in a screenshot. If one is visible, crop it out.

### Part 2: Git and GitHub

Collect three things.

**(a) Your private repo.** The address of your GitHub repo, for example `https://github.com/yourusername/my-first-project`, and a screenshot of the repo's main page on github.com showing the **Private** label next to its name. It must be **private**, and `vasuchettyphd` must be added as a collaborator (step 16 of the README). Your instructor accepts the invitation from the email GitHub sends, then checks the repo. Don't make the repo public.

**(b) A merged pull request.** The address of a pull request in that repo that you merged into `main`, for example your `add-goals` PR from step 14. Its title should say what changed, and its description should say what changed and why, in a sentence or two. If Claude Code's first title or description was vague, edit them on GitHub before you hand in.

**(c) A short reflection, one paragraph.** When would you use a branch? Describe one real situation from your project, studies or work where you'd make a change on a branch and a pull request instead of changing `main` directly. Say what could go wrong without the branch, and how you would undo a bad change once it was committed.

Never put a password, a sign-in code or a token in your hand-in.

## What to hand in

- One document with both parts. Part 1: the two screenshots, the text of your CLAUDE.md and your paragraph. Part 2: the repo address, the screenshot showing **Private**, the pull request address and your paragraph.

Submit it the way your course site says.

Due at 11:59 p.m. on the Tuesday after the session that finishes this lesson (Wednesday if that Monday is a university holiday, and after the break if a break comes first): the [schedule](../../README.md#schedule) has the planned date, and the course site has the real one. The [late work rule](../../README.md#due-dates-and-late-work) and the [AI policy](../../README.md#ai-policy) apply.

## Rubric

| Criterion | Points |
|---|---|
| Part 1: Claude Code is installed and running: 2 points for the `claude --version` screenshot, 2 points for the permission prompt screenshot | 4 |
| Part 1: CLAUDE.md with three meaningful preferences (specific, about how Claude Code should work with you, not filler) | 3 |
| Part 1: The permission paragraph shows you understood what you approved | 3 |
| Part 2: The repo exists and the screenshot shows it is private (2 points), and `vasuchettyphd` is added as a collaborator (2 points) | 4 |
| Part 2: A merged pull request with a sensible title and a description that says what changed and why | 3 |
| Part 2: The reflection describes a real situation for a branch, what could go wrong without it, and a safe undo | 3 |
