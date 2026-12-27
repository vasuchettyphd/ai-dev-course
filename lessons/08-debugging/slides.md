---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 8 - Debugging with AI
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig img { display: block; width: 100%; height: auto; }
  .fig small { color: #555; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; max-height: 290px; max-width: 100%; width: auto; height: auto; margin: 0 auto 12px; border: 1px solid #bbb; }
  .two-up small { color: #555; font-size: 17px; }
  .yn > div { font-size: 22px; }
  .yn h3 { font-size: 26px; margin: 0 0 6px; }
  .yn ul { margin: 0; padding-left: 24px; }
  .yn li { margin: 6px 0; }
  .yn code { font-size: .8em; }
  .cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin: 14px 0 20px; }
  .cols.five { grid-template-columns: repeat(5, 1fr); gap: 14px; }
  .cols.four { grid-template-columns: repeat(4, 1fr); gap: 16px; }
  .cols > div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 12px 14px; font-size: 20px; line-height: 1.3; }
  .cols > div b:first-child { display: block; font-size: 23px; line-height: 1.15; margin-bottom: 8px; }
  .cols > div:nth-child(1) { background: #f5b9cf; } .cols > div:nth-child(3) { background: #b3def0; } .cols > div:nth-child(5) { background: #f9c9a3; }
  .cols code { font-size: .82em; white-space: nowrap; }
  .yn code { white-space: nowrap; }
  .side-shot { position: absolute; right: 60px; top: 200px; width: 560px; border: 3px solid #111; box-shadow: 8px 8px 0 #111; background: #fff; }
  .side-shot img { display: block; width: 100%; height: auto; }
  .side-shot small { display: block; font-size: 16px; color: #555; padding: 4px 10px 6px; }
  pre .hljs-strong, pre .hljs-bullet, pre .hljs-code { color: #f6eaa4; }
  pre .hljs-section { color: #b3def0; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l8-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l8-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 8: Debugging with AI

From Prompt to Product: Vibe Coding Your Next Venture

Midterm check-in: the peer demo

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:150px"><img src="img/first-bug-logbook.jpg" alt="A page of a handwritten computer logbook from 1947 with a dead moth taped to it, and the note: First actual case of bug being found"><div class="cap"><b>9 September 1947.</b> A moth jammed a relay in Harvard's Mark II computer. The team taped it into the logbook, with the time and the place.<br><small>Photo: U.S. Navy, via the Computer History Museum</small></div></div>

Every product has bugs.

Fixing them quickly and for good starts with a report anyone can repeat.

---

## Before class: two readings

<div class="two-up"><div><img src="img/tatham-report-bugs.png" alt="The top of Simon Tatham's essay How to Report Bugs Effectively: the title, his name and the first paragraph of the introduction"><b>How to Report Bugs Effectively</b><br>Simon Tatham, 18 minutes<br><small>Image: chiark.greenend.org.uk/~sgtatham/bugs.html</small></div><div><img src="img/debugging-manifesto.png" alt="The top half of Julia Evans's hand-drawn poster A debugging manifesto: inspect, don't squash; being stuck is temporary; trust nobody and nothing; it's probably your code"><b>A debugging manifesto</b><br>Julia Evans, 4 minutes<br><small>Image: Julia Evans, jvns.ca</small></div></div>

---

<!-- _class: sky big -->

## Today

- The "fix it" loop, and the four steps instead
- Midterm peer demo: show version 1, try a classmate's, fill in the form
- Log the bugs in `BUGS.md`, as exact steps anyone can repeat
- Fix one bug with `systematic-debugging`: cause first, failing test, then one fix
- What to do after two failed attempts
- Push, read Files changed, merge
- The assignment, and next lesson

---

## The "fix it" loop vs the four steps

<div class="wide-fig"><svg viewBox="0 0 1120 354"><g class="fade" style="--d:0.2"><text x="10" y="22" font-size="19">The "fix it" loop</text></g><g class="fade" style="--d:0.5"><rect x="10" y="34" width="320" height="88" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="170" y="84" font-size="20" text-anchor="middle">"It's broken, fix it."</text></g><g class="fade" style="--d:0.75"><path d="M336 78H377" stroke="#111" stroke-width="4" fill="none"/><path d="M389 78l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1"><rect x="395" y="34" width="320" height="88" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="555" y="71" font-size="20" text-anchor="middle">Claude guesses a cause</text><text x="555" y="97" font-size="20" font-weight="600" text-anchor="middle">and changes code</text></g><g class="fade" style="--d:1.25"><path d="M721 78H762" stroke="#111" stroke-width="4" fill="none"/><path d="M774 78l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="780" y="34" width="320" height="88" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="940" y="71" font-size="20" text-anchor="middle">Something else breaks.</text><text x="940" y="97" font-size="20" font-weight="600" text-anchor="middle">"Still broken, fix it."</text></g><g class="fade" style="--d:2"><path d="M940 126V150H555V142" stroke="#111" stroke-width="4" fill="none" stroke-dasharray="9 7"/><path d="M555 128l-8 14h16z" fill="#111"/><text x="747" y="176" font-size="17" text-anchor="middle">another guess, another change... five half-fixes, no known cause</text></g><g class="fade" style="--d:2.4"><text x="10" y="222" font-size="19">The four steps</text></g><g class="fade" style="--d:2.6"><rect x="10" y="234" width="242" height="110" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="131" y="273.9" font-size="23" text-anchor="middle">1. Reproduce</text><text x="131" y="295.9" font-size="16" font-weight="600" text-anchor="middle">make it happen on purpose,</text><text x="131" y="317.9" font-size="16" font-weight="600" text-anchor="middle">with the exact input</text></g><g class="fade" style="--d:2.75"><path d="M257 289H280" stroke="#111" stroke-width="4" fill="none"/><path d="M292 289l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.9"><rect x="296" y="234" width="242" height="110" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="417" y="273.9" font-size="23" text-anchor="middle">2. Narrow down</text><text x="417" y="295.9" font-size="16" font-weight="600" text-anchor="middle">find where and why,</text><text x="417" y="317.9" font-size="16" font-weight="600" text-anchor="middle">before changing anything</text></g><g class="fade" style="--d:3.05"><path d="M543 289H566" stroke="#111" stroke-width="4" fill="none"/><path d="M578 289l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:3.2"><rect x="582" y="234" width="242" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="703" y="273.9" font-size="23" text-anchor="middle">3. Test</text><text x="703" y="295.9" font-size="16" font-weight="600" text-anchor="middle">a test that fails because</text><text x="703" y="317.9" font-size="16" font-weight="600" text-anchor="middle">of the bug, seen failing</text></g><g class="fade" style="--d:3.35"><path d="M829 289H852" stroke="#111" stroke-width="4" fill="none"/><path d="M864 289l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:3.5"><rect x="868" y="234" width="242" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="989" y="273.9" font-size="23" text-anchor="middle">4. Fix</text><text x="989" y="295.9" font-size="16" font-weight="600" text-anchor="middle">one change, then</text><text x="989" y="317.9" font-size="16" font-weight="600" text-anchor="middle">every test passes</text></g></svg></div>

Slow at the start, fast at the end.

---

<style scoped>section { padding-right: 660px; } pre { font-size: 17px; }</style>

## Superpowers' `systematic-debugging`

<div class="side-shot" style="top:130px; width:520px"><img src="img/github-systematic-debugging.png" alt="The skill's own file on GitHub. Description: use when encountering any bug, test failure or unexpected behavior, before proposing fixes. Under The Iron Law: no fixes without root cause investigation first"><small>Image: github.com/obra/superpowers</small></div>

A skill. It came with Superpowers in lesson 5.

Its rule:

```text
NO FIXES WITHOUT ROOT CAUSE
INVESTIGATION FIRST
```

This is its real file, on GitHub.

---

<style scoped>section { font-size: 25px; } table { font-size: 21px; }</style>

## Your four steps, its four phases

| Course step | Skill's phase |
|---|---|
| Reproduce | 1. Root Cause Investigation: read the error, "Reproduce Consistently" |
| Narrow down | 1, then 2. Pattern Analysis (compare with what works) and 3. Hypothesis and Testing (one guess) |
| Test | 4. Implementation, step 1: "Create Failing Test Case", "MUST have before fixing" |
| Fix | 4, steps 2 and 3: "ONE change at a time", then verify |

<p class="small">Quotes from skills/systematic-debugging/SKILL.md, Superpowers 6.4.1. It started on its own for us when we described a bug; in this lesson you start it by name, to be sure.</p>

---

## Midterm peer demo (in class)

<div class="wide-fig"><svg viewBox="0 0 1110 120"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="360" height="92" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="190" y="55.1" font-size="22" text-anchor="middle">The owner</text><text x="190" y="78.1" font-size="17" font-weight="600" text-anchor="middle">watches, writes down surprises</text></g><g class="fade" style="--d:0.6"><rect x="740" y="14" width="360" height="92" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="920" y="55.1" font-size="22" text-anchor="middle">The classmate</text><text x="920" y="78.1" font-size="17" font-weight="600" text-anchor="middle">has the keyboard, fills in the form</text></g><g class="fade" style="--d:1"><path d="M380 44H718" stroke="#111" stroke-width="4" fill="none"/><path d="M730 44l-13 -8v16z" fill="#111"/><text x="555" y="32" font-size="17" text-anchor="middle">hands over the keyboard</text></g><g class="fade" style="--d:1.5"><path d="M730 80H392" stroke="#111" stroke-width="4" fill="none"/><path d="M380 80l13 -8v16z" fill="#111"/><text x="555" y="106" font-size="17" text-anchor="middle">about 5 minutes each, then swap</text></g></svg></div>

<div class="cols"><div class="fade" style="--d:2.0"><b>Before</b>Run your program once. <strong>Hide anything private:</strong> close <code>.env</code>, files with keys or personal data, Claude Code (<code>/exit</code>), your browser. Only the program's window shows.</div><div class="fade" style="--d:2.4"><b>Your demo</b>One sentence on what it does, one normal example, then <strong>hand over the keyboard</strong>. Watch, don't defend. Write down surprises.</div><div class="fade" style="--d:2.8"><b>Their demo</b>You try it and fill in <a href="feedback-form.md"><code>feedback-form.md</code></a>: exact inputs, what worked, what broke, one suggestion.</div></div>

<p class="small" style="margin-top:16px">Printed, or copied into your repo as feedback-for-&lt;partner&gt;.md. You hand in the one you fill in for your partner (the file or a photo). Give the owner a copy.</p>

---

<style scoped>section { font-size: 26px; }</style>

## The odd-input list

Try each one where the program asks for something:

<div class="cols five"><div class="fade" style="--d:.2"><b>Nothing, or words</b>blank (press Enter)<br><code>abc</code></div><div class="fade" style="--d:.35"><b>Odd numbers</b><code>0</code><br>a negative number<br>a very large number</div><div class="fade" style="--d:.5"><b>Decimal or whole</b><code>30.5</code> years<br><code>0.07</code> where <code>7</code> is meant</div><div class="fade" style="--d:.65"><b>Symbols</b><code>$</code> <code>%</code> <code>,</code></div><div class="fade" style="--d:.8"><b>Long, or too soon</b>very long text<br>pressing Enter too early</div></div>

**"What broke"** needs three things:

<div class="wide-fig"><svg viewBox="0 0 1110 90"><g class="fade" style="--d:0.9"><rect x="10" y="8" width="330" height="74" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="175" y="40.3" font-size="21" text-anchor="middle">What I typed</text><text x="175" y="62.3" font-size="16" font-weight="600" text-anchor="middle">the exact input</text></g><g class="fade" style="--d:1.1"><text x="365" y="56" font-size="34" text-anchor="middle">+</text></g><g class="fade" style="--d:1.3"><rect x="390" y="8" width="330" height="74" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="555" y="40.3" font-size="21" text-anchor="middle">What I expected</text><text x="555" y="62.3" font-size="16" font-weight="600" text-anchor="middle">the answer, or the question</text></g><g class="fade" style="--d:1.5"><text x="745" y="56" font-size="34" text-anchor="middle">+</text></g><g class="fade" style="--d:1.7"><rect x="770" y="8" width="330" height="74" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="935" y="40.3" font-size="21" text-anchor="middle">What happened</text><text x="935" y="62.3" font-size="16" font-weight="600" text-anchor="middle">messages word for word</text></g></svg></div>

"It crashed" isn't enough.

---

## If the demo can't go as planned

<div class="cols"><div class="fade" style="--d:.3"><b>Your build is broken today</b>Demo what runs, show the break. The break is your first bug: write down exactly what you typed and what it printed.</div><div class="fade" style="--d:.7"><b>Partner absent, or an odd number</b>Tell your instructor. Join another pair, or demo to the instructor.</div><div class="fade" style="--d:1.1"><b>Partner found nothing</b>Go through the odd-input list together, item by item. A form that lists everything that worked is still a good form. Then try the list yourself, on parts they didn't reach.</div></div>

<p class="small" style="margin-top:22px">A confusing message, an error screen or a wrong number all count as bugs.</p>

---

<style scoped>section { font-size: 24px; }</style>

## Branch first, and what to answer

`cd ~/semester-project && claude`, `manual mode on`, clean `git status`, then "Switch to main and pull ... make a new branch called **fix-&lt;short-name&gt;** and switch to it." (for example `fix-rate-decimal`)

<div class="two-up yn"><div class="fade" style="--d:.4; background:#b3def0"><h3><svg viewBox="0 0 40 40" style="width:34px;height:34px;vertical-align:-8px;margin-right:8px"><path d="M6 22l10 11L35 7" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>Yes</h3><ul><li>Create or edit <code>BUGS.md</code>, add a test for the bug</li><li>Edit the code where the cause is, <b>after</b> it explained the cause and you saw the test fail</li><li><code>git add</code> / <code>commit</code> / <code>push</code> on <code>fix-...</code>, <code>gh pr create</code>: plain Yes</li></ul></div><div class="fade" style="--d:1.2; background:#f5b9cf"><h3><svg viewBox="0 0 40 40" style="width:34px;height:34px;vertical-align:-8px;margin-right:8px"><path d="M7 7L33 33M33 7L7 33" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/></svg>No</h3><ul><li>Edit anything unrelated to the bug ("while I'm here")</li><li>Delete or skip a test, or change its expected answer to pass</li><li>Any install</li><li>Change <code>main</code>, <code>reset --hard</code>, <code>--force</code>, <code>git clean</code>, <code>rm -rf</code></li></ul></div></div>

---

<style scoped>pre { font-size: 22px; }</style>

## Log the bugs: the `BUGS.md` template

**Reproduce each bug yourself first** (second terminal window, three fresh runs). Then one section per bug:

```markdown
## Bug N: <short name>

- **Found by:** <who> on <date>
- **What I did (exact input):**
- **What I expected:**
- **What happened:**
- **Does it happen every time?** Yes / No / Not sure
- **Status:** Open / Fixed in <commit or PR link>
- **Cause:** (fill in once you know)
```

<p class="small">Word for word from example-project/BUGS.md. The README has the prompt that makes your BUGS.md from your form. Commit: "Log bugs from the peer demo".</p>

---

## One listing, two ways to type 7%

<div class="wide-fig"><svg viewBox="0 0 1110 300"><g class="fade" style="--d:0.3"><text x="10" y="24" font-size="19">Typed as 7</text><rect x="10" y="36" width="520" height="50" fill="#111"/><text x="28" y="69" font-size="22" style="fill:#fff;font-family:monospace">Interest rate (%): 7</text></g><g class="fade" style="--d:0.7"><path d="M270 90V104" stroke="#111" stroke-width="4"/><path d="M270 116l-9 -14h18z" fill="#111"/></g><g class="fade" style="--d:1.1"><rect x="10" y="120" width="520" height="170" fill="#fff" stroke="#111" stroke-width="4"/><text x="28" y="152" font-size="19" font-weight="600">Monthly mortgage payment</text><text x="512" y="152" font-size="21" text-anchor="end">$748.47</text><text x="28" y="186" font-size="19" font-weight="600">Monthly cash flow</text><text x="512" y="186" font-size="21" text-anchor="end">$430.53</text><text x="28" y="220" font-size="19" font-weight="600">Cash-on-cash return</text><text x="512" y="220" font-size="21" text-anchor="end">11.88%</text><text x="28" y="260" font-size="22">Overall: PASS</text><text x="512" y="260" font-size="17" text-anchor="end">right</text></g><g class="fade" style="--d:1.6"><text x="580" y="24" font-size="19">Typed as 0.07</text><rect x="580" y="36" width="520" height="50" fill="#111"/><text x="598" y="69" font-size="22" style="fill:#fff;font-family:monospace">Interest rate (%): 0.07</text></g><g class="fade" style="--d:2"><path d="M840 90V104" stroke="#111" stroke-width="4"/><path d="M840 116l-9 -14h18z" fill="#111"/></g><g class="fade" style="--d:2.4"><rect x="580" y="120" width="520" height="170" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="598" y="152" font-size="19" font-weight="600">Monthly mortgage payment</text><text x="1082" y="152" font-size="21" text-anchor="end">$315.80</text><text x="598" y="186" font-size="19" font-weight="600">Monthly cash flow</text><text x="1082" y="186" font-size="21" text-anchor="end">$863.20</text><text x="598" y="220" font-size="19" font-weight="600">Cash-on-cash return</text><text x="1082" y="220" font-size="21" text-anchor="end">23.81%</text><text x="598" y="260" font-size="22">Overall: PASS</text><text x="1082" y="260" font-size="17" text-anchor="end">wrong, and no warning</text></g></svg></div>

**$315.80 vs $748.47** a month. Both runs said Overall: PASS: only the numbers show the bug.

This is the deal screener's Bug 1.

---

<style scoped>section { font-size: 23px; } pre { font-size: 16px; }</style>

## Bug 1, written up in `BUGS.md`

```markdown
## Bug 1: Interest rate typed as 0.07 is read as 0.07%

- **Found by:** the instructor, acting as a classmate, on 2026-10-12, using the
  odd-input list from the feedback form
- **What I did (exact input):** listing B (price 150000, rent 1700, tax 2400,
  insurance 1200, HOA 0, down payment 25, loan term 30, closing costs 6000), with
  `0.07` typed for the interest rate instead of `7`
- **What I expected:** a monthly mortgage payment of about $748.47, the 7% figure
  worked out by hand, or a question asking whether I meant 7%
- **What happened:** no question. It took the rate as 0.07%: monthly mortgage payment
  $315.80 (not $748.47), monthly cash flow $863.20 (not $430.53), cash-on-cash
  return 23.81% (not 11.88%). The verdict was Overall: PASS, the same as with `7`,
  so only the numbers show the mistake.
- **Does it happen every time?** Yes
- **Status:** Open
- **Cause:** (fill in once you know)
```

Exact input, expected answer, what happened: anyone can repeat it.

---

<style scoped>section { font-size: 24px; } pre { font-size: 18px; }</style>

## Start `systematic-debugging`

In Claude Code, then paste your bug's whole section from `BUGS.md` after it:

```text
/superpowers:systematic-debugging Debug the bug from BUGS.md in my project
that I paste below. First reproduce it and find the cause, and explain the
cause to me in plain English before you change anything. Then add a test to
my project's existing tests that fails because of this bug, using the exact
input from BUGS.md and the answer I expected, run it, and show me it failing.
Then stop. Don't change the code or fix anything yet. Don't change anything
unrelated to this bug, and never delete or weaken a test. Here is the bug:
```

- The command goes at the **very start** of the message
- Not in the list? `/reload-plugins`, then try again

---

<style scoped>section { font-size: 25px; }</style>

## What you'll see (it may not name the phases)

On the deal screener:

<div class="cols four"><div class="fade" style="--d:.3"><b>1. Root Cause Investigation</b>No error, so the clue was the numbers. <code>parse_answer</code> accepts any percentage from 0 to 100, so <code>0.07</code> stayed 0.07%. The calculator was right.</div><div class="fade" style="--d:.8"><b>2. Pattern Analysis</b><code>7</code> gives $748.47; the only difference is the typed rate. The down payment question had the same problem.</div><div class="fade" style="--d:1.3"><b>3. Hypothesis and Testing</b>One guess, written down: "nothing asks whether a decimal like 0.07 meant 7%".</div><div class="fade" style="--d:1.8"><b>4. Implementation, step 1</b>A test that fails because of the bug. Then it <strong>stops</strong>, as you asked.</div></div>

<p style="margin-top:22px">Changing code before explaining the cause? <strong>No</strong>: "Explain the cause in plain English first."</p>

---

## The test fails first, then passes

<div class="wide-fig"><svg viewBox="0 0 1110 184"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="330" height="120" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="175" y="57.9" font-size="23" text-anchor="middle">Before the fix</text><text x="175" y="80.9" font-size="17" font-weight="600" text-anchor="middle">your new test FAILS</text><text x="175" y="103.9" font-size="17" font-weight="600" text-anchor="middle">FAILED (failures=...)</text></g><g class="fade" style="--d:0.8"><path d="M346 74H372" stroke="#111" stroke-width="4" fill="none"/><path d="M384 74l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.1"><rect x="390" y="14" width="330" height="120" fill="#fff" stroke="#111" stroke-width="4"/><text x="555" y="57.9" font-size="23" text-anchor="middle">One fix</text><text x="555" y="80.9" font-size="17" font-weight="600" text-anchor="middle">the smallest change</text><text x="555" y="103.9" font-size="17" font-weight="600" text-anchor="middle">that fixes the cause</text></g><g class="fade" style="--d:1.6"><path d="M726 74H752" stroke="#111" stroke-width="4" fill="none"/><path d="M764 74l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.9"><rect x="770" y="14" width="330" height="120" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="935" y="57.9" font-size="23" text-anchor="middle">After the fix</text><text x="935" y="80.9" font-size="17" font-weight="600" text-anchor="middle">every test passes</text><text x="935" y="103.9" font-size="17" font-weight="600" text-anchor="middle">OK</text></g><g class="fade" style="--d:2.4"><rect x="88" y="150" width="34" height="24" rx="4" fill="#fff" stroke="#111" stroke-width="3"/><rect x="98" y="144" width="14" height="8" fill="#111"/><circle cx="105" cy="162" r="6" fill="#111"/><text x="132" y="169" font-size="18">screenshot 1</text><rect x="848" y="150" width="34" height="24" rx="4" fill="#fff" stroke="#111" stroke-width="3"/><rect x="858" y="144" width="14" height="8" fill="#111"/><circle cx="865" cy="162" r="6" fill="#111"/><text x="892" y="169" font-size="18">screenshot 2</text></g></svg></div>

Second terminal window: `python3 -m unittest`, before the fix and after it.

**Screenshot both.** The failure must show **your bug** (no question asked; the wrong answer), not `ImportError` or `NameError`.

---

<style scoped>section { font-size: 21px; } pre { font-size: 14px; }</style>

## The deal screener: before and after

**Before the fix** (shortened):

```text
.......................................F.FF.FF.
FAIL: test_rate_typed_as_a_fraction_asks_and_yes_means_percent (tests.test_main.SmallPercentTest...)
AssertionError: 'You typed 0.07. Did you mean 7%? Type y for 7%, or n to keep 0.07%: '
not found in [..., 'Interest rate (%): ', 'Loan term (years): ', 'Loan term (years): ', ...]
FAIL: test_yes_and_no_ignore_case_and_spaces (tests.test_main.SmallPercentTest...)
First differing element 0:
'Monthly mortgage payment: $315.80'
'Monthly mortgage payment: $748.47'
Ran 47 tests in 0.004s

FAILED (failures=5)
```

**After the fix:**

```text
Ran 47 tests in 0.004s

OK
```

5 of the 8 new tests failed; 3 check answers that already worked.

---

<style scoped>section { font-size: 25px; } pre { font-size: 18px; }</style>

## One fix, then check everywhere

Commit the test first: "Test for bug N: ... (fails before the fix)". (The deal screener used one commit; yours shows the test failing first.) Then:

```text
Now make one fix: the smallest change to the code that fixes the cause you
found. Don't change the test, and don't change anything unrelated to this
bug. Then run all my tests and show me the result.
```

*Deal screener:* one change. It now asks:
`You typed 0.07. Did you mean 7%? Type y for 7%, or n to keep 0.07%:`

Check: **all** tests pass, the bug's exact input works, then in Docker (Docker Desktop running):
`docker build -t semester-project .` and your test command in the container. Commit: "Fix bug N: ...".

---

## When you're in the loop: two attempts, then stop

<div class="wide-fig"><svg viewBox="0 0 1110 170"><g class="fade" style="--d:0.2"><text x="218" y="20" font-size="18" text-anchor="middle">the loop</text><path d="M10 30H426" stroke="#f59ac0" stroke-width="6"/><text x="780" y="20" font-size="18" text-anchor="middle">the way out</text><path d="M460 30H1100" stroke="#7fd3f7" stroke-width="6"/></g><g class="fade" style="--d:0.5"><rect x="10" y="48" width="191" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="105.5" y="99.2" font-size="24" text-anchor="middle">Fix 1</text><text x="105.5" y="121.2" font-size="16" font-weight="600" text-anchor="middle">didn't work</text></g><g class="fade" style="--d:0.75"><path d="M206 103H220" stroke="#111" stroke-width="4" fill="none"/><path d="M232 103l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1"><rect x="235" y="48" width="191" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="330.5" y="99.2" font-size="24" text-anchor="middle">Fix 2</text><text x="330.5" y="121.2" font-size="16" font-weight="600" text-anchor="middle">didn't work</text></g><g class="fade" style="--d:1.25"><path d="M431 103H445" stroke="#111" stroke-width="4" fill="none"/><path d="M457 103l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="460" y="48" width="191" height="110" fill="#fff" stroke="#111" stroke-width="4"/><text x="555.5" y="99.2" font-size="24" text-anchor="middle">Stop</text><text x="555.5" y="121.2" font-size="16" font-weight="600" text-anchor="middle">press Esc</text></g><g class="fade" style="--d:1.75"><path d="M656 103H670" stroke="#111" stroke-width="4" fill="none"/><path d="M682 103l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2"><rect x="684" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="779.5" y="88.2" font-size="24" text-anchor="middle">Undo</text><text x="779.5" y="110.2" font-size="16" font-weight="600" text-anchor="middle">with git: restore,</text><text x="779.5" y="132.2" font-size="16" font-weight="600" text-anchor="middle">revert</text></g><g class="fade" style="--d:2.25"><path d="M880 103H894" stroke="#111" stroke-width="4" fill="none"/><path d="M906 103l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.5"><rect x="909" y="48" width="191" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="1004.5" y="88.2" font-size="24" text-anchor="middle">Ask</text><text x="1004.5" y="110.2" font-size="16" font-weight="600" text-anchor="middle">for the cause,</text><text x="1004.5" y="132.2" font-size="16" font-weight="600" text-anchor="middle">no changes yet</text></g></svg></div>

The skill's own limit is **three**: "DON'T attempt Fix #4 without architectural discussion".

The course stops at **two**: your attempts cost time and usage.

Third one fails? Office hours.

---

<style scoped>section { font-size: 25px; } pre { font-size: 18px; }</style>

## Undo, then ask for the cause

1. `Esc`. **Undo** with lesson 2's safe undo: `git restore` **all** uncommitted changes (only failed attempts are uncommitted), `git revert` committed attempts. The committed test stays
2. **Ask for the cause** before any change:

```text
Before you change anything else, explain in plain English what you now think
causes this bug, what evidence shows it, what the two attempts changed, and
why they didn't work. Then tell me the one change you would make next, and
why it fixes the cause rather than hiding it. Don't make it yet.
```

<p class="small">"Discuss with your human partner before attempting more fixes": that's you. /rewind doesn't undo commands' changes, so use git.</p>

---

<style scoped>section { font-size: 23px; } .small { font-size: 18px; }</style>

## Finish

<div class="wide-fig"><svg viewBox="0 0 1110 190"><g class="fade" style="--d:0.3"><path d="M40 150H1070" stroke="#111" stroke-width="5"/><text x="40" y="182" font-size="18">main</text><circle cx="130" cy="150" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/></g><g class="fade" style="--d:0.7"><path d="M130 150C200 150 190 56 260 56H800C870 56 860 150 930 150" stroke="#111" stroke-width="5" fill="none"/><text x="262" y="32" font-size="18">fix-&lt;short-name&gt; (your branch)</text></g><g class="fade" style="--d:1.1"><circle cx="330" cy="56" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="330" y="98" font-size="16" text-anchor="middle">bugs logged</text></g><g class="fade" style="--d:1.5"><circle cx="470" cy="56" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="470" y="98" font-size="16" text-anchor="middle">test, failing</text></g><g class="fade" style="--d:1.9"><circle cx="610" cy="56" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="610" y="98" font-size="16" text-anchor="middle">the fix</text></g><g class="fade" style="--d:2.3"><circle cx="750" cy="56" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="750" y="98" font-size="16" text-anchor="middle">BUGS.md: cause</text></g><g class="fade" style="--d:2.8"><rect x="850" y="8" width="250" height="46" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="975" y="38" font-size="17" text-anchor="middle">pull request: Files changed</text></g><g class="fade" style="--d:3.3"><circle cx="930" cy="150" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/><text x="930" y="182" font-size="18" text-anchor="middle">merge</text></g></svg></div>

1. "Push the fix-&lt;short-name&gt; branch to GitHub and open a pull request into main titled 'Fix bug N: ...'."
2. `BUGS.md`: Status "Fixed in &lt;the pull request's address&gt;", Cause in one or two plain sentences. Commit and push again: the PR updates
3. **Files changed:** the test, the fix, `BUGS.md` (and your feedback file). **Nothing else:** no deleted test, no changed expected answer, no `.env`
4. **Merge pull request**, then "Switch back to main and pull the latest changes from GitHub."

<p class="small">Committed to main? Lesson 5's rescue steps, with rescue-fix-&lt;short-name&gt;.</p>

---

<style scoped>section { font-size: 23px; } table { font-size: 19px; }</style>

## When it goes wrong

| What you see | What to do |
|---|---|
| You can't make the bug happen | Ask exactly what they typed; fresh start; same version? Still no: `Not sure`, fix another bug |
| It happens only sometimes | Note what differs each time; ask Claude to compare, changing nothing |
| Claude wants to rewrite everything | **No**: "Only change what this bug needs" |
| The new test passes before the fix | It doesn't catch the bug: use the exact input and expected answer |
| Claude changed or deleted a test | **No**; already done? `git restore` or `git revert` |
| Tests pass on your laptop, not in Docker | Build the image again first; then ask why, changing nothing |
| It committed to `main` | Lesson 5's rescue |

---

<!-- _class: sky -->

<style scoped>section { font-size: 24px; } table { font-size: 19px; }</style>

## Assignment

- The **feedback form** you filled in for your partner (file or photo)
- The link to **`BUGS.md`** on `main` after the merge (not merged? on your fix branch): at least one bug with exact steps to reproduce
- The **merged fix PR**, with screenshots: the test **failing** before, all tests **passing** after
- Reflection: what your partner found that you hadn't; how you avoided (or got out of) the "fix it" loop

| Criterion | Points |
|---|---|
| Feedback form: specific inputs and what happened | 2 |
| `BUGS.md`: at least one bug with exact reproduce steps | 2 |
| Merged fix PR: test failed before, passes after, nothing unrelated | 4 |
| Reflection | 2 |

**Next lesson: Calling a model from code.**
