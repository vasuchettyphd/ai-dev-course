---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 14 - Final demos
style: |
  section { font-size: 28px; }
  table { font-size: 21px; }
  pre { font-size: 19px; }
  .small { font-size: 20px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0 28px; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig svg, .fig img { display: block; width: 100%; height: auto; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig small, .two-up small, .shot-cap small { color: #555; font-size: 15px; }
  .two-up { display: flex; gap: 40px; align-items: flex-start; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; height: 280px; width: auto; max-width: 100%; margin: 0 auto 12px; border: 2px solid #111; box-sizing: border-box; }
  .two-up.who > div { min-height: 130px; }
  .two-up.who > div:first-child { background: #b3def0; }
  .two-up.who > div:last-child { background: #f5b9cf; }
  .two-up.who b.h { display: block; font-size: 28px; margin-bottom: 8px; }
  .wide-shot { display: block; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .shot-cap { font-size: 22px; line-height: 1.3; margin-top: 22px; }
  .cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin-top: 18px; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 12px 14px; font-weight: 700; font-size: 23px; line-height: 1.2; min-height: 128px; }
  .cards div small { display: block; font-weight: 400; font-size: 18px; margin-top: 8px; }
  .cards div:nth-child(4n+1) { background: #f5b9cf; } .cards div:nth-child(4n+3) { background: #b3def0; } .cards div:nth-child(8n+6), .cards div:nth-child(8n+8) { background: #f9c9a3; }
  .cards div i { display: block; font-style: normal; font-size: 30px; line-height: 1; margin-bottom: 6px; }
  .cards.checks { grid-template-columns: repeat(3, 1fr); margin-bottom: 30px; }
  .cards div.note { background: none; box-shadow: none; border-style: dashed; font-weight: 400; font-size: 21px; }
  .cards.checks div { min-height: 92px; padding-left: 58px; position: relative; font-size: 22px; }
  .cards.checks div::before { content: "\2713"; position: absolute; left: 12px; top: 12px; width: 30px; height: 30px; border: 3px solid #111; background: #fff; font-size: 24px; line-height: 30px; text-align: center; }
  .row5 { display: grid; grid-template-columns: 0.6fr 1fr 1.3fr 1.3fr 1.3fr; margin: 16px 0 30px; border: 4px solid #111; box-shadow: 8px 8px 0 #111; background: #fff; font-size: 20px; line-height: 1.25; }
  .row5 div { padding: 10px 12px; border-left: 3px solid #111; }
  .row5 div:nth-child(5n+1) { border-left: 0; }
  .row5 .h { background: #111; color: #fff; font-weight: 700; border-left-color: #fff; }
  .row5 code { font-size: 17px; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l14-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l14-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 14: Final demos

From Prompt to Product: Vibe Coding Your Next Venture

Show what you built

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:190px"><svg viewBox="0 0 400 250"><g class="fade" style="--d:.4"><rect x="176" y="6" width="48" height="26" fill="#111"/><path d="M290 62l22 -22" stroke="#111" stroke-width="12" stroke-linecap="round"/><circle cx="200" cy="138" r="104" fill="#f6eaa4" stroke="#111" stroke-width="8"/></g><g class="fade" style="--d:1.0"><path d="M200 138L200 34A104 104 0 1 1 96 138Z" fill="#f59ac0" stroke="#111" stroke-width="4"/><circle cx="200" cy="138" r="58" fill="#fff" stroke="#111" stroke-width="4"/><text x="200" y="156" font-size="50" text-anchor="middle">3:00</text></g></svg><div class="cap">Three minutes to show it. Then about a minute of questions.</div></div>

A product nobody understands does not get funded, bought or used.

Three clear minutes, with an honest limit, is how you get a hearing.

---

## Before class: two readings

<div class="two-up"><div><img src="img/yc-how-to-pitch.png" alt="The top of Y Combinator's blog post How to Pitch Your Company, by Michael Seibel, dated July 19, 2016"><b>How to Pitch Your Company</b><br>Michael Seibel, Y Combinator, 6 minutes<br><small>Image: ycombinator.com</small></div><div><img src="img/pg-present-to-investors.png" alt="The top of Paul Graham's essay How to Present to Investors, with a photo of him above the title"><b>How to Present to Investors</b><br>Paul Graham, 13 minutes<br><small>Image: paulgraham.com</small></div></div>

---

<!-- _class: sky big -->

## Today

<div class="wide-fig"><svg viewBox="0 0 1110 170"><g class="fade" style="--d:0.3"><rect x="10" y="20" width="191" height="130" fill="#fff" stroke="#111" stroke-width="4"/><text x="105.5" y="72" font-size="22" text-anchor="middle">Ready on main</text><text x="105.5" y="94" font-size="16" font-weight="600" text-anchor="middle">your project,</text><text x="105.5" y="115" font-size="16" font-weight="600" text-anchor="middle">checked</text></g><g class="fade" style="--d:0.6"><path d="M206 85H220" stroke="#111" stroke-width="4" fill="none"/><path d="M232 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.8"><rect x="235" y="20" width="191" height="130" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="330.5" y="72" font-size="22" text-anchor="middle">DEMO.md</text><text x="330.5" y="94" font-size="16" font-weight="600" text-anchor="middle">a 3-minute</text><text x="330.5" y="115" font-size="16" font-weight="600" text-anchor="middle">script</text></g><g class="fade" style="--d:1.1"><path d="M431 85H445" stroke="#111" stroke-width="4" fill="none"/><path d="M457 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.3"><rect x="460" y="20" width="191" height="130" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="555.5" y="72" font-size="22" text-anchor="middle">Rehearse</text><text x="555.5" y="94" font-size="16" font-weight="600" text-anchor="middle">twice, plus</text><text x="555.5" y="115" font-size="16" font-weight="600" text-anchor="middle">the fallback</text></g><g class="fade" style="--d:1.6"><path d="M656 85H669" stroke="#111" stroke-width="4" fill="none"/><path d="M681 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.8"><rect x="684" y="20" width="191" height="130" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="779.5" y="72" font-size="22" text-anchor="middle">FINAL.md</text><text x="779.5" y="94" font-size="16" font-weight="600" text-anchor="middle">the write-up,</text><text x="779.5" y="115" font-size="16" font-weight="600" text-anchor="middle">seven headings</text></g><g class="fade" style="--d:2.0"><path d="M880 85H894" stroke="#111" stroke-width="4" fill="none"/><path d="M906 85l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.3"><rect x="909" y="20" width="191" height="130" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="1004.5" y="72" font-size="22" text-anchor="middle">Demo day</text><text x="1004.5" y="94" font-size="16" font-weight="600" text-anchor="middle">3 minutes,</text><text x="1004.5" y="115" font-size="16" font-weight="600" text-anchor="middle">in class</text></g></svg></div>

- First: what the final demo is
- Last: on the day, and the 30-point rubric

---

## The demo rules

<div class="wide-fig"><svg viewBox="0 0 1110 298"><g class="fade" style="--d:0.3"><rect x="3" y="6" width="264" height="286" fill="#f5b9cf" stroke="#111" stroke-width="4"/><circle cx="37" cy="38" r="20" fill="#111"/><text x="37" y="46" font-size="22" text-anchor="middle" style="fill:#fff">1</text><circle cx="97.0" cy="128" r="24" fill="#fff" stroke="#111" stroke-width="6"/><path d="M121.0 128H197.0M165.0 128V150M189.0 128V146" stroke="#111" stroke-width="6" fill="none"/><path d="M65.0 84L205.0 172M205.0 84L65.0 172" stroke="#e0245e" stroke-width="7" stroke-linecap="round"/><text x="135.0" y="232" font-size="23" text-anchor="middle">No key ever</text><text x="135.0" y="262" font-size="23" text-anchor="middle">on screen</text></g><g class="fade" style="--d:0.9"><rect x="282" y="6" width="264" height="286" fill="#f6eaa4" stroke="#111" stroke-width="4"/><circle cx="316" cy="38" r="20" fill="#111"/><text x="316" y="46" font-size="22" text-anchor="middle" style="fill:#fff">2</text><rect x="302.0" y="108" width="96" height="40" fill="#fff" stroke="#111" stroke-width="3"/><text x="350.0" y="135" font-size="18" text-anchor="middle">$430.53</text><path d="M404.0 128H436.0" stroke="#111" stroke-width="4"/><path d="M448.0 128l-13 -8v16z" fill="#111"/><path d="M456.0 82H502.0L522.0 102V176H456.0Z" fill="#fff" stroke="#111" stroke-width="4"/><path d="M502.0 82V102H522.0" fill="none" stroke="#111" stroke-width="3"/><path d="M468.0 122H510.0M468.0 138H510.0M468.0 154H496.0" stroke="#111" stroke-width="3"/><text x="414.0" y="232" font-size="23" text-anchor="middle">Every number is real,</text><text x="414.0" y="262" font-size="23" text-anchor="middle">and links to a file</text></g><g class="fade" style="--d:1.5"><rect x="561" y="6" width="264" height="286" fill="#b3def0" stroke="#111" stroke-width="4"/><circle cx="595" cy="38" r="20" fill="#111"/><text x="595" y="46" font-size="22" text-anchor="middle" style="fill:#fff">3</text><path d="M589.0 84H797.0V150H653.0L627.0 178V150H589.0Z" fill="#fff" stroke="#111" stroke-width="4" stroke-linejoin="round"/><text x="693.0" y="112" font-size="18" text-anchor="middle">"It gets this</text><text x="693.0" y="136" font-size="18" text-anchor="middle">one wrong."</text><text x="693.0" y="232" font-size="23" text-anchor="middle">Show one</text><text x="693.0" y="262" font-size="23" text-anchor="middle">honest limit</text></g><g class="fade" style="--d:2.1"><rect x="840" y="6" width="264" height="286" fill="#f9c9a3" stroke="#111" stroke-width="4"/><circle cx="874" cy="38" r="20" fill="#111"/><text x="874" y="46" font-size="22" text-anchor="middle" style="fill:#fff">4</text><rect x="860.0" y="100" width="84" height="56" fill="#fff" stroke="#111" stroke-width="4"/><text x="902.0" y="135" font-size="19" text-anchor="middle">live</text><circle cx="944.0" cy="100" r="17" fill="#e0245e" stroke="#111" stroke-width="3"/><path d="M937.0 93L951.0 107M951.0 93L937.0 107" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M952.0 128H982.0" stroke="#111" stroke-width="4"/><path d="M994.0 128l-13 -8v16z" fill="#111"/><rect x="1000.0" y="100" width="88" height="56" fill="#fff" stroke="#111" stroke-width="4"/><text x="1044.0" y="135" font-size="19" text-anchor="middle">offline</text><text x="972.0" y="232" font-size="23" text-anchor="middle">Have a fallback</text><text x="972.0" y="262" font-size="23" text-anchor="middle">if the network fails</text></g></svg></div>

---

<!-- _class: big -->

## What you hand in

<div class="wide-fig"><svg viewBox="0 0 1110 198"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="270" height="170" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="145" y="82" font-size="60" text-anchor="middle">10</text><text x="145" y="124" font-size="22" text-anchor="middle">Your 3-minute demo</text><text x="145" y="152" font-size="17" font-weight="600" text-anchor="middle">in class</text></g><g class="fade" style="--d:0.9"><rect x="334" y="14" width="270" height="170" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="469" y="82" font-size="60" text-anchor="middle">10</text><text x="469" y="124" font-size="22" text-anchor="middle">Your project</text><text x="469" y="152" font-size="17" font-weight="600" text-anchor="middle">as it stands on main</text></g><g class="fade" style="--d:0.9"><text x="307" y="114" font-size="40" text-anchor="middle">+</text></g><g class="fade" style="--d:1.5"><rect x="658" y="14" width="270" height="170" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="793" y="82" font-size="60" text-anchor="middle">10</text><text x="793" y="124" font-size="22" text-anchor="middle">FINAL.md</text><text x="793" y="152" font-size="17" font-weight="600" text-anchor="middle">about two pages</text></g><g class="fade" style="--d:1.5"><text x="631" y="114" font-size="40" text-anchor="middle">+</text></g><g class="fade" style="--d:2.1"><text x="955" y="114" font-size="40" text-anchor="middle">=</text><circle cx="1040" cy="99" r="62" fill="#111"/><text x="1040" y="116" font-size="50" text-anchor="middle" style="fill:#fff">30</text></g></svg></div>

Models: `example-project/DEMO.md` and `example-project/FINAL.md`

---

## Ready on main

<div class="cards checks"><div>Tests pass with <code>.env</code> moved out</div><div><code>REVIEW.md</code>: a Decision and a Reason for every finding</div><div>Lesson 12 and 13 results committed</div><div>No key anywhere in the history<small>lesson 13 step 1</small></div><div>The README says how to run it; Docker builds it and runs the tests</div><div>Private repo, in the course organization<small>not scored, but needed</small></div></div>

Branch `final`; Claude Code checks the list, **you** fix things.

---

## The deal screener's demo

<div class="wide-fig"><svg viewBox="0 0 1110 290"><g class="fade" style="--d:0.3"><rect x="15" y="118" width="90" height="60" fill="#fff" stroke="#111" stroke-width="4"/><text x="15" y="202" font-size="17" text-anchor="start">0:00</text><path d="M60.0 114V96" stroke="#111" stroke-width="3"/><text x="15" y="62" font-size="19" text-anchor="start">The problem,</text><text x="15" y="86" font-size="19" text-anchor="start">in one sentence</text></g><g class="fade" style="--d:0.8"><rect x="105" y="118" width="300" height="60" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="105" y="202" font-size="17" text-anchor="middle">0:15</text><path d="M255.0 212V228" stroke="#111" stroke-width="3"/><text x="255.0" y="252" font-size="19" text-anchor="middle">The listing step on listing B:</text><text x="255.0" y="276" font-size="19" text-anchor="middle">PASS, $430.53 a month</text></g><g class="fade" style="--d:1.3"><rect x="405" y="118" width="240" height="60" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="405" y="202" font-size="17" text-anchor="middle">1:05</text><path d="M525.0 114V96" stroke="#111" stroke-width="3"/><text x="525.0" y="62" font-size="19" text-anchor="middle">The agent: same answer,</text><text x="525.0" y="86" font-size="19" text-anchor="middle">from the calculator tool</text></g><g class="fade" style="--d:1.8"><rect x="645" y="118" width="210" height="60" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="645" y="202" font-size="17" text-anchor="middle">1:45</text><path d="M750.0 212V228" stroke="#111" stroke-width="3"/><text x="750.0" y="252" font-size="19" text-anchor="middle">The saved results: lesson 12,</text><text x="750.0" y="276" font-size="19" text-anchor="middle">then lesson 13 before and after</text></g><g class="fade" style="--d:2.3"><rect x="855" y="118" width="150" height="60" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="855" y="202" font-size="17" text-anchor="middle">2:20</text><path d="M930.0 114V96" stroke="#111" stroke-width="3"/><text x="930.0" y="62" font-size="19" text-anchor="middle">One honest limit:</text><text x="930.0" y="86" font-size="19" text-anchor="middle">case 14, answered two ways</text></g><g class="fade" style="--d:2.8"><rect x="1005" y="118" width="90" height="60" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="1005" y="202" font-size="17" text-anchor="middle">2:45</text><path d="M1050.0 182V228" stroke="#111" stroke-width="3"/><text x="1095" y="252" font-size="19" text-anchor="end">What AI did,</text><text x="1095" y="276" font-size="19" text-anchor="end">what I decided</text></g><g class="fade" style="--d:3.3"><text x="1095" y="202" font-size="17" text-anchor="end">3:00</text></g></svg></div>

Rehearsed estimate: about 2:40.

---

## Each row of DEMO.md

<div class="row5"><div class="h">Time</div><div class="h">Show</div><div class="h">Command and where to type it</div><div class="h">Say</div><div class="h">If it fails</div><div class="fade" style="--d:.4">0:15 to 1:05</div><div class="fade" style="--d:.9">The listing step reads listing B</div><div class="fade" style="--d:1.4">Terminal: <code>python3 -m dealscreener --listing</code></div><div class="fade" style="--d:1.9">"A model reads the listing; I check each number. The verdict: PASS."</div><div class="fade" style="--d:2.4">Type the numbers yourself. "The model call failed, so it falls back to typing."</div></div>

- **Say:** one or two plain sentences
- **If it fails:** what you switch to, and the one sentence you say

---

<!-- _class: viz -->

## The fallback

<div class="fig photo" style="top:150px"><img src="img/cybertruck-window.jpg" alt="Elon Musk on stage in front of the Tesla Cybertruck, whose side window is cracked in a circle where a metal ball hit it"><div class="cap"><b>Tesla, November 2019.</b> A metal ball cracked the "armor glass" live on stage, twice. Live demos fail.<br><small>Photo: Robert Hanashiro, USA Today, Reuters, via CNBC</small></div></div>

```bash
python3 -m unittest       # no key, no network
head -7 evals/results/...  # the saved runs
```

The deal screener's fallback ran with the network switched off: all tests ran, every results file opened.

Don't debug in front of the room.

---

<!-- _class: big viz -->

## Rehearse

<div class="fig" style="top:170px"><img src="img/first-iphone.png" alt="The first iPhone from 2007, shown from the side, front and back"><div class="cap"><b>The first iPhone, 2007.</b> The prototype crashed if steps ran in the wrong order. Steve Jobs rehearsed for days and kept to one fixed script.<br><small>Image: Apple, via 9to5Mac</small></div></div>

1. Twice with a timer, running the real commands
2. Over time? Cut what `DEMO.md` says to cut first
3. Keep the AI step and the honest limit
4. Once with the fallback

Say less, don't talk faster.

---

## FINAL.md: seven headings

<div class="cards"><div><i>1</i>What it does and who it's for</div><div><i>2</i>How it's built, and which parts are AI</div><div><i>3</i>What I measured</div><div><i>4</i>What went wrong and what I changed</div><div><i>5</i>Risks and responsible use</div><div style="background:#f59ac0"><i>6</i>What AI did and what I decided</div><div><i>7</i>What I'd do next</div><div class="note">About two pages, like the model in the example project</div></div>

---

<!-- _class: big -->

## Every number links to a file

<div class="wide-fig"><svg viewBox="0 0 1110 214"><g class="fade" style="--d:0.3"><rect x="10" y="14" width="430" height="92" fill="#fff" stroke="#111" stroke-width="4"/><text x="225" y="48" font-size="18" font-weight="600" text-anchor="middle">In FINAL.md</text><text x="225" y="82" font-size="22" text-anchor="middle">"100 of 100 numbers right"</text></g><g class="fade" style="--d:0.9"><path d="M450 60H584" stroke="#111" stroke-width="4" fill="none"/><path d="M596 60l-13 -8v16z" fill="#111"/><text x="517" y="44" font-size="17" text-anchor="middle">links to</text></g><g class="fade" style="--d:1.5"><rect x="604" y="14" width="496" height="92" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="852" y="48" font-size="18" font-weight="600" text-anchor="middle">A file in the repo</text><text x="852" y="82" font-size="20" text-anchor="middle" font-family="monospace">evals/results/2026-10-13-all.md</text></g><g class="fade" style="--d:2.1"><rect x="10" y="130" width="430" height="70" fill="#fff" stroke="#111" stroke-width="4" stroke-dasharray="10 7"/><text x="225" y="173" font-size="22" text-anchor="middle">"Saves users 5 hours a week"</text></g><g class="fade" style="--d:2.7"><path d="M450 165H584" stroke="#111" stroke-width="4" fill="none"/><path d="M596 165l-13 -8v16z" fill="#111"/><text x="517" y="149" font-size="17" text-anchor="middle">no file?</text></g><g class="fade" style="--d:3.2"><rect x="604" y="130" width="496" height="70" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="852" y="173" font-size="22" text-anchor="middle">Leave it out</text></g></svg></div>

- Claude Code drafts it from **your** repo, then you rewrite it in your own words
- Click every link

---

## One wrong claim, in a demo

<img class="wide-shot" src="img/google-bard-first-demo.png" alt="Google's Bard chatbot answering a question about the James Webb Space Telescope. Its third point says the telescope took the very first pictures of a planet outside our solar system" style="width:900px">

<div class="shot-cap"><b>Google's first Bard demo, February 2023.</b> The last point was wrong: the first picture of such a planet was taken in 2004. Alphabet lost about $100 billion in market value that day.<br><small>Image: Google, via The Verge</small></div>

---

## Heading 6 matters most

> Claude Code wrote nearly all of the code, the tests, the evaluation cases and most of the text in this folder, working from plans that I approved

<div class="two-up who"><div class="fade" style="--d:.5"><b class="h">What did AI write?</b>The code, the tests, the text: say which</div><div class="fade" style="--d:1.3"><b class="h">What did you decide?</b>The plan, the rules, the fixes. What would you do differently?</div></div>

---

<!-- _class: viz -->

## On the day

<div class="fig" style="top:180px"><svg viewBox="0 0 400 290"><g class="fade" style="--d:.4"><rect x="8" y="10" width="278" height="176" fill="#111" stroke="#111" stroke-width="4"/><text x="24" y="52" font-size="20" font-family="monospace" style="fill:#fff">$ python3 -m</text><text x="24" y="80" font-size="20" font-family="monospace" style="fill:#fff">  dealscreener</text><text x="24" y="150" font-size="30" font-family="monospace" style="fill:#b3def0">Overall: PASS</text><path d="M147 190V214M92 216H202" stroke="#111" stroke-width="6"/><text x="147" y="246" font-size="18" text-anchor="middle">the shared screen:</text><text x="147" y="270" font-size="18" text-anchor="middle">large text, no key</text></g><g class="fade" style="--d:1.2"><rect x="312" y="40" width="80" height="146" rx="10" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="352" y="78" font-size="15" text-anchor="middle">DEMO.md</text><path d="M324 96H380M324 112H380M324 128H380M324 144H366" stroke="#111" stroke-width="3"/><text x="352" y="246" font-size="18" text-anchor="middle">your</text><text x="352" y="270" font-size="18" text-anchor="middle">phone</text></g></svg></div>

- A window with **no key loaded** (or loaded once, before sharing)
- Large text; notifications off; other tabs closed
- `DEMO.md` on paper or your phone, not on screen
- A step fails: one sentence, then the fallback
- A key shows: pause, delete it first, then the fallback

---

## The rubric (30)

<div class="wide-fig"><svg viewBox="0 0 1110 316"><g class="fade" style="--d:0.3"><text x="10" y="52" font-size="22">Demo</text><text x="10" y="78" font-size="17" font-weight="600">10 points</text><rect x="190" y="14" width="340" height="80" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="360.0" y="50" font-size="26" text-anchor="middle">4</text><text x="360.0" y="76" font-size="16" text-anchor="middle">works, or good fallback</text><rect x="530" y="14" width="170" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="615.0" y="50" font-size="26" text-anchor="middle">2</text><text x="615.0" y="76" font-size="16" text-anchor="middle">AI feature</text><rect x="700" y="14" width="170" height="80" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="785.0" y="50" font-size="26" text-anchor="middle">2</text><text x="785.0" y="76" font-size="16" text-anchor="middle">honest limit</text><rect x="870" y="14" width="170" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="955.0" y="50" font-size="26" text-anchor="middle">2</text><text x="955.0" y="76" font-size="16" text-anchor="middle">on time</text></g><g class="fade" style="--d:1.1"><text x="10" y="156" font-size="22">Project on main</text><text x="10" y="182" font-size="17" font-weight="600">10 points</text><rect x="190" y="118" width="170" height="80" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="275.0" y="154" font-size="26" text-anchor="middle">2</text><text x="275.0" y="180" font-size="16" text-anchor="middle">tests</text><rect x="360" y="118" width="170" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="445.0" y="154" font-size="26" text-anchor="middle">2</text><text x="445.0" y="180" font-size="16" text-anchor="middle">REVIEW.md</text><rect x="530" y="118" width="170" height="80" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="615.0" y="154" font-size="26" text-anchor="middle">2</text><text x="615.0" y="180" font-size="16" text-anchor="middle">results</text><rect x="700" y="118" width="170" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="785.0" y="154" font-size="26" text-anchor="middle">2</text><text x="785.0" y="180" font-size="16" text-anchor="middle">no key</text><rect x="870" y="118" width="170" height="80" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="955.0" y="154" font-size="26" text-anchor="middle">2</text><text x="955.0" y="180" font-size="16" text-anchor="middle">run and Docker</text></g><g class="fade" style="--d:1.9"><text x="10" y="260" font-size="22">Write-up</text><text x="10" y="286" font-size="17" font-weight="600">10 points</text><rect x="190" y="222" width="340" height="80" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="360.0" y="258" font-size="26" text-anchor="middle">4</text><text x="360.0" y="284" font-size="16" text-anchor="middle">seven headings</text><rect x="530" y="222" width="255" height="80" fill="#fff" stroke="#111" stroke-width="4"/><text x="657.5" y="258" font-size="26" text-anchor="middle">3</text><text x="657.5" y="284" font-size="16" text-anchor="middle">numbers traceable</text><rect x="785" y="222" width="255" height="80" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="912.5" y="258" font-size="26" text-anchor="middle">3</text><text x="912.5" y="284" font-size="16" text-anchor="middle">heading 6 honest</text></g><g class="fade" style="--d:2.7"><circle cx="1076" cy="158" r="30" fill="#111"/><text x="1076" y="168" font-size="26" text-anchor="middle" style="fill:#fff">30</text></g></svg></div>

---

<!-- _class: sky big -->

## Fourteen lessons

<div class="wide-fig"><svg viewBox="0 0 1106 234"><g class="fade" style="--d:0.2"><rect x="4" y="8" width="146" height="100" fill="#fff" stroke="#111" stroke-width="4"/><text x="16" y="38" font-size="22">1</text><text x="77" y="64" font-size="17" text-anchor="middle">What</text><text x="77" y="86" font-size="17" text-anchor="middle">AI is</text></g><g class="fade" style="--d:0.4"><rect x="162" y="8" width="146" height="100" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="174" y="38" font-size="22">2</text><text x="235" y="74" font-size="17" text-anchor="middle">Setup</text></g><g class="fade" style="--d:0.6"><rect x="320" y="8" width="146" height="100" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="332" y="38" font-size="22">3</text><text x="393" y="64" font-size="17" text-anchor="middle">The agentic</text><text x="393" y="86" font-size="17" text-anchor="middle">workflow</text></g><g class="fade" style="--d:0.9"><rect x="478" y="8" width="146" height="100" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="490" y="38" font-size="22">4</text><text x="551" y="74" font-size="17" text-anchor="middle">Planning</text></g><g class="fade" style="--d:1.1"><rect x="636" y="8" width="146" height="100" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="648" y="38" font-size="22">5</text><text x="709" y="64" font-size="17" text-anchor="middle">Building</text><text x="709" y="86" font-size="17" text-anchor="middle">with AI</text></g><g class="fade" style="--d:1.3"><rect x="794" y="8" width="146" height="100" fill="#fff" stroke="#111" stroke-width="4"/><text x="806" y="38" font-size="22">6</text><text x="867" y="64" font-size="17" text-anchor="middle">Reviewing</text><text x="867" y="86" font-size="17" text-anchor="middle">code</text></g><g class="fade" style="--d:1.5"><rect x="952" y="8" width="146" height="100" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="964" y="38" font-size="22">7</text><text x="1025" y="64" font-size="17" text-anchor="middle">Running</text><text x="1025" y="86" font-size="17" text-anchor="middle">what you build</text></g><g class="fade" style="--d:1.7"><rect x="4" y="126" width="146" height="100" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="16" y="156" font-size="22">8</text><text x="77" y="182" font-size="17" text-anchor="middle">Debugging</text><text x="77" y="204" font-size="17" text-anchor="middle">with AI</text></g><g class="fade" style="--d:2.0"><rect x="162" y="126" width="146" height="100" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="174" y="156" font-size="22">9</text><text x="235" y="182" font-size="17" text-anchor="middle">Calling</text><text x="235" y="204" font-size="17" text-anchor="middle">a model</text></g><g class="fade" style="--d:2.2"><rect x="320" y="126" width="146" height="100" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="332" y="156" font-size="22">10</text><text x="393" y="182" font-size="17" text-anchor="middle">Embeddings</text><text x="393" y="204" font-size="17" text-anchor="middle">and RAG</text></g><g class="fade" style="--d:2.4"><rect x="478" y="126" width="146" height="100" fill="#fff" stroke="#111" stroke-width="4"/><text x="490" y="156" font-size="22">11</text><text x="551" y="182" font-size="17" text-anchor="middle">Tools, agents</text><text x="551" y="204" font-size="17" text-anchor="middle">and MCP</text></g><g class="fade" style="--d:2.6"><rect x="636" y="126" width="146" height="100" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="648" y="156" font-size="22">12</text><text x="709" y="192" font-size="17" text-anchor="middle">Evaluation</text></g><g class="fade" style="--d:2.8"><rect x="794" y="126" width="146" height="100" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="806" y="156" font-size="22">13</text><text x="867" y="192" font-size="17" text-anchor="middle">Security</text></g><g class="fade" style="--d:3.1"><rect x="952" y="126" width="146" height="100" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="964" y="156" font-size="22">14</text><text x="1025" y="182" font-size="17" text-anchor="middle">Final</text><text x="1025" y="204" font-size="17" text-anchor="middle">demos</text></g></svg></div>

From "what is a model?" to a tested, reviewed, evaluated and secured AI feature, merged through pull requests.

Thank you, and good luck with your demos.
