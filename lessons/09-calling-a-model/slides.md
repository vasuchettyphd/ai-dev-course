---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 9 - Calling a model from code
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 19px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  .side-shot { position: absolute; right: 70px; top: 190px; width: 600px; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg { display: block; width: 100%; height: auto; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig .run { border: 2.5px solid #111; padding: 8px 12px; margin: 10px 0; font-size: 19px; line-height: 1.25; }
  .fig .run b { display: block; font-size: 17px; }
  .news { background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 12px; margin: 14px 0 0; font-size: 19px; line-height: 1.3; width: fit-content; }
  .news img { display: block; height: auto; margin-bottom: 8px; }
  .news small { color: #555; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img, .two-up svg { display: block; width: 100%; height: auto; margin: 0 auto 12px; }
  .two-up small { color: #555; font-size: 17px; }
  .split { display: flex; gap: 30px; align-items: flex-start; }
  .split > div { flex: 1; }
  .split figure { margin: 0; width: 440px; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 8px 10px; font-size: 17px; line-height: 1.25; }
  .split figure img { display: block; width: 100%; height: auto; }
  .split figure small { color: #555; }
  .wide-shot { display: block; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 18px; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 14px 16px; font-weight: 700; font-size: 25px; line-height: 1.2; min-height: 120px; }
  .cards div small { display: block; font-weight: 400; font-size: 20px; margin-top: 8px; }
  .cards div:nth-child(1), .cards div:nth-child(5) { background: #f5b9cf; } .cards div:nth-child(3), .cards div:nth-child(4) { background: #b3def0; }
  .cards code { background: #111; color: #f6eaa4; }
  .io { display: flex; align-items: center; gap: 14px; margin: 10px 0 6px; font-size: 20px; font-weight: 700; }
  .io span { border: 3px solid #111; padding: 6px 12px; background: #fff; }
  .io span.out { background: #b3def0; font-family: "JetBrains Mono", monospace; font-size: 18px; }
  .io svg { width: 46px; height: 20px; flex: none; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l9-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l9-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 9: Calling a model from code

From Prompt to Product: Vibe Coding Your Next Venture

Your program asks a model, and you keep the key safe

<p class="small">Prices: $0.10 / $0.50 per million tokens for claude-haiku-5-5, from Anthropic's pricing page when we wrote this.</p>

---

<!-- _class: why -->

## Why it matters for your venture

When your product calls a model, every use costs money and depends on a key. You need to know the cost per use and keep the key safe before you set a price.

<div class="news"><img src="img/krebs-xai-headline.png" alt="A news headline on Krebs on Security: xAI Dev Leaks API Key for Private SpaceX, Tesla LLMs" style="width:860px; margin-bottom:0"><img src="img/krebs-xai-story.png" alt="The story is dated May 1, 2025. Its first paragraph says an xAI employee leaked a private key on GitHub that was usable for two months" style="width:795px">It happens to the professionals too. The key sat in public on GitHub for two months.<br><small>Image: KrebsOnSecurity, 1 May 2025</small></div>

---

## Before class: two readings

<div class="two-up"><div><img src="img/anthropic-key-article.png" alt="The top of Anthropic's help article: API key best practices: keep your keys safe and secure"><b>API key best practices</b><br>Anthropic, 7 minutes. Skim the code<br><small>Image: Claude Support, support.claude.com</small></div><div><svg viewBox="0 0 500 275" role="img" aria-label="A sentence cut into small coloured pieces, to show that a model reads text as tokens"><text x="250" y="40" font-size="21" text-anchor="middle">"What is a cap rate?"</text><g class="fade" style="--d:.6"><path d="M250 56V88" stroke="#111" stroke-width="4"/><path d="M250 100l-9 -14h18z" fill="#111"/></g><g class="fade" style="--d:1.0" font-size="22"><rect x="22" y="118" width="98" height="56" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="71" y="154" text-anchor="middle">What</text><rect x="130" y="118" width="56" height="56" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="158" y="154" text-anchor="middle">is</text><rect x="196" y="118" width="46" height="56" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="219" y="154" text-anchor="middle">a</text><rect x="252" y="118" width="76" height="56" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="290" y="154" text-anchor="middle">cap</text><rect x="338" y="118" width="84" height="56" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="380" y="154" text-anchor="middle">rate</text><rect x="432" y="118" width="46" height="56" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="455" y="154" text-anchor="middle">?</text></g><g class="fade" style="--d:1.6"><text x="250" y="218" font-size="18" text-anchor="middle">A model reads and writes in tokens:</text><text x="250" y="244" font-size="18" text-anchor="middle">pieces of text, often part of a word.</text></g></svg><b>Understanding and counting tokens</b><br>OpenAI, 5 minutes. Another company, same idea</div></div>

---

<!-- _class: sky big -->

## Today

- Your Claude seat vs API credit, tokens, and what one call costs
- Getting a key, and the key rules
- Your first call, from a scratch folder
- The settings that matter: system prompt, `max_tokens`, structured output, the model
- Why you can't set temperature any more
- One AI feature in your project, that still works without a key
- Review, Docker with `--env-file`, pull request

---

## Your Claude seat vs API credit

<div class="wide-fig"><svg viewBox="0 0 1110 254" role="img" aria-label="Two lanes. You use Claude Code and the chat app, paid by the Claude seat. Your program calls the Claude API, paid from API credit."><g class="fade" style="--d:0.3"><rect x="10" y="14" width="200" height="96" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="110.0" y="58" font-size="22" text-anchor="middle">You</text><text x="110.0" y="82" font-size="16" font-weight="600" text-anchor="middle">typing prompts</text></g><g class="fade" style="--d:0.5"><path d="M216 62H272" stroke="#111" stroke-width="4" fill="none"/><path d="M284 62l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.7"><rect x="290" y="14" width="300" height="96" fill="#fff" stroke="#111" stroke-width="4"/><text x="440.0" y="58" font-size="22" text-anchor="middle">Claude Code</text><text x="440.0" y="82" font-size="16" font-weight="600" text-anchor="middle">and the chat app</text></g><g class="fade" style="--d:0.9"><path d="M596 62H652" stroke="#111" stroke-width="4" fill="none"/><path d="M664 62l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.1"><rect x="670" y="14" width="430" height="96" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="885.0" y="47" font-size="22" text-anchor="middle">Claude seat</text><text x="885.0" y="72" font-size="16" font-weight="600" text-anchor="middle">monthly, per seat</text><text x="885.0" y="93" font-size="16" font-weight="600" text-anchor="middle">your instructor's team</text></g><g class="fade" style="--d:1.7"><rect x="10" y="144" width="200" height="96" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="110.0" y="188" font-size="22" text-anchor="middle">Your program</text><text x="110.0" y="212" font-size="16" font-weight="600" text-anchor="middle">making calls</text></g><g class="fade" style="--d:1.9"><path d="M216 192H272" stroke="#111" stroke-width="4" fill="none"/><path d="M284 192l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.1"><rect x="290" y="144" width="300" height="96" fill="#fff" stroke="#111" stroke-width="4"/><text x="440.0" y="188" font-size="22" text-anchor="middle">The Claude API</text><text x="440.0" y="212" font-size="16" font-weight="600" text-anchor="middle">one call at a time</text></g><g class="fade" style="--d:2.3"><path d="M596 192H652" stroke="#111" stroke-width="4" fill="none"/><path d="M664 192l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.5"><rect x="670" y="144" width="430" height="96" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="885.0" y="177" font-size="22" text-anchor="middle">API credit</text><text x="885.0" y="202" font-size="16" font-weight="600" text-anchor="middle">per token, from prepaid credit</text><text x="885.0" y="223" font-size="16" font-weight="600" text-anchor="middle">your instructor's Claude Console account</text></g></svg></div>

Anthropic: "A paid Claude subscription enhances your chat experience, and the Claude API is billed separately."

Your workspace's limit is about **$5** a month.

---

## Tokens and cost

<div class="wide-fig"><svg viewBox="0 0 1110 210" role="img" aria-label="Your program sends input tokens to the model at 10 cents per million. The model sends output tokens back at 50 cents per million."><g class="fade" style="--d:0.3"><rect x="10" y="50" width="270" height="120" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="145.0" y="106" font-size="22" text-anchor="middle">Your program</text><text x="145.0" y="130" font-size="16" font-weight="600" text-anchor="middle">asks a question</text></g><g class="fade" style="--d:0.6"><rect x="830" y="50" width="270" height="120" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="965.0" y="106" font-size="22" text-anchor="middle">The model</text><text x="965.0" y="130" font-size="16" font-weight="600" text-anchor="middle">claude-haiku-5-5</text></g><g class="fade" style="--d:1.2"><path d="M290 88H808" stroke="#111" stroke-width="4"/><path d="M822 88l-13 -8v16z" fill="#111"/><text x="555" y="46" font-size="20" text-anchor="middle">input tokens: everything you send</text><text x="555" y="72" font-size="18" font-weight="600" text-anchor="middle">$0.10 per million</text></g><g class="fade" style="--d:2.0"><path d="M820 134H302" stroke="#111" stroke-width="4"/><path d="M288 134l13 -8v16z" fill="#111"/><text x="555" y="166" font-size="20" text-anchor="middle">output tokens: everything the model writes</text><text x="555" y="192" font-size="18" font-weight="600" text-anchor="middle">$0.50 per million</text></g></svg></div>

<div class="split"><div>

This lesson uses `claude-haiku-5-5`, the cheapest model.

Every reply says exactly how many tokens it used.

</div><figure style="width:350px"><img src="img/pricing-head.png" alt="The heading row of Anthropic's price table: Model, then Base tokens, Input and Output"><img src="img/pricing-haiku.png" alt="The Claude Haiku 5.5 row of Anthropic's price table: 10 cents per million input tokens, 50 cents per million output tokens"><small>Image: Anthropic's pricing page, two strips</small></figure></div>

---

<!-- _class: bigger -->

## What one call costs

A call with 500 input and 200 output tokens (example numbers):

```text
500 x $0.10 / 1,000,000  =  $0.00005
200 x $0.50 / 1,000,000  =  $0.00010
total                    =  $0.00015
```

`claude-haiku-5-5`: **$0.10** per million input, **$0.50** per million output.

---

<!-- _class: big -->

## Where your key lives

<div class="wide-fig"><svg viewBox="0 0 1110 270" role="img" aria-label="The key goes from the Console into your .env file, then into the environment of one terminal window, then your program reads it. It never goes into Claude Code, a chat or email, a screenshot, a commit or pull request, or a Docker image."><g class="fade" style="--d:0.3"><rect x="10" y="14" width="220" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="120.0" y="54" font-size="22" text-anchor="middle">The Console</text><text x="120.0" y="79" font-size="16" font-weight="600" text-anchor="middle">Create key:</text><text x="120.0" y="100" font-size="16" font-weight="600" text-anchor="middle">shown once</text></g><g class="fade" style="--d:0.6"><path d="M236 69H282" stroke="#111" stroke-width="4" fill="none"/><path d="M294 69l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.9"><rect x="300" y="14" width="220" height="110" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="410.0" y="54" font-size="22" text-anchor="middle">.env</text><text x="410.0" y="79" font-size="16" font-weight="600" text-anchor="middle">you paste it in,</text><text x="410.0" y="100" font-size="16" font-weight="600" text-anchor="middle">with a text editor</text></g><g class="fade" style="--d:1.2"><path d="M526 69H572" stroke="#111" stroke-width="4" fill="none"/><path d="M584 69l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="590" y="14" width="220" height="110" fill="#fff" stroke="#111" stroke-width="4"/><text x="700.0" y="54" font-size="22" text-anchor="middle">The environment</text><text x="700.0" y="79" font-size="16" font-weight="600" text-anchor="middle">loaded in one</text><text x="700.0" y="100" font-size="16" font-weight="600" text-anchor="middle">terminal window</text></g><g class="fade" style="--d:1.8"><path d="M816 69H862" stroke="#111" stroke-width="4" fill="none"/><path d="M874 69l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.1"><rect x="880" y="14" width="220" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="990.0" y="54" font-size="22" text-anchor="middle">Your program</text><text x="990.0" y="79" font-size="16" font-weight="600" text-anchor="middle">reads it,</text><text x="990.0" y="100" font-size="16" font-weight="600" text-anchor="middle">never prints it</text></g><g class="fade" style="--d:2.6"><text x="10" y="180" font-size="20">Never here:</text></g><g class="fade" style="--d:2.8"><rect x="10" y="196" width="204" height="60" fill="#fff" stroke="#111" stroke-width="4"/><path d="M26 214l24 24M50 214l-24 24" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="64" y="233" font-size="18">Claude Code</text></g><g class="fade" style="--d:3.0"><rect x="229" y="196" width="204" height="60" fill="#fff" stroke="#111" stroke-width="4"/><path d="M245 214l24 24M269 214l-24 24" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="283" y="233" font-size="18">a chat or email</text></g><g class="fade" style="--d:3.2"><rect x="448" y="196" width="204" height="60" fill="#fff" stroke="#111" stroke-width="4"/><path d="M464 214l24 24M488 214l-24 24" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="502" y="233" font-size="18">a screenshot</text></g><g class="fade" style="--d:3.4"><rect x="667" y="196" width="204" height="60" fill="#fff" stroke="#111" stroke-width="4"/><path d="M683 214l24 24M707 214l-24 24" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="721" y="233" font-size="18">a commit or PR</text></g><g class="fade" style="--d:3.6"><rect x="886" y="196" width="204" height="60" fill="#fff" stroke="#111" stroke-width="4"/><path d="M902 214l24 24M926 214l-24 24" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="940" y="233" font-size="18">a Docker image</text></g></svg></div>

The key is like a **password** to the class's credit.

---

<style scoped>section { font-size: 24px; }</style>

## The key rules

1. **You** put the key in `.env`, with a text editor. Never in Claude Code, a chat, a screenshot, a commit or a PR.
2. Before committing: `git check-ignore .env` must print `.env`.
3. Your program reads the key from the environment and **never prints it**.
   Start Claude Code in a window where the key is **not** loaded.
4. Docker gets it at run time: `--env-file .env`. Never in the image.
5. Know your monthly **spend limit** before your first call.
6. A key leaked? **Delete it in the Console first**, then clean up.

---

## If a key leaks

<div class="wide-fig"><svg viewBox="0 0 1110 138" role="img" aria-label="Three steps in order: delete the key in the Console first, make a new key and put it in .env, then clean up and tell your instructor if it was committed or pushed"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="330" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="175.0" y="64" font-size="22" text-anchor="middle">1. Delete the key</text><text x="175.0" y="90" font-size="16" font-weight="600" text-anchor="middle">in the Console, first</text></g><g class="fade" style="--d:0.7"><path d="M346 69H372" stroke="#111" stroke-width="4" fill="none"/><path d="M384 69l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.0"><rect x="390" y="14" width="330" height="110" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="555.0" y="64" font-size="22" text-anchor="middle">2. Make a new key</text><text x="555.0" y="90" font-size="16" font-weight="600" text-anchor="middle">and put it in .env</text></g><g class="fade" style="--d:1.4"><path d="M726 69H752" stroke="#111" stroke-width="4" fill="none"/><path d="M764 69l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.7"><rect x="770" y="14" width="330" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="935.0" y="54" font-size="22" text-anchor="middle">3. Clean up</text><text x="935.0" y="79" font-size="16" font-weight="600" text-anchor="middle">Committed or pushed?</text><text x="935.0" y="100" font-size="16" font-weight="600" text-anchor="middle">Tell your instructor</text></g></svg></div>

Deleting comes first: a pushed key can be copied **within minutes**.

<div class="news"><img src="img/gitguardian-29m.png" alt="A headline from GitGuardian: AI Is Fueling Secrets Sprawl. GitGuardian Reports an 81% Surge of AI-Service Leaks as 29M Secrets Hit Public GitHub" style="width:760px">One security firm counted about 29 million keys and passwords pushed to public GitHub in 2025.<br><small>Image: GitGuardian blog, March 2026</small></div>

---

<style scoped>section { padding-right: 520px; font-size: 25px; }</style>

## Get a key (before class)

<img class="side-shot" src="img/console-signin.png" alt="The sign-in page of the Claude Console, headed Build on the Claude Platform, with a box for your email" style="width:400px; top:150px">

1. Accept the Console invitation sent to your **UVU email**
2. Nothing to buy: the credit is your instructor's
3. Your **workspace** has a small monthly spend limit
4. **Settings > API keys > Create key**: choose **your** workspace; shown **once**, starts `sk-ant-`
5. `~/first-call/.env`, one line, no quote marks:

```text
ANTHROPIC_API_KEY=sk-ant-...
```

<p class="small">Image: the Claude Console sign-in page, platform.claude.com</p>

---

## First call: set up

In your terminal (Python **3.10 or newer**: `python3 --version`)

```bash
cd ~/first-call
python3 -m venv .venv
source .venv/bin/activate
pip install anthropic==1.13.0
```

- `.venv`: a private box of packages for this folder
- Ubuntu says "ensurepip is not available"? `sudo apt install python3-venv`, delete only the broken `.venv` with `rm -r .venv`, try again

<img class="wide-shot" src="img/pypi-anthropic.png" alt="The anthropic package's page on PyPI, version 1.13.0: The official Python library for the anthropic API, with the line pip install anthropic==1.13.0" style="width:520px">

<p class="small" style="margin-top:14px">Image: pypi.org, the package's own page. Check the name before you install.</p>

---

<style scoped>pre { font-size: 17px; }</style>

## First call: the program

```python
import anthropic

client = anthropic.Anthropic()          # reads ANTHROPIC_API_KEY itself

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[{"role": "user",
               "content": "In one sentence, what is a cap rate in real estate?"}],
)

for block in message.content:           # pick text blocks: thinking may come first
    if block.type == "text":
        print(block.text)

print("Stopped because:", message.stop_reason)
print("Input tokens:", message.usage.input_tokens)
print("Output tokens:", message.usage.output_tokens)
```

Run: `set -a; . ./.env; set +a` then `python first_call.py`

---

<!-- _class: viz -->

<style scoped>section { font-size: 24px; }</style>

## The same question, three times

<div class="fig" style="top:150px"><div class="run fade" style="--d:.5; background:#f6eaa4"><b>Run 1</b>56 output tokens</div><div class="run fade" style="--d:1.2; background:#f5b9cf"><b>Run 2</b>75 output tokens: longer, worded differently</div><div class="run fade" style="--d:1.9; background:#f6eaa4"><b>Run 3</b>58 output tokens</div><div class="cap">Our three runs. Same question, same program.</div></div>

```bash
for i in 1 2 3; do python first_call.py; done
```

- The wording can change each time: a model picks words with some randomness
- **Temperature** used to turn that down. Not any more:
  - Haiku 5.5: "If a request includes `temperature`, it must be `1`"
  - Sonnet 5.5 and Opus 5.5 reject any non-default value
  - The package: `TypeError: ... unexpected keyword argument 'temperature'`
- So: make answers **dependable**, then **check** them

---

## Controls that work

<div class="cards"><div class="fade" style="--d:.2">A specific prompt<small>exactly what to do, how long, in what form</small></div><div class="fade" style="--d:.5"><code>system</code><small>rules for the whole conversation</small></div><div class="fade" style="--d:.8"><code>max_tokens</code><small>caps the answer, and the cost. Check <code>stop_reason</code></small></div><div class="fade" style="--d:1.1">Structured output<small>the answer comes back as JSON in a fixed shape</small></div><div class="fade" style="--d:1.4">Checks in your code<small>is each value there, and sensible?</small></div><div class="fade" style="--d:1.7">A person confirms<small>for anything that matters</small></div></div>

---

<style scoped>pre { font-size: 17px; }</style>

## Structured output

```python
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
    model="claude-haiku-5-5", max_tokens=1000,
    system="Pull numbers out of real estate listings. Use null for any number the listing does not state.",
    messages=[{"role": "user", "content": "Cozy 3 bed, 2 bath bungalow, now $189,000."}],
    output_config={"format": {"type": "json_schema", "schema": schema}},
)
```

<div class="io"><span>Cozy 3 bed, 2 bath bungalow, now $189,000.</span><svg viewBox="0 0 46 20"><path d="M0 10H32" stroke="#111" stroke-width="4"/><path d="M46 10l-14 -8v16z" fill="#111"/></svg><span class="out">{'price': 189000, 'bedrooms': 3}</span></div>

Our run: 330 input and 20 output tokens. It fixes the **shape**, not whether it's **right**.

---

## Choosing a model

| Model | ID | $ per million (in / out) | Speed |
|---|---|---|---|
| Haiku 5.5 | `claude-haiku-5-5` | 0.10 / 0.50 | fastest |
| Sonnet 5.5 | `claude-sonnet-5-5` | 2 / 10 | fast |
| Opus 5.5 | `claude-opus-5-5` | 4 / 20 | moderate |

<div class="wide-fig"><svg viewBox="0 0 1110 140" role="img" aria-label="Three bars comparing the price of the same call: Haiku 5.5 is a sliver, Sonnet 5.5 is 20 times longer, Opus 5.5 is 40 times longer"><g class="fade" style="--d:0.3"><text x="10" y="33" font-size="19">Haiku 5.5</text><rect x="150" y="10" width="16" height="32" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="180" y="33" font-size="18">the cheapest</text></g><g class="fade" style="--d:0.9"><text x="10" y="77" font-size="19">Sonnet 5.5</text><rect x="150" y="54" width="320" height="32" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="484" y="77" font-size="18">20 times the price of Haiku</text></g><g class="fade" style="--d:1.5"><text x="10" y="121" font-size="19">Opus 5.5</text><rect x="150" y="98" width="640" height="32" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="804" y="121" font-size="18">40 times</text></g></svg></div>

Anthropic: "Begin implementation with Claude Haiku 5.5 ... Upgrade only if necessary for specific capability gaps."

Change one line, `model=`, to try another. Fine-tuning: not covered, not needed.

---

<style scoped>section { font-size: 25px; }</style>

## The deal screener's AI feature

`python3 -m dealscreener --listing`

<div class="wide-fig"><svg viewBox="0 0 1110 132" role="img" aria-label="Four steps: paste the listing, Haiku reads it with a schema for the five property numbers, you confirm each number, and the maths is unchanged"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="240" height="104" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="130.0" y="62" font-size="20" text-anchor="middle">1. Paste the listing</text><text x="130.0" y="86" font-size="15" font-weight="600" text-anchor="middle">then type done</text></g><g class="fade" style="--d:0.6"><path d="M256 66H272" stroke="#111" stroke-width="4" fill="none"/><path d="M284 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.9"><rect x="290" y="14" width="250" height="104" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="415.0" y="51" font-size="20" text-anchor="middle">2. Haiku reads it</text><text x="415.0" y="76" font-size="15" font-weight="600" text-anchor="middle">with a schema for the</text><text x="415.0" y="97" font-size="15" font-weight="600" text-anchor="middle">five property numbers</text></g><g class="fade" style="--d:1.2"><path d="M546 66H562" stroke="#111" stroke-width="4" fill="none"/><path d="M574 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="580" y="14" width="250" height="104" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="705.0" y="51" font-size="20" text-anchor="middle">3. You confirm each</text><text x="705.0" y="76" font-size="15" font-weight="600" text-anchor="middle">Enter keeps it, or</text><text x="705.0" y="97" font-size="15" font-weight="600" text-anchor="middle">type the right number</text></g><g class="fade" style="--d:1.8"><path d="M836 66H852" stroke="#111" stroke-width="4" fill="none"/><path d="M864 66l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.1"><rect x="870" y="14" width="230" height="104" fill="#fff" stroke="#111" stroke-width="4"/><text x="985.0" y="62" font-size="20" text-anchor="middle">4. The maths</text><text x="985.0" y="86" font-size="15" font-weight="600" text-anchor="middle">unchanged</text></g></svg></div>

Step 3 looks like this:

```text
Purchase price ($) [from the listing: 150000]:
```

No key? "No API key found. Put ANTHROPIC_API_KEY in a .env file (see the README). For now, type the numbers yourself."

---

<style scoped>section { font-size: 24px; }</style>

## When the call fails, the program carries on

| What happened | What the deal screener says |
|---|---|
| 401 | The API key was not accepted. Check the key in your .env file. |
| 429 | Too many requests or tokens for now. Wait a minute and try again. |
| spend limit | Your monthly spend limit has been reached. ... |
| no credit | Your API credit has run out. Add credit in the Anthropic Console. (In class: tell your instructor.) |
| no internet | Couldn't reach Anthropic. Check your internet connection. |

Each one, then: "For now, type the numbers yourself." Never the key, never a traceback.

---

<style scoped>section { font-size: 25px; }</style>

## Your feature

1. Branch `ai-feature` first
2. `git check-ignore .env` prints `.env`
3. Block Claude Code from reading it, in `.claude/settings.json`:
   `"deny": ["Read(./.env)"]`, then restart `claude`
4. `cp -n ~/first-call/.env .`
5. Pick one small job: pull fields out of text, sort into categories, or a one-sentence summary
6. `/superpowers:writing-plans` with the guardrails in the prompt, then `/superpowers:subagent-driven-development`
7. **No** to printing `.env`, keys in files, tests that call the real API. Never type `! cat .env`, even if Claude Code suggests it

---

<!-- _class: big viz -->

## Tests that don't spend money

<div class="fig" style="top:170px"><svg viewBox="0 0 400 290" role="img" aria-label="Your tests go to a fake model on every run, and to the real API only if you ask"><g class="fade" style="--d:.3"><rect x="10" y="10" width="380" height="64" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="200" y="50" font-size="22" text-anchor="middle">Your tests</text></g><g class="fade" style="--d:.9"><path d="M100 78V142" stroke="#111" stroke-width="4"/><path d="M100 156l-9 -14h18z" fill="#111"/><text x="114" y="122" font-size="15">every run</text></g><g class="fade" style="--d:1.2"><rect x="10" y="160" width="180" height="120" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="100" y="198" font-size="19" text-anchor="middle">A fake model</text><text x="100" y="226" font-size="15" font-weight="600" text-anchor="middle">no network,</text><text x="100" y="246" font-size="15" font-weight="600" text-anchor="middle">no credit, no key</text></g><g class="fade" style="--d:1.9"><path d="M300 78V142" stroke="#111" stroke-width="4" stroke-dasharray="7 6"/><path d="M300 156l-9 -14h18z" fill="#111"/><text x="314" y="122" font-size="15">if you ask</text></g><g class="fade" style="--d:2.2"><rect x="210" y="160" width="180" height="120" fill="#f5b9cf" stroke="#111" stroke-width="4" stroke-dasharray="9 6"/><text x="300" y="198" font-size="19" text-anchor="middle">The real API</text><text x="300" y="226" font-size="15" font-weight="600" text-anchor="middle">one live test,</text><text x="300" y="246" font-size="15" font-weight="600" text-anchor="middle">uses your key</text></g></svg></div>

- Tests use a **fake model**: no network, no credit, no key
- One **live** test, only when you ask: `RUN_LIVE_TESTS=1`
- A test for "no key"
- The deal screener: 92 tests, all offline

---

## Review, Docker, finish

<div class="wide-fig"><svg viewBox="0 0 1110 168" role="img" aria-label="The image holds your code and packages and no .env. When docker run starts a container, --env-file hands it the key from the .env on your laptop, only while it runs."><g class="fade" style="--d:0.3"><rect x="10" y="44" width="280" height="110" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="150.0" y="84" font-size="22" text-anchor="middle">.env</text><text x="150.0" y="109" font-size="16" font-weight="600" text-anchor="middle">on your laptop,</text><text x="150.0" y="130" font-size="16" font-weight="600" text-anchor="middle">holding the key</text></g><g class="fade" style="--d:.9"><path d="M298 99H388" stroke="#111" stroke-width="4"/><path d="M402 99l-13 -8v16z" fill="#111"/><text x="348" y="30" font-size="17" text-anchor="middle">--env-file .env</text></g><g class="fade" style="--d:1.2"><rect x="408" y="44" width="294" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="555.0" y="84" font-size="22" text-anchor="middle">The container</text><text x="555.0" y="109" font-size="16" font-weight="600" text-anchor="middle">gets the key</text><text x="555.0" y="130" font-size="16" font-weight="600" text-anchor="middle">only while it runs</text></g><g class="fade" style="--d:1.8"><path d="M812 99H722" stroke="#111" stroke-width="4"/><path d="M708 99l13 -8v16z" fill="#111"/><text x="762" y="30" font-size="17" text-anchor="middle">docker run</text></g><g class="fade" style="--d:2.1"><rect x="820" y="44" width="280" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="960.0" y="84" font-size="22" text-anchor="middle">The image</text><text x="960.0" y="109" font-size="16" font-weight="600" text-anchor="middle">your code and packages,</text><text x="960.0" y="130" font-size="16" font-weight="600" text-anchor="middle">no .env inside</text></g></svg></div>

- `safe-and-private` on what changed: keys, `.env`, printing, real API in tests
- `docker run --rm semester-project ls -a`: no `.env`
- `docker run -it --rm --env-file .env semester-project`
- PR: **Files changed** shows no `.env`; Find `sk-ant-` finds only a fake
- Merge on GitHub, then pull

---

<!-- _class: sky big -->

## The assignment

| Criterion | Points |
|---|---|
| Merged AI feature PR: fake-model tests with a "no key" test, package pinned, no key anywhere | 4 |
| Cost log of three real calls, worked out from the tokens | 2 |
| Screenshots: the feature working, and the no-key fallback | 2 |
| Reflection: which model and why, and how you made its answers dependable | 2 |

Next lesson: embeddings and RAG, searching your own documents by meaning.
