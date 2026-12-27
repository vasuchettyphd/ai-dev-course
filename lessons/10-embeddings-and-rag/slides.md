---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 10 - Embeddings and RAG
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 19px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg, .fig img { display: block; width: 100%; height: auto; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig small, .news small, .two-up small { font-size: 14px; color: #555; }
  .fig.photo { padding: 10px 10px 12px; }
  .fig.photo img { border: 2.5px solid #111; box-sizing: border-box; }
  .news { background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 12px 16px; margin-top: 22px; width: 900px; font-size: 22px; line-height: 1.3; rotate: .5deg; }
  .news img { display: block; width: 100%; height: auto; margin-bottom: 8px; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; width: 100%; height: auto; margin: 0 0 12px; border: 2px solid #111; box-sizing: border-box; }
  .wide-shot { display: block; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .safe > div { font-size: 28px; }
  .safe > div:first-child { background: #b3def0; }
  .safe > div:last-child { background: #f5b9cf; }
  .safe h3 { margin: 0 0 6px; }
  .safe ul { margin: 0; padding-left: 26px; }
  .safe li { margin: 6px 0; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l10-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l10-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 10: Embeddings and RAG

From Prompt to Product: Vibe Coding Your Next Venture

Search by meaning, and answers from your own documents

---

<!-- _class: why big -->

## Why it matters for your venture

A product that answers from your own documents, and says which ones, gives answers your customers can check.

<div class="news"><img src="img/cnbc-fake-citations.png" alt="A CNBC headline from 22 June 2023: Judge sanctions lawyers for brief written by A.I. with fake citations">June 2023: a New York federal judge fined the lawyers $5,000. Their brief, written with ChatGPT, cited court cases that did not exist. Nobody had checked.<br><small>Image: CNBC</small></div>

---

## Before class: two readings

<div class="two-up"><div><img src="img/reading-ibm.png" alt="The top of the IBM Research blog post What is retrieval-augmented generation?, dated 22 August 2023, a 5 minute read"><b>What is retrieval-augmented generation?</b><br>IBM Research, 5 minutes<br><small>Image: IBM Research</small></div><div><img src="img/reading-willison.png" alt="The top of Simon Willison's blog post Embeddings: What they are and why they matter"><b>Embeddings: What they are and why they matter</b><br>Simon Willison, 15 minutes<br><small>Image: simonwillison.net</small></div></div>

---

<!-- _class: sky big -->

## Today

- Keyword search vs search by meaning
- Embeddings: text as a list of numbers
- A Google key, and what the free tier does with your text
- RAG: chunk, index, retrieve, answer
- Grounding: "My notes don't say."
- RAG over your own course-safe documents
- Review, Docker, pull request

---

<!-- _class: big viz -->

## Keyword search misses things

<div class="fig"><svg viewBox="0 0 400 306"><g class="fade" style="--d:.4"><rect x="40" y="8" width="320" height="64" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="200" y="48" font-size="22" text-anchor="middle">Search: "HOA fees"</text></g><g class="fade" style="--d:1.0"><path d="M104 76V104" stroke="#111" stroke-width="4"/><path d="M104 116l-9 -14h18z" fill="#111"/><rect x="16" y="120" width="176" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="104" y="154" font-size="21" text-anchor="middle">Keyword</text><text x="104" y="180" font-size="15" font-weight="600" text-anchor="middle">no shared words</text></g><g class="fade" style="--d:1.6"><path d="M82 226L126 266M126 226L82 266" stroke="#e0245e" stroke-width="8" stroke-linecap="round"/><text x="104" y="298" font-size="19" text-anchor="middle">nothing</text></g><g class="fade" style="--d:2.2"><path d="M296 76V104" stroke="#111" stroke-width="4"/><path d="M296 116l-9 -14h18z" fill="#111"/><rect x="208" y="120" width="176" height="80" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="296" y="154" font-size="21" text-anchor="middle">By meaning</text><text x="296" y="180" font-size="15" font-weight="600" text-anchor="middle">dues are fees</text></g><g class="fade" style="--d:2.8"><path d="M270 248l16 18l34 -42" fill="none" stroke="#111" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><text x="296" y="298" font-size="19" text-anchor="middle">finds the note</text></g></svg></div>

Your note:

> The association dues on the Riverside condo are $240 a month.

Your search: **"HOA fees"**

A person: obviously the same thing.

---

<!-- _class: viz -->

<style scoped>section { font-size: 30px; }</style>

## Embeddings: meaning as numbers

<div class="fig photo"><img src="img/willison-text-to-numbers.jpg" alt="A slide from Simon Willison's talk: a blog post on the left, an arrow, and on the right a long list of decimal numbers labelled Array of floating point numbers, fixed size"><div class="cap">From the reading: text in, a fixed-size list of numbers out.<br><small>Image: Simon Willison, simonwillison.net</small></div></div>

- An embedding model turns text into a long list of numbers
- `gemini-embedding-001`: 3,072 by default; the course keeps **768**
- Similar meaning, similar numbers, even with different words
- **Cosine similarity**: how alike two meanings are, from -1 to 1

Google: cosine similarity "focuses on direction rather than magnitude"

---

<!-- _class: big viz -->

## Your first embeddings

<div class="fig"><svg viewBox="0 0 400 300"><g class="fade" style="--d:.4"><circle cx="60" cy="100" r="11" fill="#f59ac0" stroke="#111" stroke-width="3"/><text x="70" y="74" font-size="19" text-anchor="middle">dues note</text></g><g class="fade" style="--d:.9"><circle cx="220" cy="100" r="11" fill="#f59ac0" stroke="#111" stroke-width="3"/><text x="240" y="74" font-size="19" text-anchor="middle">HOA question</text></g><g class="fade" style="--d:1.4"><path d="M73 100H207" stroke="#111" stroke-width="3"/><text x="140" y="126" font-size="19" text-anchor="middle">0.817</text></g><g class="fade" style="--d:2.0"><circle cx="120" cy="250" r="11" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="120" y="288" font-size="19" text-anchor="middle">contractor note</text></g><g class="fade" style="--d:2.6"><path d="M64 110L116 240" stroke="#111" stroke-width="3" stroke-dasharray="6 6"/><text x="78" y="192" font-size="19" text-anchor="end">0.681</text><path d="M214 109L126 241" stroke="#111" stroke-width="3" stroke-dasharray="6 6"/><text x="190" y="184" font-size="19">0.653</text></g></svg><div class="cap">A sketch of our run: the two that mean the same thing sit closest.</div></div>

| Pair | Expected |
|---|---|
| Dues note vs "How much are the HOA fees?" | **higher** |
| Dues note vs contractor's phone note | lower |
| HOA question vs contractor's phone note | lower |

Our run of `embed.py`: **0.817**, 0.681, 0.653.

---

<style scoped>section { font-size: 25px; padding-right: 430px; } .fig { width: 320px; top: 150px; }</style>

## A Google key (before class)

<div class="fig photo"><img src="img/aistudio-signin.png" alt="Google's sign-in box, with the words Sign in to continue to Google AI Studio and a field for an email address"><div class="cap">Not signed in? The link shows this first.<br><small>Image: Google AI Studio</small></div></div>

1. <https://aistudio.google.com/apikey> > **Create API key**
2. School account first (does UVU allow it? **check with your instructor**); if "you do not have access", a personal account (18+)
3. One line in `.env`, no quotes: `GEMINI_API_KEY=...your key...`
4. **Don't** also set `GOOGLE_API_KEY`: it wins
5. Leaked? Delete it in AI Studio **first**

Same rules as lesson 9: you type it, git ignores it, Claude Code can't read it.

---

<style scoped>section { font-size: 24px; }</style>

## The free tier: what Google does with your text

Google's terms, for the free ("Unpaid") services:

<img class="wide-shot" src="img/google-terms-unpaid.png" alt="The section How Google Uses Your Data in the Gemini API terms: human reviewers may read, annotate, and process your API input and output. In bold: Do not submit sensitive, confidential, or personal information to the Unpaid Services" style="width:900px">

<p class="small" style="margin-top:14px">Image: Google, ai.google.dev/gemini-api/terms</p>

> "human reviewers may read, annotate, and process your API input and output."

So: **only send documents you'd let a stranger read.**

---

<!-- _class: big -->

## RAG in four steps

<div class="wide-fig"><svg viewBox="0 0 1110 200"><g class="fade" style="--d:0.3"><rect x="10" y="15" width="230" height="170" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="125" y="60" font-size="24" text-anchor="middle">1. Chunk</text><text x="125" y="100" font-size="17" font-weight="600" text-anchor="middle">split documents</text><text x="125" y="124" font-size="17" font-weight="600" text-anchor="middle">into small pieces</text></g><g class="fade" style="--d:0.8"><path d="M246 100H274" stroke="#111" stroke-width="4" fill="none"/><path d="M286 100l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.0"><rect x="290" y="15" width="230" height="170" fill="#fff" stroke="#111" stroke-width="4"/><text x="405" y="60" font-size="24" text-anchor="middle">2. Index</text><text x="405" y="100" font-size="17" font-weight="600" text-anchor="middle">embed every piece</text><text x="405" y="124" font-size="17" text-anchor="middle">once</text><text x="405" y="148" font-size="17" font-weight="600" text-anchor="middle">and save to a file</text></g><g class="fade" style="--d:1.5"><path d="M526 100H554" stroke="#111" stroke-width="4" fill="none"/><path d="M566 100l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.7"><rect x="570" y="15" width="230" height="170" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="685" y="60" font-size="24" text-anchor="middle">3. Retrieve</text><text x="685" y="100" font-size="17" font-weight="600" text-anchor="middle">embed the question,</text><text x="685" y="124" font-size="17" font-weight="600" text-anchor="middle">pick the 3 closest</text><text x="685" y="148" font-size="17" font-weight="600" text-anchor="middle">pieces</text></g><g class="fade" style="--d:2.2"><path d="M806 100H834" stroke="#111" stroke-width="4" fill="none"/><path d="M846 100l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.4"><rect x="850" y="15" width="230" height="170" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="965" y="60" font-size="24" text-anchor="middle">4. Answer</text><text x="965" y="100" font-size="17" font-weight="600" text-anchor="middle">Claude answers only</text><text x="965" y="124" font-size="17" font-weight="600" text-anchor="middle">from those pieces,</text><text x="965" y="148" font-size="17" font-weight="600" text-anchor="middle">and names them</text></g></svg></div>

The index holds your documents' text: git and Docker ignore it.

---

<!-- _class: big -->

## The deal screener's notes

`notes/`: 8 made-up investor notes

```bash
python3 -m dealscreener.notes index
python3 -m dealscreener.notes ask "What are the HOA fees like in Riverside?"
```

`index` prints `Indexed 9 chunks from 8 notes.` (about a second). `ask` prints:

<div class="wide-fig"><svg viewBox="0 0 1110 155"><g class="fade" style="--d:0.3"><rect x="10" y="10" width="470" height="135" fill="#fff" stroke="#111" stroke-width="4"/><text x="26" y="38" font-size="19">Notes that match best:</text></g><g class="fade" style="--d:0.8"><text x="26" y="69" font-size="16" font-weight="600">Riverside dues</text><rect x="170" y="54" width="190" height="18" fill="#f59ac0" stroke="#111" stroke-width="2.5"/><text x="370" y="69" font-size="16">0.73</text></g><g class="fade" style="--d:1.2"><text x="26" y="99" font-size="16" font-weight="600">2nd closest</text><rect x="170" y="84" width="143" height="18" fill="#f6eaa4" stroke="#111" stroke-width="2.5"/><text x="323" y="99" font-size="16">0.55</text></g><g class="fade" style="--d:1.5"><text x="26" y="129" font-size="16" font-weight="600">3rd closest</text><rect x="170" y="114" width="143" height="18" fill="#f6eaa4" stroke="#111" stroke-width="2.5"/><text x="323" y="129" font-size="16">0.55</text></g><g class="fade" style="--d:2.0"><path d="M486 78H514" stroke="#111" stroke-width="4" fill="none"/><path d="M526 78l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.2"><rect x="530" y="10" width="250" height="135" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="655" y="72" font-size="22" text-anchor="middle">The answer</text><text x="655" y="100" font-size="16" font-weight="600" text-anchor="middle">only from those 3 chunks</text></g><g class="fade" style="--d:2.7"><path d="M786 78H814" stroke="#111" stroke-width="4" fill="none"/><path d="M826 78l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.9"><rect x="830" y="10" width="270" height="135" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="965" y="72" font-size="22" text-anchor="middle">Sources: ...</text><text x="965" y="100" font-size="16" font-weight="600" text-anchor="middle">and the Claude cost</text></g></svg></div>

---

<style scoped>pre { font-size: 18px; }</style>

## Grounding: the instructions

```text
You answer questions about a property investor's own notes.
Answer only from the notes below. Do not use anything else you know.
After your answer, list the file names you used, after the word Sources:.
If the notes do not answer the question, reply exactly: My notes don't say.
```

Without it, the model answers from general knowledge, just as confidently.

---

<!-- _class: big -->

## A question the notes can't answer

```bash
python3 -m dealscreener.notes ask "What did I note about solar panels?"
```

Retrieval still returns 3 chunks: something is always "closest".

<div class="wide-fig"><svg viewBox="0 0 1110 155"><g class="fade" style="--d:0.3"><rect x="10" y="10" width="400" height="135" fill="#fff" stroke="#111" stroke-width="4"/><text x="26" y="38" font-size="19">The 3 "closest" chunks</text></g><g class="fade" style="--d:0.8"><rect x="26" y="54" width="166" height="18" fill="#f6eaa4" stroke="#111" stroke-width="2.5"/><rect x="26" y="84" width="164" height="18" fill="#f6eaa4" stroke="#111" stroke-width="2.5"/><rect x="26" y="114" width="161" height="18" fill="#f6eaa4" stroke="#111" stroke-width="2.5"/><text x="210" y="90" font-size="17">only 0.62 to 0.64</text><text x="210" y="112" font-size="15" font-weight="600">in our run</text></g><g class="fade" style="--d:1.5"><path d="M416 78H444" stroke="#111" stroke-width="4" fill="none"/><path d="M456 78l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.7"><rect x="460" y="10" width="280" height="135" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="600" y="70" font-size="21" text-anchor="middle">None mentions</text><text x="600" y="98" font-size="21" text-anchor="middle">solar panels</text></g><g class="fade" style="--d:2.4"><path d="M746 78H774" stroke="#111" stroke-width="4" fill="none"/><path d="M786 78l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.6"><rect x="790" y="10" width="310" height="135" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="945" y="72" font-size="23" text-anchor="middle">My notes don't say.</text><text x="945" y="100" font-size="16" font-weight="600" text-anchor="middle">the grounded answer</text></g></svg></div>

---

<!-- _class: big -->

## When things go wrong, it says so

| What happened | What you see |
|---|---|
| Notes edited after `index` | "Your notes changed since the index was built. Run: ..." |
| No Google key | "No Google API key found. Put GEMINI_API_KEY in a .env file ..." |
| Free-tier limit | "Too many requests for the free tier right now. ..." |
| No Claude key | the matching notes, "... Here are the notes that match best instead." |

Never a key, never a traceback.

---

<!-- _class: big -->

## Course-safe documents only

<div class="two-up safe"><div class="fade" style="--d:.3"><h3>&#10003; Good</h3><ul><li>Notes or guides <b>you</b> wrote</li><li>Public material, with its source</li><li>Made-up examples, labelled</li></ul></div><div class="fade" style="--d:1.0"><h3>&#10007; Not allowed</h3><ul><li>Real people's names, emails, addresses</li><li>Customer, employer or client documents</li><li>Anything you'd mind a stranger reading</li></ul></div></div>

---

<!-- _class: big -->

## Your RAG feature

1. Branch `rag` first
2. `git check-ignore .env`, and the lesson 9 deny rule is still there
3. Add `GEMINI_API_KEY` to `.env` with a text editor
4. 5 to 15 course-safe documents in a folder
5. `/superpowers:writing-plans` with the guardrails, then `subagent-driven-development`
6. Ask three questions, one your documents can't answer

---

<!-- _class: big viz -->

## Tests that don't call anyone

<div class="fig"><svg viewBox="0 0 400 320"><g class="fade" style="--d:.3"><rect x="40" y="8" width="320" height="58" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="200" y="45" font-size="22" text-anchor="middle">Your tests</text></g><g class="fade" style="--d:.9"><path d="M104 70V100" stroke="#111" stroke-width="4"/><path d="M104 112l-9 -14h18z" fill="#111"/><rect x="16" y="116" width="176" height="74" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="104" y="148" font-size="19" text-anchor="middle">Fake embedder</text><text x="104" y="172" font-size="15" font-weight="600" text-anchor="middle">words to numbers</text></g><g class="fade" style="--d:1.5"><path d="M296 70V100" stroke="#111" stroke-width="4"/><path d="M296 112l-9 -14h18z" fill="#111"/><rect x="208" y="116" width="176" height="74" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="296" y="148" font-size="19" text-anchor="middle">Fake model</text><text x="296" y="172" font-size="15" font-weight="600" text-anchor="middle">canned answers</text></g><g class="fade" style="--d:2.2"><text x="200" y="228" font-size="17" text-anchor="middle">never called:</text><rect x="16" y="244" width="176" height="60" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="7 6"/><text x="82" y="281" font-size="19" text-anchor="middle">Google</text><rect x="208" y="244" width="176" height="60" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="7 6"/><text x="270" y="281" font-size="19" text-anchor="middle">Anthropic</text></g><g class="fade" style="--d:2.8"><path d="M146 260L174 288M174 260L146 288M338 260L366 288M366 260L338 288" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/></g></svg></div>

- A **fake embedder**: words to numbers, so "dues" and "HOA" still match
- A **fake model**: canned answers
- A test for "no Google key"
- One live test, only with `RUN_LIVE_TESTS=1`

---

<style scoped>section { font-size: 24px; }</style>

## Review, Docker, finish

- `safe-and-private`: keys, `.env`, the index, the documents, real calls in tests
- Docker: `--env-file .env`, share the documents folder (read-only) and the index file

<div class="wide-fig"><svg viewBox="0 0 1110 212"><g class="fade" style="--d:.3"><rect x="10" y="8" width="300" height="196" rx="12" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="160" y="36" font-size="19" text-anchor="middle">your laptop</text><rect x="800" y="8" width="300" height="196" rx="12" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="950" y="36" font-size="19" text-anchor="middle">the container</text></g><g class="fade" style="--d:.9"><rect x="30" y="50" width="260" height="38" fill="#fff" stroke="#111" stroke-width="3"/><text x="160" y="75" font-size="17" text-anchor="middle">.env (both keys)</text><path d="M316 69H782" stroke="#111" stroke-width="4"/><path d="M794 69l-13 -8v16z" fill="#111"/><text x="555" y="58" font-size="17" text-anchor="middle">--env-file .env, when it starts</text><rect x="820" y="50" width="260" height="38" fill="#fff" stroke="#111" stroke-width="3"/><text x="950" y="75" font-size="17" text-anchor="middle">both keys</text></g><g class="fade" style="--d:1.6"><rect x="30" y="102" width="260" height="38" fill="#fff" stroke="#111" stroke-width="3"/><text x="160" y="127" font-size="17" text-anchor="middle">documents folder</text><path d="M316 121H782" stroke="#111" stroke-width="4"/><path d="M794 121l-13 -8v16z" fill="#111"/><text x="555" y="110" font-size="17" text-anchor="middle">shared, read-only</text><rect x="820" y="102" width="260" height="38" fill="#fff" stroke="#111" stroke-width="3"/><text x="950" y="127" font-size="17" text-anchor="middle">can read the documents</text></g><g class="fade" style="--d:2.3"><rect x="30" y="154" width="260" height="38" fill="#fff" stroke="#111" stroke-width="3"/><text x="160" y="179" font-size="17" text-anchor="middle">index file</text><path d="M316 173H782" stroke="#111" stroke-width="4"/><path d="M794 173l-13 -8v16z" fill="#111"/><text x="555" y="162" font-size="17" text-anchor="middle">shared</text><rect x="820" y="154" width="260" height="38" fill="#fff" stroke="#111" stroke-width="3"/><text x="950" y="179" font-size="17" text-anchor="middle">can write the index</text></g></svg></div>

- `docker run --rm <image> ls -a`: no `.env`, no index
- Files changed: Find `GEMINI_API_KEY=` and `ANTHROPIC_API_KEY=`: only fakes
- Merge on GitHub, then pull

---

<!-- _class: sky big -->

## The assignment

| Criterion | Points |
|---|---|
| Merged RAG PR: fake embedder and model, "no Google key" test, course-safe documents, no key or index | 4 |
| Three questions with retrieved documents and answers (one unanswerable), and the index screenshot | 3 |
| Reflection: chunk size, and grounding | 3 |

Next lesson: tools, agents and MCP.
