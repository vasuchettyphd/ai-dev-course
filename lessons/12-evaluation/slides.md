---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 12 - Evaluation
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 19px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0 26px; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg { display: block; width: 100%; height: auto; }
  .fig img { display: block; width: 100%; height: auto; }
  .fig small { color: #555; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; width: 100%; height: 276px; object-fit: contain; margin: 0 auto 12px; }
  .two-up small { color: #555; font-size: 17px; }
  .wide-shot { display: block; width: 100%; box-sizing: border-box; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; background: #fff; }
  .cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 18px; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 12px 14px; font-weight: 700; font-size: 23px; line-height: 1.2; min-height: 128px; }
  .cards div small { display: block; font-weight: 400; font-size: 18px; margin-top: 8px; }
  .cards div b { display: block; font-family: "Bowlby One", sans-serif; font-weight: 400; font-size: 30px; margin: 6px 0 2px; }
  .cards div:nth-child(5n+1) { background: #f5b9cf; } .cards div:nth-child(5n+3) { background: #b3def0; } .cards div:nth-child(5n+5) { background: #f9c9a3; }
  .cards { margin-bottom: 30px; }
  .cards.five { grid-template-columns: repeat(5, 1fr); gap: 14px; }
  .cards.three div { font-size: 28px; padding: 18px 20px; min-height: 230px; }
  .cards.three div small { font-size: 22px; }
  .cards.three div b { font-size: 40px; margin: 14px 0 6px; }
  .wide-shot + p { margin-top: 28px; }
  .out { background: #fff; border: 3px solid #111; box-shadow: 6px 6px 0 #111; padding: 10px 16px; margin: 12px 0 0; font-family: "JetBrains Mono", monospace; font-size: 18px; line-height: 1.35; white-space: pre; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l12-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l12-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 12: Evaluation

From Prompt to Product: Vibe Coding Your Next Venture

Evidence, not impressions

<p class="small">Jev numbers from the course's advanced/jev tutorial.</p>

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:170px"><img src="img/markup-nyc-chatbot.png" alt="A headline from The Markup, 29 March 2024: NYC's AI Chatbot Tells Businesses to Break the Law"><div class="cap"><b>New York City, 2024.</b> The city's chatbot for business owners told bosses they could take workers' tips. That is against the law.<br><small>Image: The Markup</small></div></div>

"It seems to work" will not convince a customer or an investor.

A score on test cases you wrote in advance tells you whether a change made the product better.

---

## Before class: two readings

<div class="two-up"><div><img src="img/mollick-cover.jpg" alt="The picture at the top of Ethan Mollick's post: a person in a suit interviewing a robot across a small table"><b>Giving your AI a Job Interview</b><br>Ethan Mollick, 8 minutes<br><small>Image: One Useful Thing</small></div><div><img src="img/hamel-cover.png" alt="The diagram at the top of Hamel Husain's post: a loop of circles with Eval and Curation in the middle, between unit tests, logging and improving the model"><b>Your AI Product Needs Evals</b><br>Hamel Husain, 15 minutes<br><small>Image: hamel.dev</small></div></div>

---

<!-- _class: sky big -->

## Today

- Why "it looked right" isn't evidence
- The parts of an evaluation
- Case study: Jev
- The deal screener's 20-case evaluation, run live
- Your own test set, script, misses and held-out score
- The honesty rules

---

<!-- _class: big viz -->

## Don't be dazzled by benchmark scores

<style scoped>section { font-size: 25px; }</style>

<div class="fig"><svg viewBox="0 0 400 330"><text x="4" y="20" font-size="17">TOP SCORE ON ONE CODING TEST</text><line x1="40" y1="60" x2="380" y2="60" stroke="#111" stroke-width="2" stroke-dasharray="6 5"/><text x="380" y="52" font-size="14" text-anchor="end">100%, the most it can show</text><rect class="fade" style="--d:0.5" x="80" y="140" width="90" height="120" fill="var(--sky)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:0.5" x="125" y="130" font-size="22" text-anchor="middle">60%</text><rect class="fade" style="--d:1.3" x="230" y="66" width="90" height="194" fill="var(--hl)" stroke="#111" stroke-width="3"/><text class="fade" style="--d:1.3" x="275" y="100" font-size="20" text-anchor="middle">near</text><text class="fade" style="--d:1.3" x="275" y="124" font-size="20" text-anchor="middle">100%</text><line x1="40" y1="260" x2="380" y2="260" stroke="#111" stroke-width="3"/><text x="125" y="284" font-size="15" text-anchor="middle">2024</text><text x="275" y="284" font-size="15" text-anchor="middle">2025</text></svg><div class="cap">SWE-bench Verified, a set of coding tasks. Once a test is nearly full marks, it stops telling models apart. Stanford AI Index 2026.</div></div>

A **benchmark** is a fixed set of test questions. Every new model is announced with its scores.

- The model may have **seen the test** in its training text
- Companies **tune** for the tests they will be judged on
- A review of 445 benchmarks found many do not measure what they claim to
- New models now score near the top of many tests, so the scores barely tell them apart

A high score does not mean it is good at **your** task. So you test it on your task.

<p class="small">Review: "Measuring what Matters", Oxford Internet Institute and others, 2025. Scores near the top: Stanford AI Index 2026.</p>

---

<!-- _class: bigger viz -->

## "It looked right"

<div class="fig"><svg viewBox="0 0 400 290" role="img" aria-label="Twenty squares. Four have ticks: the easy cases you tried. Sixteen have question marks: the cases you never asked."><g class="fade" style="--d:0.3"><rect x="26" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M40.4 38.4l10.2 10.2l19.8 -24.0" stroke="#111" stroke-width="5.5" fill="none"/></g><g class="fade" style="--d:0.5"><rect x="98" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M112.4 38.4l10.2 10.2l19.8 -24.0" stroke="#111" stroke-width="5.5" fill="none"/></g><g class="fade" style="--d:0.7"><rect x="170" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M184.4 38.4l10.2 10.2l19.8 -24.0" stroke="#111" stroke-width="5.5" fill="none"/></g><g class="fade" style="--d:0.9"><rect x="242" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M256.4 38.4l10.2 10.2l19.8 -24.0" stroke="#111" stroke-width="5.5" fill="none"/></g><g class="fade" style="--d:1.4"><rect x="314" y="6" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="344.0" y="47" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:1.5"><rect x="26" y="78" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="56.0" y="119" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:1.6"><rect x="98" y="78" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="128.0" y="119" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:1.6"><rect x="170" y="78" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="200.0" y="119" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:1.7"><rect x="242" y="78" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="272.0" y="119" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:1.8"><rect x="314" y="78" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="344.0" y="119" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:1.9"><rect x="26" y="150" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="56.0" y="191" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.0"><rect x="98" y="150" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="128.0" y="191" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.0"><rect x="170" y="150" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="200.0" y="191" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.1"><rect x="242" y="150" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="272.0" y="191" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.2"><rect x="314" y="150" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="344.0" y="191" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.3"><rect x="26" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="56.0" y="263" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.4"><rect x="98" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="128.0" y="263" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.4"><rect x="170" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="200.0" y="263" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.5"><rect x="242" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="272.0" y="263" font-size="30" text-anchor="middle">?</text></g><g class="fade" style="--d:2.6"><rect x="314" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/><text x="344.0" y="263" font-size="30" text-anchor="middle">?</text></g></svg><div class="cap">A few good answers tell you less than they feel like.</div></div>

- You tried easy cases
- You remember the hits better than the misses
- You can't compare this version with the last one

---

<!-- _class: big -->

## The parts of an evaluation

<div class="wide-fig"><svg viewBox="0 0 1110 170" role="img" aria-label="Four boxes in a row joined by arrows: test set, expected answers written before any run, scoring rule, score and misses."><g class="fade" style="--d:0.3"><rect x="4" y="10" width="238" height="150" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="123.0" y="71.7" font-size="22" text-anchor="middle">1. Test set</text><text x="123.0" y="97.7" font-size="16" text-anchor="middle" font-weight="600">a fixed list,</text><text x="123.0" y="118.7" font-size="16" text-anchor="middle" font-weight="600">hard cases too</text></g><g class="fade" style="--d:0.7"><path d="M248 85H276" stroke="#111" stroke-width="4" fill="none"/><path d="M288 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.1"><rect x="292" y="10" width="238" height="150" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="411.0" y="71.7" font-size="22" text-anchor="middle">2. Expected answers</text><text x="411.0" y="97.7" font-size="16" text-anchor="middle" font-weight="600">written BEFORE</text><text x="411.0" y="118.7" font-size="16" text-anchor="middle" font-weight="600">any run</text></g><g class="fade" style="--d:1.5"><path d="M536 85H564" stroke="#111" stroke-width="4" fill="none"/><path d="M576 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.9"><rect x="580" y="10" width="238" height="150" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="699.0" y="71.7" font-size="22" text-anchor="middle">3. Scoring rule</text><text x="699.0" y="97.7" font-size="16" text-anchor="middle" font-weight="600">exact, within a tolerance,</text><text x="699.0" y="118.7" font-size="16" text-anchor="middle" font-weight="600">or the right category</text></g><g class="fade" style="--d:2.3"><path d="M824 85H852" stroke="#111" stroke-width="4" fill="none"/><path d="M864 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.7"><rect x="868" y="10" width="238" height="150" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="987.0" y="71.7" font-size="22" text-anchor="middle">4. Score + misses</text><text x="987.0" y="97.7" font-size="16" text-anchor="middle" font-weight="600">the misses are where</text><text x="987.0" y="118.7" font-size="16" text-anchor="middle" font-weight="600">the learning is</text></g></svg></div>

Hard cases go in the test set. The answers are written **before** any run.

---

## Anthropic's guide draws the same loop

<img class="wide-shot" src="img/anthropic-eval-loop.png" alt="A figure from Anthropic's guide: develop test cases (don't forget edge cases), write a first prompt, test the prompt against the cases, refine the prompt, test against held-out evals, ship">

Test cases come first. The held-out test comes last.

<p class="small">Image: Anthropic, Claude Platform Docs, "Define success criteria and build evaluations"</p>

---

<!-- _class: big viz -->

## Jev: small tests look perfect

<div class="fig" style="top:190px"><svg viewBox="0 0 400 250" role="img" aria-label="Two rows of eight squares. Top row: eight ticks. Bottom row: seven ticks and one cross, the miss, made at 97 percent confidence."><g class="fade" style="--d:0.3"><text x="19" y="22" font-size="18" text-anchor="start">8 easy support tickets</text><rect x="19" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M28.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="65" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M74.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="111" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M120.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="157" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M166.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="203" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M212.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="249" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M258.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="295" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M304.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="341" y="34" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M350.6 55.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><text x="381" y="104" font-size="22" text-anchor="end">8 of 8</text></g><g class="fade" style="--d:1.2"><text x="19" y="152" font-size="18" text-anchor="start">Refund policy, 8 cases</text><rect x="19" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M28.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="65" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M74.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="111" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M120.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="157" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M166.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="203" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M212.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="249" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M258.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="295" y="164" width="40" height="40" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M304.6 185.6l6.8 6.8l13.2 -16.0" stroke="#111" stroke-width="3.6" fill="none"/><rect x="341" y="164" width="40" height="40" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M352.2 175.2l17.6 17.6M369.8 175.2l-17.6 17.6" stroke="#111" stroke-width="4.0" fill="none"/><text x="381" y="234" font-size="22" text-anchor="end">7 of 8</text></g><g class="fade" style="--d:2.2"><text x="19" y="234" font-size="17" text-anchor="start" font-weight="600">the miss: 97% confident</text></g></svg></div>

- 8 easy support tickets: **8 of 8** right, all at confidence 1.00
- A refund policy, 8 cases: **7 of 8**
- The miss: $100 on day 31, "send to a manager" instead of deny, **97% confident**

---

## Jev: 300 harder cases

<div class="wide-fig"><svg viewBox="0 0 1110 318" role="img" aria-label="Bar chart of how many refund cases were right. Jev alone 211 of 300, 70 percent. Facts prepared first 236 of 300, 79 percent. Code applies the rules and Jev reads the message 300 of 300. Jev alone within 3 days of a window edge 63 of 129, 49 percent."><g class="fade" style="--d:0.3"><text x="10" y="42" font-size="20" text-anchor="start">Jev alone</text><rect x="330" y="8" width="520" height="54" fill="#fff" stroke="#111" stroke-width="3"/><rect x="330" y="8" width="366" height="54" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="866" y="42" font-size="21" text-anchor="start">211 of 300 (70%)</text></g><g class="fade" style="--d:1.0"><text x="10" y="116" font-size="20" text-anchor="start">Facts prepared first</text><rect x="330" y="82" width="520" height="54" fill="#fff" stroke="#111" stroke-width="3"/><rect x="330" y="82" width="409" height="54" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="866" y="116" font-size="21" text-anchor="start">236 of 300 (79%)</text></g><g class="fade" style="--d:1.7"><text x="10" y="180" font-size="20" text-anchor="start">Code applies the rules,</text><text x="10" y="204" font-size="20" text-anchor="start">Jev reads the message</text><rect x="330" y="156" width="520" height="54" fill="#fff" stroke="#111" stroke-width="3"/><rect x="330" y="156" width="520" height="54" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="866" y="190" font-size="21" text-anchor="start">300 of 300</text></g><g class="fade" style="--d:2.4"><text x="10" y="268" font-size="20" text-anchor="start">Jev alone, within 3 days</text><text x="10" y="292" font-size="20" text-anchor="start">of a window's edge</text><rect x="330" y="244" width="520" height="54" fill="#fff" stroke="#111" stroke-width="3"/><rect x="330" y="244" width="254" height="54" fill="#f59ac0" stroke="#111" stroke-width="3"/><text x="866" y="278" font-size="21" text-anchor="start">63 of 129 (49%)</text></g><path d="M10 232H1100" stroke="#111" stroke-width="2" stroke-dasharray="8 7" fill="none"/><g class="fade" style="--d:1.4"><text x="866" y="212" font-size="15" text-anchor="start" font-weight="600">all 36 messages read right</text></g></svg></div>

300 generated cases from 36 messages, one run, written by the author: not a general accuracy.

---

<!-- _class: big -->

## Three lessons from Jev

<div class="cards three"><div>Errors cluster where the rules bite<b>49%</b><small>right within 3 days of a window's edge, against 70% over all 300</small></div><div>Confidence isn't correctness<b>174 of 179</b><small>right when kept only at 90% or more confident. 5 confident misses left</small></div><div>Small test sets hide things<b>8 of 8</b><small>on the easy tickets, before the harder cases</small></div></div>

---

<!-- _class: big viz -->

## How many cases?

<div class="fig"><svg viewBox="0 0 400 290" role="img" aria-label="Twenty squares, one for each test case. One square is marked 5 percent: a single case moves the score by 5 points."><g class="fade" style="--d:0.3"><rect x="26" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.3"><rect x="98" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.4"><rect x="170" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.4"><rect x="242" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.5"><rect x="314" y="6" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.5"><rect x="26" y="78" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.5"><rect x="98" y="78" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.6"><rect x="170" y="78" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.6"><rect x="242" y="78" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.7"><rect x="314" y="78" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.7"><rect x="26" y="150" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.7"><rect x="98" y="150" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.8"><rect x="170" y="150" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.8"><rect x="242" y="150" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.9"><rect x="314" y="150" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.9"><rect x="26" y="222" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:0.9"><rect x="98" y="222" width="60" height="60" fill="#b3def0" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:1.6"><rect x="170" y="222" width="60" height="60" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="200.0" y="260" font-size="22" text-anchor="middle">5%</text></g><g class="fade" style="--d:1.0"><rect x="242" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/></g><g class="fade" style="--d:1.1"><rect x="314" y="222" width="60" height="60" fill="#fff" stroke="#111" stroke-width="3"/></g></svg><div class="cap">One case = 5% of the score. 17 against 18 out of 20 could be luck.</div></div>

- Anthropic's guide gives no minimum; its examples use 50 to 10,000
- "Prioritize volume over quality"
- In this lesson: **20**, each answer written and checked by you
- 20 cases show **big failures and patterns**, not a precise rate

---

<!-- _class: big -->

## The deal screener's test set

20 made-up listings:

<div class="wide-fig"><svg viewBox="0 0 1110 144" role="img" aria-label="Twenty numbered squares in six groups: clean, messy, numbers missing, traps, extra numbers, and no HOA in words. Five squares are black: cases 3, 7, 11, 14 and 17 are held out."><g class="fade" style="--d:0.3"><text x="120.5" y="24" font-size="17" text-anchor="middle">clean</text><rect x="25" y="38" width="44" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="47.0" y="67" font-size="17" text-anchor="middle">01</text><rect x="74" y="38" width="44" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="96.0" y="67" font-size="17" text-anchor="middle">02</text><rect x="123" y="38" width="44" height="44" fill="#111" stroke="#111" stroke-width="3"/><text x="145.0" y="67" font-size="17" text-anchor="middle" style="fill:#fff">03</text><rect x="172" y="38" width="44" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="194.0" y="67" font-size="17" text-anchor="middle">04</text></g><g class="fade" style="--d:0.7"><text x="333.5" y="24" font-size="17" text-anchor="middle">messy</text><rect x="238" y="38" width="44" height="44" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="260.0" y="67" font-size="17" text-anchor="middle">05</text><rect x="287" y="38" width="44" height="44" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="309.0" y="67" font-size="17" text-anchor="middle">06</text><rect x="336" y="38" width="44" height="44" fill="#111" stroke="#111" stroke-width="3"/><text x="358.0" y="67" font-size="17" text-anchor="middle" style="fill:#fff">07</text><rect x="385" y="38" width="44" height="44" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="407.0" y="67" font-size="17" text-anchor="middle">08</text></g><g class="fade" style="--d:1.1"><text x="546.5" y="24" font-size="17" text-anchor="middle">numbers missing</text><rect x="451" y="38" width="44" height="44" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="473.0" y="67" font-size="17" text-anchor="middle">09</text><rect x="500" y="38" width="44" height="44" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="522.0" y="67" font-size="17" text-anchor="middle">10</text><rect x="549" y="38" width="44" height="44" fill="#111" stroke="#111" stroke-width="3"/><text x="571.0" y="67" font-size="17" text-anchor="middle" style="fill:#fff">11</text><rect x="598" y="38" width="44" height="44" fill="#b3def0" stroke="#111" stroke-width="3"/><text x="620.0" y="67" font-size="17" text-anchor="middle">12</text></g><g class="fade" style="--d:1.5"><text x="735.0" y="24" font-size="17" text-anchor="middle">traps</text><rect x="664" y="38" width="44" height="44" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="686.0" y="67" font-size="17" text-anchor="middle">13</text><rect x="713" y="38" width="44" height="44" fill="#111" stroke="#111" stroke-width="3"/><text x="735.0" y="67" font-size="17" text-anchor="middle" style="fill:#fff">14</text><rect x="762" y="38" width="44" height="44" fill="#f5b9cf" stroke="#111" stroke-width="3"/><text x="784.0" y="67" font-size="17" text-anchor="middle">15</text></g><g class="fade" style="--d:1.9"><text x="899.0" y="24" font-size="17" text-anchor="middle">extra numbers</text><rect x="828" y="38" width="44" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="850.0" y="67" font-size="17" text-anchor="middle">16</text><rect x="877" y="38" width="44" height="44" fill="#111" stroke="#111" stroke-width="3"/><text x="899.0" y="67" font-size="17" text-anchor="middle" style="fill:#fff">17</text><rect x="926" y="38" width="44" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="948.0" y="67" font-size="17" text-anchor="middle">18</text></g><g class="fade" style="--d:2.3"><text x="1038.5" y="24" font-size="17" text-anchor="middle">&quot;no HOA&quot;</text><rect x="992" y="38" width="44" height="44" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="1014.0" y="67" font-size="17" text-anchor="middle">19</text><rect x="1041" y="38" width="44" height="44" fill="#f9c9a3" stroke="#111" stroke-width="3"/><text x="1063.0" y="67" font-size="17" text-anchor="middle">20</text></g><g class="fade" style="--d:2.9"><rect x="25" y="108" width="26" height="26" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="62" y="128" font-size="18" text-anchor="start">in colour: 15 dev cases, to practise on</text><rect x="460" y="108" width="26" height="26" fill="#111" stroke="#111" stroke-width="3"/><text x="497" y="128" font-size="18" text-anchor="start">black: 5 held out, run once at the end</text></g></svg></div>

Traps: a yearly rent, a price range, two prices.

Right answers committed **before** the first run. Rule: within $1; `null` only if not stated.

---

<!-- _class: big -->

## Run it

```bash
python3 -m dealscreener.evaluate              # 15 dev cases
python3 -m dealscreener.evaluate --held-out   # 5 held-out, once
python3 -m dealscreener.evaluate --all        # all 20
```

One line per case, then the score, the misses and the cost. Saved in `evals/results/`.

<div class="out">case-01  5/5
case-02  5/5
...
Score: 75 of 75 fields right (100%), 15 of 15 cases fully right. Errors: 0.
Cost: about $0.0017.</div>

---

<!-- _class: big -->

## The real results

<div class="wide-fig"><svg viewBox="0 0 1110 270" role="img" aria-label="Four runs. Dev run 1: 15 of 15 cases right, 75 of 75 fields, cost $0.0017. Dev run 2: 15 of 15 cases, 75 of 75 fields, $0.0016. Held out, once: 4 of 5 cases, 24 of 25 fields, $0.0005. All 20: 20 of 20 cases, 100 of 100 fields, $0.0023."><text x="10" y="20" font-size="16" text-anchor="start" font-weight="600">Run</text><text x="240" y="20" font-size="16" text-anchor="start" font-weight="600">Cases fully right</text><text x="820" y="20" font-size="16" text-anchor="start" font-weight="600">Fields right</text><text x="1100" y="20" font-size="16" text-anchor="end" font-weight="600">Cost</text><path d="M10 30H1100" stroke="#111" stroke-width="3" fill="none"/><g class="fade" style="--d:0.3"><text x="10" y="64" font-size="21" text-anchor="start">Dev, run 1</text><rect x="240" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M245.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="268" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M273.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="296" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M301.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="324" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M329.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="352" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M357.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="380" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M385.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="408" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M413.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="436" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M441.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="464" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M469.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="492" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M497.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="520" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M525.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="548" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M553.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="576" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M581.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="604" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M609.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="632" y="44" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M637.8 57.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><text x="820" y="64" font-size="20" text-anchor="start">75 of 75 (100%)</text><text x="1100" y="64" font-size="20" text-anchor="end">$0.0017</text></g><g class="fade" style="--d:1.0"><text x="10" y="122" font-size="21" text-anchor="start">Dev, run 2</text><rect x="240" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M245.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="268" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M273.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="296" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M301.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="324" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M329.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="352" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M357.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="380" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M385.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="408" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M413.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="436" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M441.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="464" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M469.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="492" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M497.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="520" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M525.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="548" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M553.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="576" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M581.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="604" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M609.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="632" y="102" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M637.8 115.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><text x="820" y="122" font-size="20" text-anchor="start">75 of 75 (100%)</text><text x="1100" y="122" font-size="20" text-anchor="end">$0.0016</text></g><g class="fade" style="--d:1.7"><text x="10" y="180" font-size="21" text-anchor="start">Held out, once</text><rect x="240" y="160" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M245.8 173.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="268" y="160" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M273.8 173.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="296" y="160" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M301.8 173.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="324" y="160" width="24" height="24" fill="#f59ac0" stroke="#111" stroke-width="2.5"/><path d="M330.7 166.7l10.6 10.6M341.3 166.7l-10.6 10.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="352" y="160" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M357.8 173.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><text x="820" y="180" font-size="20" text-anchor="start">24 of 25 (96%)</text><text x="1100" y="180" font-size="20" text-anchor="end">$0.0005</text></g><g class="fade" style="--d:2.4"><text x="10" y="232" font-size="21" text-anchor="start">All 20</text><text x="10" y="252" font-size="14" text-anchor="start" font-weight="600">(held-out cases again)</text><rect x="240" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M245.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="268" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M273.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="296" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M301.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="324" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M329.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="352" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M357.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="380" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M385.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="408" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M413.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="436" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M441.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="464" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M469.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="492" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M497.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="520" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M525.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="548" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M553.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="576" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M581.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="604" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M609.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="632" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M637.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="660" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M665.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="688" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M693.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="716" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M721.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="744" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M749.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><rect x="772" y="218" width="24" height="24" fill="#b3def0" stroke="#111" stroke-width="2.5"/><path d="M777.8 231.0l4.1 4.1l7.9 -9.6" stroke="#111" stroke-width="3.0" fill="none"/><text x="820" y="238" font-size="20" text-anchor="start">100 of 100 (100%)</text><text x="1100" y="238" font-size="20" text-anchor="end">$0.0023</text></g></svg></div>

One square is one listing. The pink one is the only miss.

---

<!-- _class: big -->

## The one miss

<div class="wide-fig"><svg viewBox="0 0 1110 250" role="img" aria-label="One listing, case 14, goes into two runs. The held-out run answers 187500, a guess. The all-20 run answers null, the right answer."><g class="fade" style="--d:0.3"><rect x="4" y="40" width="420" height="170" fill="#fff" stroke="#111" stroke-width="4"/><text x="214" y="74" font-size="22" text-anchor="middle">Case 14, a trap</text><text x="214" y="108" font-size="17" text-anchor="middle" font-weight="600">&quot;The seller will consider offers</text><text x="214" y="131" font-size="17" text-anchor="middle" font-weight="600">between $180,000 and $195,000.&quot;</text><rect x="24" y="150" width="380" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="214" y="179" font-size="18" text-anchor="middle">Expected: null (no single price)</text></g><g class="fade" style="--d:1.2"><path d="M430 125H490V60H552" stroke="#111" stroke-width="4" fill="none"/><path d="M566 60l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.5"><rect x="572" y="6" width="534" height="108" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="839.0" y="57.4" font-size="24" text-anchor="middle">Held-out run: 187500</text><text x="839.0" y="83.4" font-size="17" text-anchor="middle" font-weight="600">the middle of the range: a guess</text></g><g class="fade" style="--d:2.3"><path d="M490 125V190H552" stroke="#111" stroke-width="4" fill="none"/><path d="M566 190l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.6"><rect x="572" y="136" width="534" height="108" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="839.0" y="187.4" font-size="24" text-anchor="middle">All-20 run, same listing: null</text><text x="839.0" y="213.4" font-size="17" text-anchor="middle" font-weight="600">the right answer</text></g></svg></div>

**Same input, two answers.** Run it more than once.

---

<!-- _class: bigger -->

## What 15 perfect dev cases mean

- No big failure: monthly tax, yearly rent, quarterly HOA, missing numbers
- **Not** "100% accurate"
- Maybe the set is **too easy**: add harder cases (two rents, a weekly figure, a typo)

---

<!-- _class: big -->

## The honesty rules

1. Write the right answers **first**, and commit them
2. **Never** change the test set to raise the score
3. Fix a wrong answer only with a **written reason**
4. Run the **held-out** 5 once, after your one change
5. Report the **misses**, and what the score can't show

---

<!-- _class: big -->

## Your test set

<div class="cards five"><div>Clean, easy<b>4 or 5</b><small>the input your feature was built for</small></div><div>Messy<b>4 or 5</b><small>typos, odd wording, extra detail</small></div><div>Missing or impossible<b>3 or 4</b><small>the right answer is "not stated" or "ask"</small></div><div>Traps<b>3 or 4</b><small>two dates, a yearly figure, a negation</small></div><div>Edge cases<b>2 or 3</b><small>right at a limit, very long, or empty</small></div></div>

20 cases in all. Course-safe data. Scoring rule written first.

---

## Then

<div class="wide-fig" style="padding:8px 10px;margin:4px 0 10px"><svg viewBox="0 0 1110 60" role="img" aria-label="Six steps in order: test set committed alone, script, dev cases twice, one change, held-out cases once, pull request."><g class="fade" style="--d:0.3"><rect x="3.0" y="4" width="160" height="52" fill="#f6eaa4" stroke="#111" stroke-width="3.5"/><text x="83.0" y="37" font-size="17" text-anchor="middle">1 Test set, alone</text></g><g class="fade" style="--d:0.5"><path d="M167.0 30H179.0" stroke="#111" stroke-width="3.5" fill="none"/><path d="M189.0 30l-11 -7v14z" fill="#111"/></g><g class="fade" style="--d:0.8"><rect x="191.8" y="4" width="160" height="52" fill="#fff" stroke="#111" stroke-width="3.5"/><text x="271.8" y="37" font-size="17" text-anchor="middle">2 Script</text></g><g class="fade" style="--d:1.0"><path d="M355.8 30H367.8" stroke="#111" stroke-width="3.5" fill="none"/><path d="M377.8 30l-11 -7v14z" fill="#111"/></g><g class="fade" style="--d:1.3"><rect x="380.6" y="4" width="160" height="52" fill="#b3def0" stroke="#111" stroke-width="3.5"/><text x="460.6" y="37" font-size="17" text-anchor="middle">3 Dev, twice</text></g><g class="fade" style="--d:1.5"><path d="M544.6 30H556.6" stroke="#111" stroke-width="3.5" fill="none"/><path d="M566.6 30l-11 -7v14z" fill="#111"/></g><g class="fade" style="--d:1.8"><rect x="569.4" y="4" width="160" height="52" fill="#f9c9a3" stroke="#111" stroke-width="3.5"/><text x="649.4" y="37" font-size="17" text-anchor="middle">4 One change</text></g><g class="fade" style="--d:2.0"><path d="M733.4 30H745.4" stroke="#111" stroke-width="3.5" fill="none"/><path d="M755.4 30l-11 -7v14z" fill="#111"/></g><g class="fade" style="--d:2.3"><rect x="758.2" y="4" width="160" height="52" fill="#111" stroke="#111" stroke-width="3.5"/><text x="838.2" y="37" font-size="17" text-anchor="middle" style="fill:#fff">5 Held-out, once</text></g><g class="fade" style="--d:2.5"><path d="M922.2 30H934.2" stroke="#111" stroke-width="3.5" fill="none"/><path d="M944.2 30l-11 -7v14z" fill="#111"/></g><g class="fade" style="--d:2.8"><rect x="947.0" y="4" width="160" height="52" fill="#f5b9cf" stroke="#111" stroke-width="3.5"/><text x="1027.0" y="37" font-size="17" text-anchor="middle">6 Pull request</text></g></svg></div>

1. Branch `eval`; commit the test set **alone**
2. `/superpowers:writing-plans` for the script, with the guardrails
3. Dev cases twice, in a second window (never the Claude Code one); read every miss
4. One change; dev again
5. Held-out, once
6. Review, pull request (no `.env`, no key in any file), **Create a merge commit**, pull

---

<!-- _class: sky big -->

## The assignment

| Criterion | Points |
|---|---|
| Test set: 20 cases, reasons, 5 held out, scoring rule, committed first | 3 |
| Merged script: offline tests, score, misses, cost, results saved, no key | 3 |
| Report: two dev scores, three misses and corrections, one change and held-out score, what it shows | 4 |

Next lesson: security and responsible use.
