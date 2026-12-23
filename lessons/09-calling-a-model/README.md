# Lesson 9: Calling a model from code

**Goal:** make your own program call an AI model. You'll get an API key and keep it safe, make a first call and work out what it cost, learn the settings that make a model's answers dependable, and add one AI feature to your project that still works when there's no key, merged through a pull request.

**Why it matters for your venture:** When your product calls a model, every use costs money and depends on a key. You need to know the cost per use and keep the key safe before you set a price.

**Read before class** (about 12 minutes in all):

- [API key best practices](https://support.claude.com/en/articles/9767949-api-key-best-practices-keep-your-keys-safe-and-secure), Anthropic, about 7 minutes (skim the code).
- [Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens), OpenAI, about 5 minutes (another company's models, but tokens work the same way).

**Time:** about 30 minutes before class to set up your account and key (step 2), then plan for about 2 to 3 hours of your own time (an estimate) for the rest. **Cost:** nothing to you. Your program's calls are paid from your instructor's API account, inside a small monthly limit set for you (step 2c); this lesson's calls cost a fraction of a cent each (step 1 shows how to work it out).

**Tested with** (12 October 2026; these are the versions tested, yours may be newer):

- The official Python package `anthropic` 1.13.0 (released 9 October 2026; it needs Python 3.10 or newer), installed in a virtual environment with Python 3.12.3 on Ubuntu 24.04 Linux (in a container).
- The model `claude-haiku-5-5` (Claude Haiku 5.5), at $0.10 per million input tokens and $0.50 per million output tokens (<https://platform.claude.com/docs/en/about-claude/pricing>, read 12 October 2026). Model names and prices change: check that page on the day you start.
- The deal screener example's new "paste the listing" step and its 92 offline tests, with Python 3.14.4 and, in a container, Python 3.12.
- Real calls to `claude-haiku-5-5`, made on 12 October 2026 with a workspace key (step 2d), from Python 3.12 in a container: the first-call and structured-output programs below, and the deal screener's listing step. The replies, token counts and costs shown below are from those runs; yours will differ a little. Steps 3 and 4, the deal screener and Docker were also run in Windows (WSL, Ubuntu 26.04, Python 3.14.4) on 29 October 2026, and step 5 in a signed-in Claude Code session there. **Being tested:** every step in the Claude Console, everything on GitHub (including step 5's pull request), and the Mac steps not listed in the next bullet.
- On 23 December 2026, on an Apple chip Mac (macOS 27.2), without a key: a virtual environment and `pip install anthropic==1.13.0` work on Python 3.15.3; on Apple's Python 3.9.6 pip finds no such version, as the page warns; the deal screener's offline tests pass (lessons 9 to 13), and `google-genai` 2.30.0 and `mcp` 2.3.0 install cleanly. With a key, the same day: `first_call.py` ran (26 input tokens as below; 58 output tokens against 56 below), `structured.py` gave the same answer and token counts as below, and the deal screener's listing step worked as described. Not run on a Mac yet: loading the key from `.env`, the Docker runs and the Console screens.

## Before you start

You need:

- Lessons 5 to 8 done: version 1 of your project merged into `main` of your **private** `semester-project` repo, your tests passing, and your lesson 7 `Dockerfile` merged.
- Superpowers (lesson 5), your lesson 6 reviewers in `.claude/agents/`, and Docker Desktop (lesson 7).
- Python 3.10 or newer for step 3 (step 3a shows how to check). On a Mac, Apple's own Python is often 3.9, which is too old for the `anthropic` package.
- Your invitation to the class's API account accepted (step 2a). It goes to your UVU email address before class.
  Your instructor may instead put you on the [Gemini path](gemini.md): the same lesson with Google's free tier.
- `gh` signed in to **your** GitHub account, and Claude Code signed in with your Claude account.

"Your terminal" means **Terminal** on a Mac and the **Ubuntu window** on Windows, as in lessons 2 to 8. Every command below says where to type it: **in your terminal**, **in Claude Code**, or **in a text editor**. On Windows, nothing in this lesson goes in PowerShell.

### How you'll work this lesson

As in lessons 5 to 8, you ask Claude Code in plain English, and this README shows **the prompt**, **what Claude Code will probably do**, and **what to check**. The git rules still apply: make the branch first (step 5a), never change `main`, plain **Yes** for git commands, and finish with a pull request.

This lesson adds **the key rules**. Read them now; every step depends on them.

> **The key rules**
>
> 1. **You** put your key in a file called `.env`, with a text editor (step 2d). Never paste a key into Claude Code, a chat, an email, a screenshot, a commit or a pull request.
> 2. Before your first commit in a folder that has a `.env`, check git ignores it: `git check-ignore .env` must print `.env`.
> 3. Your program reads the key from the environment and never prints it, not even in an error message.
> 4. Docker gets the key when the container starts (`--env-file .env`). The key never goes into the image.
> 5. Know your monthly **spend limit** before your first call (step 2c).
> 6. If a key leaks, **delete it in the Console first** (step 2f), then clean up.

What to answer in this lesson:

| Claude asks to | Choose |
|---|---|
| Create or edit your project's code and tests on your `ai-feature` branch | **Yes** |
| Create `.env.example` (a sample file with a fake key in it) | **Yes** |
| Put your key in any file, or show it on screen | **No**. Type: "Never read or print .env. Read the key from the environment." (Claude Code reads files in your project **without asking**, so step 5b adds a rule that blocks it from reading `.env` at all.) |
| Write the key, or anything starting `sk-ant-`, into your code | **No** |
| A test that calls the real API every time the tests run | **No**. Type: "Tests must use a fake model. Make the live test run only when I ask for it." |
| `pip install` inside your project's `.venv`, or `npm install` for a Node.js project | **Yes**, after you check the package name is the official one (step 5) |
| Run your tests, or `git status`, `git log`, `git diff` | **Yes** |
| `git add`, `git commit`, `git push` on your `ai-feature` branch, `gh pr create` | plain **Yes**, after `git status` shows no `.env` |
| Anything that changes `main`, or `reset --hard`, `--force`, `git clean`, `rm -rf` | **No** |

## Steps

### 1. What changes this lesson

Until now, Claude Code wrote code for you. In this lesson **your own program** sends text to a model and gets an answer back. That's an **API call** (API: a way for one program to ask another for something), and it's paid for separately. Anthropic says so in plain words: "A paid Claude subscription enhances your chat experience, and the Claude API is billed separately." (<https://support.claude.com/en/articles/9876003>). So your Claude seat pays for Claude Code; the calls your program makes are paid from **API credit** in the **Claude Console**, Anthropic's site for developers. In this course the credit belongs to your instructor's account, and you get a space in it with a spending limit.

You pay per **token**. A token is a piece of text, often part of a word. Every call has:

- **input tokens**: everything you send (your instructions and the text);
- **output tokens**: everything the model writes back.

Prices are per **million** tokens (MTok), and output costs more than input. For `claude-haiku-5-5`, the model this lesson uses: **$0.10 per million input tokens and $0.50 per million output tokens**.

**A worked example** (example numbers, to show the arithmetic): a call that used 500 input tokens and 200 output tokens costs

```text
500 x $0.10 / 1,000,000  =  $0.00005
200 x $0.50 / 1,000,000  =  $0.00010
total                    =  $0.00015
```

That's fifteen thousandths of a cent. Calls are cheap; mistakes like a loop that calls the model thousands of times are not. That's why there's a spend limit.

Every reply tells you exactly how many tokens it used, so you never have to guess (step 3d).

### 2. Get a key safely (before class)

> **Being tested:** the Console steps below follow Anthropic's pages, read on 12 October 2026. The Console's buttons may look a little different.

**a. Accept the Console invitation.** Your instructor invites your **UVU email address** to their organization in the Claude Console. Open the invitation email (it lasts three weeks) and accept it, or go to <https://platform.claude.com> and sign in with your UVU address. This is a different account from your Claude seat, even though the email is the same.

**b. Nothing to buy.** The credit belongs to your instructor's organization. You never enter a card, and you can't buy credit or turn on **auto-reload** (which "purchases additional credits automatically when your balance falls below a threshold you set").

**c. Know your spend limit.** Your instructor made a **workspace** for you (a separate space inside the organization, named after you) with a small monthly limit of about $5. If your program ever reaches it, Anthropic refuses further calls with "You have reached your specified workspace API usage limits" until the next month, or until your instructor raises it. The whole lesson costs a few cents, so reaching it means something is wrong: usually a loop that calls the model over and over.

**d. Create a key and save it in `.env`.**

1. In the Console, open **Settings > API keys** (<https://platform.claude.com/settings/keys>) and click **Create key**. Name it `semester-project`, and choose an expiration that lasts past the end of the semester (30 April), such as **90 days** (Anthropic: "Expiration limits the lifetime of a leaked credential"). Set **Linked account** to yourself. For the **workspace**, choose the one named after you: a key that isn't tied to a workspace was refused in the course's test with "This API key is not scoped to a workspace" (see Troubleshooting).
2. The Console "shows the full key, which starts with `sk-ant-`, only once". Click its copy button. Don't paste it anywhere except into the file, in item 4 below.
3. In your terminal, make a scratch folder for step 3 and open a new `.env` file in a text editor:

   - **Mac:** `mkdir -p ~/first-call && cd ~/first-call && touch .env && open -e .env` opens it in TextEdit. If TextEdit shows a formatting bar, choose **Format > Make Plain Text** first.
   - **Windows (Ubuntu window):** `mkdir -p ~/first-call && cd ~/first-call && nano .env` opens the `nano` editor in the window. To paste into it, right-click, or press `Ctrl+Shift+V` (plain `Ctrl+V` often doesn't paste there).

4. Type this one line, and paste your key after the `=`, with **no spaces and no quote marks**:

   ```text
   ANTHROPIC_API_KEY=sk-ant-...your key...
   ```

   Save and close: in TextEdit, **File > Save** then quit; in `nano`, press `Ctrl+O`, `Enter`, then `Ctrl+X`. (No quote marks, because Docker's `--env-file` in step 6 would keep them as part of the key, and Anthropic would then reject it.)
5. Check the file has exactly one line, without showing the key: in your terminal, in `~/first-call`, `grep -c '^ANTHROPIC_API_KEY=sk-ant-' .env` should print `1` (the key line is there, in the right form; `0` means the line is missing, misspelt or has a space or quote mark before the key). Don't `cat` the file in class: anyone behind you can read your screen. Close the editor before you share your screen, too: the key is visible while it's open.

The key is like a password to the class's credit. If you lose it, you can't see it again: delete it and create a new one.

**e. Check git would ignore it.** `~/first-call` isn't a git folder, so there's nothing to check yet. You'll do this in your project in step 5b, before any commit.

**f. If a key leaks.** Pasted it into a chat, showed it on screen, committed it, or pushed it? **First**, in the Console, **Settings > API keys**, find the key and **Delete** it (Anthropic: "disable or delete any key you suspect has leaked"; **Disable** can be undone, **Delete** can't, and a leaked key should never come back). Then create a new key and put it in `.env`. Only then clean up the place it leaked: tell your instructor if it was committed or pushed, so you can fix the history together. Deleting the old key first matters more than cleaning up, because a pushed key can be copied within minutes.

### 3. Your first call

You'll do this in the scratch folder `~/first-call` from step 2d, not in your project, so nothing here can end up in a commit.

**a. Check your Python.** In your terminal, type `python3 --version`. The `anthropic` package needs **Python 3.10 or newer**.

- **Mac:** if it prints `Python 3.9` (Apple's own Python, from lesson 3) or lower, install a newer one from python.org exactly as in [lesson 5 step 3c](../05-building-with-ai/README.md#3-pick-your-tools), then close and reopen Terminal and check again (being tested). If you already use Homebrew, `brew install python` works too.
- **Windows (Ubuntu window):** Ubuntu 24.04 comes with Python 3.12 and Ubuntu 26.04 with Python 3.14; both are fine.

**b. Make a virtual environment and install the package.** A **virtual environment** (a `.venv` folder) is a private box of Python packages for one folder, so installing a package can't break anything else on your laptop. In your terminal:

```bash
cd ~/first-call
python3 -m venv .venv
source .venv/bin/activate
pip install anthropic==1.13.0
```

The `source` line **activates** the environment: your prompt now starts with `(.venv)`. You need to activate it again in every new terminal window (`cd ~/first-call` then `source .venv/bin/activate`). The `==1.13.0` pins the version the course tested.

The last line should end with `Successfully installed ... anthropic-1.13.0 ...` (seen in the course's test). Check:

```bash
python -c "import anthropic; print(anthropic.__version__)"
```

It prints `1.13.0`.

**On Windows (Ubuntu), if `python3 -m venv .venv` fails** with a message starting "The virtual environment was not created successfully because ensurepip is not available", Ubuntu is missing one package. On a fresh Ubuntu 26.04 (Python 3.14) it fails this way, and the message suggests `sudo apt install python3.14-venv`. Installing `python3-venv`, as below, should fix it (being tested: it needs your password, so our test didn't run it). The failed attempt also leaves a broken `.venv` folder behind. In the Ubuntu window:

```bash
sudo apt update
sudo apt install python3-venv
rm -r .venv
```

`sudo` asks for your Ubuntu password (nothing shows as you type). The `rm -r .venv` deletes **only** the broken `.venv` folder you just made, in `~/first-call`: type it exactly, with nothing added. Then run the four lines above again.

**c. Write the first program.** In your terminal, in `~/first-call`, paste this whole block and press Enter. It creates a file called `first_call.py` (the lines between `<<'EOF'` and `EOF` go into the file):

```bash
cat > first_call.py <<'EOF'
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[
        {"role": "user", "content": "In one sentence, what is a cap rate in real estate?"}
    ],
)

for block in message.content:
    if block.type == "text":
        print(block.text)

print()
print("Stopped because:", message.stop_reason)
print("Input tokens:", message.usage.input_tokens)
print("Output tokens:", message.usage.output_tokens)
cost = (message.usage.input_tokens * 0.10 + message.usage.output_tokens * 0.50) / 1_000_000
print(f"Cost: about ${cost:.6f}")
EOF
```

It's Anthropic's own first example (<https://platform.claude.com/docs/en/get-started>) with four changes: the cheaper `claude-haiku-5-5` model, a real-estate question, a loop that prints only the text blocks, and the lines at the end that show the tokens and the cost. Notice what the program does **not** contain: your key. The package reads it from the environment, from a variable called `ANTHROPIC_API_KEY` (Anthropic: "The client SDK reads `ANTHROPIC_API_KEY` automatically").

Why the `for block in message.content` loop? A reply is a list of **blocks**. Haiku 5.5 sometimes "thinks" first, and its thinking comes back as a block of its own before the answer, so the program picks out the `text` blocks instead of assuming the first block is the answer. Anthropic: "Select content blocks by their `type` field rather than by position."

**d. Run it.** In your terminal, in `~/first-call`, with `(.venv)` showing:

```bash
set -a; . ./.env; set +a
python first_call.py
```

The first line loads the key from `.env` into this terminal window, without showing it. It lasts until you close the window; in a new window, run it again. You should see a one-sentence answer, then the numbers. The course's run (yours will differ a little):

```text
A cap rate (capitalization rate) is the ratio of a property's annual net operating income to its current market value or purchase price, used to estimate the return on a real estate investment.

Stopped because: end_turn
Input tokens: 26
Output tokens: 56
Cost: about $0.000031
```

`end_turn` means the model finished its answer. Check the cost by hand with step 1's arithmetic, and check it against the Console's **Usage** page (<https://platform.claude.com/usage>) later: the Console may take a while to update.

If you see `TypeError: Could not resolve authentication method...`, the key isn't loaded: run the `set -a` line again, in `~/first-call`. Other errors: see Troubleshooting.

### 4. The settings that matter

Each change below is a small edit to `first_call.py`. Make it in a text editor (`open -e first_call.py` on a Mac, `nano first_call.py` in Ubuntu), or paste a new version with `cat > first_call.py <<'EOF'` as above.

**a. The same question, three times.** Run the program three times in a row:

```bash
for i in 1 2 3; do python first_call.py; done
```

Compare the three answers. In the course's run, two of the three were almost the same and one was longer and worded differently (56, 75 and 58 output tokens): a model picks its words with some randomness. Yours may even come out identical three times (it happened in one test run); run it a few more times to see the differences. Older models let you turn that randomness down with a setting called **temperature**. The current models don't: on Haiku 5.5, "If a request includes `temperature`, it must be `1`", and Sonnet 5.5 and Opus 5.5 reject any non-default value (<https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide>, <https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide>, <https://platform.claude.com/docs/en/models/opus-5-5/migration-guide>). The Python package doesn't even accept it: adding `temperature=0` gives `TypeError: ... got an unexpected keyword argument 'temperature'` before anything is sent. And Anthropic notes that "`temperature = 0` ... never guaranteed identical outputs" even on older models (the Opus 5.5 guide). So you can't make a model give the same words every time. Instead, you make its answers **dependable** with the four settings below, and you **check** the answer in your code.

**b. A system prompt.** The `system` setting holds instructions that apply to the whole conversation (Anthropic: "Use the top-level `system` field for instructions that apply from the start"). Add this line just below `max_tokens=1000,`:

```python
    system="You explain real estate terms to beginners. Answer in one short sentence, with no jargon.",
```

Run it a few times. The answers keep their wording differences, but they all follow the rules. A specific prompt (exactly what to do, how long, in what form) is your strongest control.

**c. `max_tokens`.** This caps how many output tokens the model may write, so it caps the cost of one call. Change `max_tokens=1000` to `max_tokens=20` and run it. In the course's run the answer stopped mid-sentence, at `A cap rate (capitalization rate) is the ratio of a`, with `Stopped because: max_tokens` and exactly 20 output tokens. Thinking counts toward this cap too ("Thinking tokens count toward `max_tokens`"), so a very small number can stop the model before it writes any text at all. Your program must check `stop_reason` and not trust a cut-off answer. Put it back to `1000`.

**d. Structured output: answers your program can read.** A sentence is fine for a person, but a program needs the answer in a fixed shape. **Structured output** makes the model answer in JSON (a standard text format for data, like `{"price": 150000}`) that follows a **schema**: a description of exactly which fields you want. Paste this into your terminal, in `~/first-call`, to create `structured.py`:

```bash
cat > structured.py <<'EOF'
import json
import anthropic

client = anthropic.Anthropic()

schema = {
    "type": "object",
    "properties": {
        "price": {"type": ["number", "null"], "description": "Asking price in dollars"},
        "bedrooms": {"type": ["number", "null"], "description": "Number of bedrooms"},
    },
    "required": ["price", "bedrooms"],
    "additionalProperties": False,
}

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    system="Pull numbers out of real estate listings. Use null for any number the listing does not state.",
    messages=[{"role": "user", "content": "Cozy 3 bed, 2 bath bungalow, now $189,000."}],
    output_config={"format": {"type": "json_schema", "schema": schema}},
)

if message.stop_reason != "end_turn":
    print("No usable answer. Stopped because:", message.stop_reason)
else:
    text = next(block.text for block in message.content if block.type == "text")
    answer = json.loads(text)
    print(answer)
    print("Input tokens:", message.usage.input_tokens, "Output tokens:", message.usage.output_tokens)
EOF
python structured.py
```

The course's run printed `{'price': 189000, 'bedrooms': 3}`, with 330 input and 20 output tokens (the schema counts as input). (This short example assumes the reply has a text block; the deal screener's code also handles one that doesn't.) The `output_config` part is Anthropic's **structured outputs** feature (<https://platform.claude.com/docs/en/build-with-claude/structured-outputs>). `null` lets the model say "the listing doesn't say" instead of guessing. Structured output fixes the **shape** of the answer, not whether it's **right**: a model can still misread a number, so your program checks the values, and a person confirms anything that matters.

**e. Choosing a model.** Anthropic's three current families (<https://platform.claude.com/docs/en/about-claude/models/overview>, prices from <https://platform.claude.com/docs/en/about-claude/pricing>, both read 12 October 2026):

| Model | ID to use in code | Price per million tokens (input / output) | Speed | Good for |
|---|---|---|---|---|
| Claude Haiku 5.5 | `claude-haiku-5-5` | $0.10 / $0.50 | fastest | high-volume tasks "such as classification, extraction, and routing" |
| Claude Sonnet 5.5 | `claude-sonnet-5-5` | $2 / $10 | fast | between the two in price and speed |
| Claude Opus 5.5 | `claude-opus-5-5` | $4 / $20 | moderate | Anthropic's general default: "If you're unsure which model to use, start with Claude Opus 5.5 for most workloads" |

Anthropic's own advice for keeping costs down: "1. Begin implementation with Claude Haiku 5.5. 2. Test your use case thoroughly. 3. Evaluate if performance meets your requirements. 4. Upgrade only if necessary for specific capability gaps." (<https://platform.claude.com/docs/en/about-claude/models/choosing-a-model>). That's what this course does. To try another model, change only the `model=` line (the printed cost still uses Haiku's prices, so work out the real cost by hand); the same call costs 20 times more on Sonnet 5.5 and 40 times more on Opus 5.5.

You may hear of **fine-tuning**: training a model further on your own examples. This course doesn't cover it, and projects like yours don't need it: a clear prompt, structured output and checks in your code go a long way.

### 5. Add one AI feature to your project

> Step 5 was run in a signed-in session on 29 October 2026 (Windows (WSL), with a test project): the deny rule, plan and build worked and nothing tried to read `.env`. **Being tested:** the pull request part. The deal screener's version of it was built and tested offline on 12 October 2026 (see "The deal screener's version" below).

**a. Make the branch first.** Open a **new** terminal window, `cd ~/semester-project`, then start `claude`. Always start Claude Code in a window where you have **not** loaded the key with `set -a`: a program started from that window, Claude Code included, would get your key. In Claude Code:

```text
Switch to main, pull the latest changes from GitHub, then create a new branch called ai-feature and switch to it.
```

Plain **Yes** to each git command. Check: ask "What branch am I on?". It should say `ai-feature`.

**b. Check git ignores `.env`, then copy your key in.** In a second terminal window:

```bash
cd ~/semester-project
git check-ignore .env
```

It should print `.env`. If it prints nothing, **stop**: in Claude Code, type "Add .env and .venv to .gitignore and commit only .gitignore on this branch.", plain **Yes**, and run `git check-ignore .env` again until it prints `.env`. Next, stop Claude Code from ever reading `.env`. Claude Code reads files in your project, and runs commands like `cat`, **without asking you** (Claude Code's permissions page lists file reads as needing no approval in your working directory), so answering No isn't enough. A **deny rule** blocks it: "To block Claude's file tools from reading a file or directory, add a `Read` deny rule for its path, such as `Read(./.env)`" (<https://code.claude.com/docs/en/permissions>). In Claude Code:

```text
Create the file .claude/settings.json with exactly this content, keeping any settings already in it, then commit only that file on this branch with the message "Block Claude Code from reading .env":
{
  "permissions": {
    "deny": ["Read(./.env)"]
  }
}
```

Plain **Yes**. Then type `/exit` and start `claude` again, so the rule is loaded. Check it: ask "Show me what is in .env." Claude Code should say it can't. In the course's test (29 October 2026, WSL) it said: "I can't show you .env. The Read tool refused because your permission settings deny access to it." Asked to run `cat .env`, it said "The shell command was denied too". (If it shows anything, stop and go to step 2f.) If Claude Code suggests typing `! cat .env`, don't: the `!` runs the command and puts your key into the conversation. The rule also covers commands like `cat .env`, but not a program that opens the file by itself, so never ask Claude to run code that prints the environment.

Only then copy the key file from step 2, without opening it:

```bash
cp -n ~/first-call/.env ~/semester-project/.env
git status
```

(`-n` means: don't overwrite a `.env` that's already there. On newer Ubuntu, `cp` may also print `warning: behavior of -n is non-portable...`: that's only a warning, the file was copied.) `git status` must **not** list `.env`. (If it does, don't commit anything: ask your instructor.)

**c. Pick one small feature.** One call to the model, one clear job, and the program still works without it. Ideas for business projects:

- **Pull fields out of pasted text**: an invoice, an email, a job ad or a listing becomes the numbers or fields your program already uses (the deal screener does this).
- **Sort something into categories**: customer comments into "praise / complaint / question", or expenses into your budget's categories.
- **Write a short plain-English summary** of a result your program already works out, such as one sentence explaining a verdict.

Pick the one that fits your project, and keep it to one call.

**d. Plan and build it with Superpowers, with the guardrails in the prompt.** In Claude Code (replace the part in angle brackets):

```text
/superpowers:writing-plans Write an implementation plan to add one AI feature to this project: <one sentence: what the feature does>. Use Anthropic's official package for this project's language, pinned to the version the course tested (for Python, anthropic==1.13.0), with the model claude-haiku-5-5 ($0.10 per million input tokens, $0.50 per million output tokens) and structured output (output_config with a JSON schema) if the answer must be read by the program. Rules: the program reads the key only from the ANTHROPIC_API_KEY environment variable (it may load .env into the environment when it starts), and you, Claude, must never open, read, print or log .env or the key; never write a key in any file; the program must still work when there is no key, no internet or the call fails, saying what happened in one plain sentence and carrying on without the feature; check stop_reason and check every value the model returns before using it; print the input tokens, output tokens and cost of each call; tests must use a fake model and never call the real API, plus one live test that runs only when I set RUN_LIVE_TESTS=1; include a test for "no key"; update the Dockerfile so it installs the package; add a .env.example with a fake key and say in the README how to set up .env. I'm not a programmer, so keep each task small.
```

Then build it as in [lesson 5 step 5](../05-building-with-ai/README.md#5-build-with-subagent-driven-development):

```text
/superpowers:subagent-driven-development Execute the plan docs/superpowers/plans/<your-plan-file>.md.
```

Answer as in the table at the top. Watch especially for:

- **No** to anything that prints `.env` or the key, or runs code that prints the environment. Type: "Never read or print .env. Read the key from the environment." (The deny rule from step 5b blocks Claude's own reads.)
- **No** to a key, or anything starting `sk-ant-`, in a file. `.env.example` may only hold a fake one like `put-your-key-here`.
- **No** to a test that calls the real API whenever the tests run.
- For a package install: Python's official package is `anthropic`; for a Node.js project it's `@anthropic-ai/sdk` (Anthropic's other official packages are listed at <https://platform.claude.com/docs/en/cli-sdks-libraries/overview>). Any other name: ask "Is this Anthropic's official package?" before answering Yes.

**e. Try it.** When the build is done, in a **second** terminal window (not the one running Claude Code), in `~/semester-project`: activate the project's `.venv` if it has one (`source .venv/bin/activate`), load the key with `set -a; . ./.env; set +a`, and run your program the way its README says. Then try it **without** a key. Your program may read `.env` by itself, so move the file out of the folder for a moment: open a new terminal window (the key is only loaded in the old one), `cd ~/semester-project`, activate the `.venv` again if it has one (`source .venv/bin/activate`), `mv .env ~/semester-project-key.env`, run your program again, then put the file back with `mv ~/semester-project-key.env .env`, even if the run went wrong, and check `ls -a` shows `.env` again. It must say there's no key and carry on. Take a screenshot of each run for your assignment: check no key is visible in them first.

**f. Run the tests, then the live test once.** In Claude Code: "Run all the tests." They must pass. To be sure they don't use your key, run them once more yourself with `.env` moved out, as in step 5e (move it out, run the tests, move it back). Then, in your terminal with the key loaded, run the live test once, the way Claude set it up (for a Python project, something like `RUN_LIVE_TESTS=1 python -m unittest`). Write down the tokens and cost each real call printed: you need three for your assignment's cost log. If the live test fails, paste its last lines into Claude Code and ask: "The live test fails with this message. Find out why without calling the real API, and fix the code, not the test." Then run it once more.

**The deal screener's version** (run live on 12 October 2026). It got an optional "paste the listing" step: `python3 -m dealscreener --listing` asks you to paste a listing's text, sends it to `claude-haiku-5-5` with a schema for the five property numbers, then shows each number for you to confirm:

```text
Purchase price ($) [from the listing: 150000]:
```

Press Enter to keep the number, or type the right one. Numbers the listing doesn't state are asked normally, the loan questions are always yours, and the maths is unchanged. With no key (no `.env` in the folder, and none loaded), it says `No API key found. Put ANTHROPIC_API_KEY in a .env file (see the README). For now, type the numbers yourself.` and carries on. Its 92 tests never touch the network. See [`example-project/README.md`](../../example-project/README.md) and [`dealscreener/extract.py`](../../example-project/dealscreener/extract.py).

### 6. Review and run

**a. Review it with `safe-and-private`.** As in lesson 7 step 5, run only that reviewer, on what changed. In Claude Code:

```text
Run the safe-and-private reviewer as a subagent on the files changed on this branch compared with main (git diff main --name-only), and on .gitignore, .dockerignore and the Dockerfile. Focus on: an API key or anything starting sk-ant- in any file tracked by git (search with git grep only, never grep -r, and never open .env); whether .env could be committed or copied into the Docker image; whether the key could ever be printed or logged, including in error messages; whether any test calls the real API by default. Do not read .env itself. Then add a section at the end of REVIEW.md, headed "## Lesson 9: AI feature review", with one table with the columns #, Label, Finding (file:line), Found by, Decision, Reason, numbering the findings A1, A2 and so on. Leave Decision and Reason empty. Do not change any file except REVIEW.md.
```

**Yes** to editing `REVIEW.md` only. Triage the findings as in lesson 6 step 5 (every Must fix is `Fix`), fix them, and commit.

**b. Run it in Docker, with the key given at run time.** In your terminal, in `~/semester-project`:

```bash
docker build -t semester-project .
docker run --rm semester-project ls -a
```

The list must **not** include `.env` (your lesson 7 `.dockerignore` keeps it out). Then run your program with the key:

```bash
docker run -it --rm --env-file .env semester-project
```

`--env-file .env` hands the key to this one container while it runs; it never goes into the image. For the deal screener the command is `docker run -it --rm --env-file .env dealscreener python -m dealscreener --listing`. Run your tests in the container as in lesson 7 step 4c, without `--env-file`: they must pass with no key.

### 7. Finish

**a. Push and open a pull request.** In Claude Code:

```text
Push the ai-feature branch to GitHub and open a pull request into main titled "Add one AI feature: <short name>".
```

Plain **Yes** to each, after `git status` shows no `.env`.

**b. Read Files changed yourself.** Open the pull request and click **Files changed**. You should see your code and tests, the package list (`requirements.txt` or `package.json`), the Dockerfile, `.env.example` with a **fake** key, your README and `REVIEW.md`. **No `.env`, and no real key anywhere**: use the browser's Find (`Cmd+F` or `Ctrl+F`) for `sk-ant-` on the page; the only hit allowed is a fake one. If a real key is there, don't merge: go to step 2f now.

**c. Merge on GitHub, then pull,** as in lesson 8 step 6d. In Claude Code: "Switch back to main and pull the latest changes from GitHub." Check: ask "What branch am I on, and do all the tests pass?" It should say `main`, and yes.

The deal screener's lesson 9 changes are on this page (it works once lesson 9 is published): <https://github.com/vasuchettyphd/ai-dev-course/compare/lesson-08...lesson-09>.

## Check it worked

- `git check-ignore .env` prints `.env` in `~/semester-project`, and GitHub shows no `.env` and no real key in your pull request.
- Your feature works with the key loaded, and without a key it says so in one sentence and carries on.
- All your tests pass with no key loaded (they use a fake model).
- You have three real calls written down: input tokens, output tokens, and the cost you worked out from them.
- The Console's **Usage** page (if your role shows it) has roughly the same spend.

## Troubleshooting

| What you see | What to do |
|---|---|
| `TypeError: Could not resolve authentication method...` | The key isn't loaded. In the same terminal window, in the folder with `.env`, run `set -a; . ./.env; set +a`, then try again. |
| `No API key found` (the deal screener, or your own program's message) | Same as above: load the key in this window. In Docker, add `--env-file .env`. |
| `ModuleNotFoundError: No module named 'anthropic'` | The `.venv` isn't active: `source .venv/bin/activate` (your prompt shows `(.venv)`), then try again. In a new folder, install it first (step 3b). |
| `python3 -m venv .venv` fails with "ensurepip is not available" (Ubuntu) | Step 3b: `sudo apt install python3-venv`, delete only the broken `.venv` folder with `rm -r .venv`, try again. |
| `pip install anthropic==1.13.0` says no matching version, or it needs Python 3.10 | Your Python is too old: step 3a. |
| `TypeError: ... unexpected keyword argument 'temperature'` | Current models and the package don't take `temperature`: remove that line (step 4a). |
| `This API key is not scoped to a workspace` (error 400), or "This API key isn't tied to a workspace" | Your key belongs to the whole organization, not a workspace. Make a new key and choose a workspace when you create it (step 2d), put it in `.env`, and delete the old key. |
| Error 401 (`invalid x-api-key`), or "The API key was not accepted" | The key is wrong, expired, deleted, or has quote marks or spaces around it. Check `.env` is exactly `ANTHROPIC_API_KEY=sk-ant-...` on one line, or make a new key (step 2d). |
| Error 403 | This key isn't allowed to do that. Make a new key linked to yourself (step 2d). |
| Error 404 (`model: ...`), or "The model name wasn't found" | Check the model name exactly: `claude-haiku-5-5`. Names change: check the models page. |
| Error 429, or "Too many requests" | You (or your whole class, on one network) sent too many calls too fast, or hit your plan's cap. Wait a minute and try again. If it continues, check the Console's **Rate limits** page. |
| "You have reached your specified workspace API usage limits", "You have reached your specified API usage limits", or "Your monthly spend limit has been reached" | Your workspace's spend limit worked. Find the loop or the mistake that used it up, then tell your instructor: only they can raise it, and it resets each month. |
| Calls stop working and your credit balance is $0, or "Your API credit has run out" | Tell your instructor: the class's credit is theirs to top up. |
| Error 529 or another 5xx, or "busy or having a problem" | Anthropic is overloaded or having a problem. Wait a few minutes and try again. |
| `Stopped because: max_tokens`, and the answer is cut off or missing | Raise `max_tokens` (1000 is a good start), and make your program check `stop_reason`. |
| The model's numbers or fields are wrong | That's why your program checks them and a person confirms what matters. Make the prompt and the schema's descriptions more specific, then try again. |
| You pasted a key into Claude Code, a chat or a screenshot, or committed it | Step 2f, now: delete the key in the Console first, then make a new one. |
| A bigger bill than expected | Check the Console's **Usage** page, look for a loop that calls the model, and tell your instructor. |
| `.env` shows in `git status` | Don't commit. Step 5b: add `.env` to `.gitignore` first. |
| Work was committed to `main` | Use [lesson 5's rescue](../05-building-with-ai/README.md#if-it-committed-to-main). |
