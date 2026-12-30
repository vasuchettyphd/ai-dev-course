---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 1 - What AI is
style: |
  section { font-size: 28px; }
  table { font-size: 24px; }
  pre { font-size: 20px; }
  .small { font-size: 20px; color: #555; }
  section.viz { padding-right: 560px; }
  section.film { padding: 0; }
  .film-frame { position: absolute; left: 0; top: 0; width: 100%; height: 100%; border: 0; }
  .fig { position: absolute; right: 56px; top: 150px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid var(--toner); box-shadow: 8px 8px 0 var(--toner); padding: 18px 22px; rotate: 1deg; font-size: 24px; line-height: 1.25; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 12px; }
  .fig svg { display: block; width: 100%; height: auto; }
  .bar { display: grid; grid-template-columns: 78px 1fr 78px; align-items: center; gap: 10px; margin: 12px 0; font-weight: 600; }
  .bar i { display: block; height: 30px; width: calc(var(--w) * 1%); background: var(--sky); border: 2.5px solid var(--toner); box-sizing: border-box; }
  .bar.no i { background: var(--hl); }
  .bars.wc .bar { grid-template-columns: 112px 1fr 80px; }
  .dots { position: relative; width: 390px; height: 390px; background: radial-gradient(circle, #fff 0 11px, #111 11.5px 14px, transparent 14.5px) 0 0 / 39px 39px; }
  .dots::after { content: ""; position: absolute; left: 0; top: 0; width: 100%; height: 30%; background: radial-gradient(circle, var(--hl) 0 11px, #111 11.5px 14px, transparent 14.5px) 0 0 / 39px 39px; }
  .track { position: relative; height: 8px; background: var(--toner); margin: 26px 12px 8px; }
  .track b { position: absolute; top: -11px; left: 44%; width: 24px; height: 24px; margin-left: -12px; border: 3px solid var(--toner); background: var(--hl); border-radius: 50%; }
  .ends { display: flex; justify-content: space-between; font-size: 18px; font-weight: 600; }
  .idea { padding: 10px 0 14px; border-bottom: 2.5px dashed var(--toner); }
  .idea:nth-of-type(3) { border-bottom: 0; }
  .idea span { display: block; }
  .idea b { display: inline-block; margin-top: 6px; padding: 0 12px; border: 3px solid var(--toner); background: var(--sky); rotate: -3deg; font-size: 20px; letter-spacing: .04em; }
  .idea b.no { background: var(--pink); rotate: 3deg; }
  .step { margin: 0 0 30px; padding: 6px 14px; border: 3px solid var(--toner); background: var(--butter); font-weight: 600; text-align: center; position: relative; }
  .step:nth-child(even) { background: var(--pink); }
  .step + .step::before { content: "\2193"; position: absolute; left: 50%; top: -34px; translate: -50% 0; font-size: 26px; }
  .step:nth-child(5) { margin-bottom: 0; background: #fff; box-shadow: 4px 4px 0 var(--toner); }
  .fig.photo { padding: 10px 10px 12px; }
  .fig.photo img { display: block; width: 100%; border: 2.5px solid var(--toner); box-sizing: border-box; }
  .fig small { font-size: 14px; color: #555; }
  .turk { position: relative; overflow: hidden; border: 2.5px solid var(--toner); }
  .fig.photo .turk img { border: 0; }
  .fig.photo .turk .arm { position: absolute; left: 18%; top: 10.977%; width: 26%; height: 36.224%; transform-origin: 87.69% 55.45%; }
  .turk .flame { position: absolute; width: 9%; aspect-ratio: 1; translate: -50% -50%; border-radius: 50%; background: radial-gradient(rgba(255,214,110,.95), rgba(255,170,60,.45) 35%, transparent 68%); mix-blend-mode: screen; opacity: 0; }
  .skybox { position: relative; overflow: hidden; aspect-ratio: 900 / 507; border: 2.5px solid var(--toner); box-sizing: border-box; }
  .skybox .sky { position: absolute; top: 0; bottom: 0; left: 0; width: 400%; background: url(air-canada-sky.jpg) 0 0 / 50% 100% repeat-x; }
  .fig.photo .skybox img { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
  .tokrow { margin: 0 0 12px; }
  .toklabel { font-size: 21px; margin-bottom: 4px; }
  .toklabel b { background: var(--toner); color: #fff; padding: 0 8px; margin-left: 8px; font-size: 18px; }
  .toks { display: flex; flex-wrap: wrap; gap: 5px; }
  .toks span { font-family: monospace; font-size: 23px; font-weight: 700; padding: 1px 9px; border: 2.5px solid var(--toner); background: var(--sky); white-space: pre; }
  .toks span:nth-child(4n+2) { background: var(--hl); }
  .toks span:nth-child(4n+3) { background: var(--peach); }
  .toks span:nth-child(4n) { background: #fff; }
  .embed { display: flex; align-items: center; gap: 16px; padding: 16px 18px; font-family: monospace; font-size: 25px; }
  .embed .tokchip { font-weight: 700; padding: 4px 16px; border: 3px solid var(--toner); background: var(--hl); box-shadow: 4px 4px 0 var(--toner); }
  .embed .arrow { font-size: 40px; font-family: sans-serif; }
  .embed .nums { display: flex; flex-wrap: wrap; gap: 6px; }
  .embed .nums span { padding: 2px 9px; border: 2.5px solid var(--toner); background: var(--sky); }
  .embed .nums span:nth-child(even) { background: var(--butter); }
  .embed .nums span.more { background: #fff; border-style: dashed; }
  .chips { display: flex; gap: 12px; margin: 6px 0 14px; }
  .chips span { font-family: monospace; font-weight: 700; padding: 2px 16px; border: 3px solid var(--toner); background: var(--sky); box-shadow: 4px 4px 0 var(--toner); }
  .chips span:nth-child(2) { background: var(--hl); }
  .chips span:nth-child(3) { background: var(--peach); }
  .wide-fig { background: #fff; border: 3px solid var(--toner); box-shadow: 8px 8px 0 var(--toner); padding: 8px 14px; margin: 6px 0 14px; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  svg text { font-weight: 600; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l1-grow { from { width: 0; } }
    @keyframes l1-arm { 0%, 14% { rotate: 6deg; } 34%, 78% { rotate: 0deg; } 94%, 100% { rotate: 6deg; } }
    .fig.photo .turk .arm { animation: l1-arm 8s ease-in-out infinite; }
    @keyframes l1-flame { 0% { opacity: .55; scale: .9; } 20% { opacity: .9; scale: 1.08; } 45% { opacity: .6; scale: .95; } 70% { opacity: 1; scale: 1.12; } 100% { opacity: .55; scale: .9; } }
      .turk .flame { animation: l1-flame 1.7s ease-in-out infinite both; }
    .turk .flame.b { animation-duration: 2.3s; }
    @keyframes l1-sky { from { translate: -50% 0; } to { translate: 0 0; } }
    .skybox .sky { animation: l1-sky 50s linear infinite; }
    @keyframes l1-wipe { from { clip-path: inset(0 100% 0 0); } to { clip-path: inset(0 0 0 0); } }
    @keyframes l1-pop { from { opacity: 0; scale: 0; } }
    @keyframes l1-draw { from { stroke-dashoffset: 1; opacity: 0; } 10% { opacity: 1; } }
    @keyframes l1-in { from { opacity: 0; } }
    @keyframes l1-gap { from { gap: 0; } }
    @keyframes l1-knob { from { left: 0; } 50% { left: 44%; } to { left: 100%; } }
    @keyframes l1-t2 { from { width: 4.6%; } 50% { width: 54%; } to { width: 73.5%; } }
    @keyframes l1-t3 { from { width: .02%; } 50% { width: 17%; } to { width: 41.4%; } }
    .bars .bar i { animation: l1-grow .7s .9s both; }
    .bars .bar:nth-child(2) i { animation-delay: 1.2s; }
    .bars .bar:nth-child(3) i { animation-delay: 1.5s; }
    .dots::after { animation: l1-wipe 1.6s 1s both steps(10); }
    .temp .track b { animation: l1-knob 4.5s 1s ease-in-out infinite alternate both; }
    .temp .bar:nth-child(2) i { animation: l1-t2 4.5s 1s ease-in-out infinite alternate both; }
    .temp .bar:nth-child(3) i { animation: l1-t3 4.5s 1s ease-in-out infinite alternate both; }
    .idea b { animation: l1-pop .4s both; animation-delay: calc(var(--d) * 1s); }
    .step { animation: l1-in .45s both; animation-delay: calc(var(--d) * 1s); }
    .chips { animation: l1-gap .7s 1.1s both !important; }
    @keyframes l1-sort { from, 72% { translate: var(--dx) var(--dy); } to { translate: 0 0; } }
    .mv { animation: l1-sort 6.5s cubic-bezier(.6,0,.3,1) both; }
    .pop { transform-box: fill-box; transform-origin: center; animation: l1-pop .4s both; animation-delay: calc(var(--d) * 1s); }
    .draw { stroke-dasharray: 1; animation: l1-draw .7s both; animation-delay: calc(var(--d) * 1s); }
    .fade { animation: l1-in .4s both; animation-delay: calc(var(--d) * 1s); }
  }
---

<!-- _class: lead -->

# Lesson 1: What AI is

From Prompt to Product: Vibe Coding Your Next Venture

**Vibe coding:** you say what you want in plain English, AI writes the code, and you check it and steer.

---

<!-- _class: why big viz -->

## Why it matters for your venture

<style scoped>section { font-size: 31px; }</style>

<div class="fig photo" style="top:150px"><div class="skybox"><div class="sky"></div><img src="air-canada-plane.webp" alt="An Air Canada Boeing 787 in flight"></div><div class="cap"><b>2024:</b> Air Canada's chatbot made up a refund policy. A tribunal made the airline honour it.<br><small>Photo: Steve Knight, CC BY 2.0</small></div></div>

Before you put AI into a product, you need to know what it does reliably and where it makes things up. That decides which ideas are worth building.

**Read this week:**

- How LLMs Work (TheHowPage, interactive, 20 min)
- AI, tools and transformation (Benedict Evans, 10 min)

---

<!-- _class: sky bigger clip -->
<!-- _paginate: skip -->

## AI won't take your job

Not in the short term. Someone who **understands AI** will.

**AI is a skill**, like computers, then Microsoft Office. The people who learned those first got ahead.

<p class="small">Prof. Scott Galloway, NYU Stern. <a href="https://www.instagram.com/reel/C-bD_KcvTlw/">Watch on Instagram</a></p>

<iframe class="clip-frame" src="https://www.instagram.com/reel/C-bD_KcvTlw/embed/" title="Scott Galloway: AI won't take your job" scrolling="no" allowfullscreen allow="autoplay; encrypted-media; fullscreen"></iframe>

---

<!-- _class: sky big viz -->

## Some big companies are still betting on humans for the long term

<style scoped>section { font-size: 26px; } h2 { font-size: 36px; margin-bottom: 14px; }</style>

<div class="fig photo" style="top:160px"><img src="garman-reinvent.jpg" alt="Matt Garman on stage with his arms spread wide, in front of a screen showing his name and AWS"><div class="cap">Matt Garman, CEO of Amazon Web Services, at its 2024 conference.<br><small>Photo: Amazon Web Services / Noah Berge</small></div></div>

The headlines say AI will take every job, and many companies are cutting junior hiring. Amazon is betting the other way:

- Amazon hired **11,000** interns and new graduates in 2026, so it has people who know AI **ten years from now**
- Its cloud chief on replacing juniors with AI (2025): "one of the dumbest things I've ever heard"

**Why:** AI is fast and cheap, and it **makes things up**. Someone who knows the work has to check it.

<p class="small">Matt Garman, CEO of Amazon Web Services, interviewed by Casey Newton. <a href="https://www.platformer.news/matt-garman-aws-ceo-interview-ai-jobs/">Platformer, June 2026</a></p>

---

<!-- _class: sky big viz -->

## But the bar is higher

<style scoped>section { font-size: 27px; }</style>

<div class="fig"><svg viewBox="0 0 400 330"><defs><marker id="ah24" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text x="4" y="20" font-size="17">WORK EXPECTED OF EACH PERSON</text><rect class="fade" style="--d:1.90" x="30" y="148" width="64" height="52" fill="var(--hl)" stroke="#111" stroke-width="3" stroke-dasharray="7 5"/><rect x="30" y="200" width="64" height="62" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="62" y="284" font-size="15" text-anchor="middle">New hire</text><path class="draw" style="--d:1.90" pathLength="1" d="M62 222 V162" stroke="#111" stroke-width="3.5" stroke-dasharray="1" fill="none" marker-end="url(#ah24)"/><rect class="fade" style="--d:2.15" x="122" y="110" width="64" height="52" fill="var(--hl)" stroke="#111" stroke-width="3" stroke-dasharray="7 5"/><rect x="122" y="162" width="64" height="100" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="154" y="284" font-size="15" text-anchor="middle">Mid-level</text><path class="draw" style="--d:2.15" pathLength="1" d="M154 184 V124" stroke="#111" stroke-width="3.5" stroke-dasharray="1" fill="none" marker-end="url(#ah24)"/><rect class="fade" style="--d:2.40" x="214" y="72" width="64" height="52" fill="var(--hl)" stroke="#111" stroke-width="3" stroke-dasharray="7 5"/><rect x="214" y="124" width="64" height="138" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="246" y="284" font-size="15" text-anchor="middle">Senior</text><path class="draw" style="--d:2.40" pathLength="1" d="M246 146 V86" stroke="#111" stroke-width="3.5" stroke-dasharray="1" fill="none" marker-end="url(#ah24)"/><rect class="fade" style="--d:2.65" x="306" y="34" width="64" height="52" fill="var(--hl)" stroke="#111" stroke-width="3" stroke-dasharray="7 5"/><rect x="306" y="86" width="64" height="176" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="338" y="284" font-size="15" text-anchor="middle">Lead</text><path class="draw" style="--d:2.65" pathLength="1" d="M338 108 V48" stroke="#111" stroke-width="3.5" stroke-dasharray="1" fill="none" marker-end="url(#ah24)"/><line x1="14" y1="262" x2="388" y2="262" stroke="#111" stroke-width="3"/><rect x="30" y="300" width="18" height="18" fill="var(--sky)" stroke="#111" stroke-width="2.5"/><text x="54" y="315" font-size="15">before AI</text><rect x="168" y="300" width="18" height="18" fill="var(--hl)" stroke="#111" stroke-width="2.5" stroke-dasharray="5 4"/><text x="192" y="315" font-size="15">added with AI</text></svg><div class="cap">A sketch of the idea, not measured data.</div></div>

The jobs stay. What each job asks for goes up. New hires have to **"seniorize"**:

- Starter tasks go to AI: first drafts, slides, gathering information
- New hires **direct AI and check its work**: judgment from day one
- Nearly **30%** of hiring managers: the same number of entry-level hires, doing higher-level work with AI

So you need to **understand AI** and be able to check it. That is one goal of this course.

<p class="small">"Seniorize": <a href="https://www.theguardian.com/technology/2026/dec/22/new-entry-level-jobs-ai">The Guardian, 22 Dec 2026</a>. Survey: Northeastern University, Nov 2026.</p>

---

<!-- _class: big -->

## From a research paper to ChatGPT in five years

<style scoped>section { font-size: 22px; } h2 { margin-bottom: 12px; } .wide-fig { margin-bottom: 12px; } ul { margin: 0; } li { margin: 2px 0; } p.small { font-size: 16px; margin-top: 8px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 340" role="img" aria-label="A timeline from 2017 to November 2022. Each model is drawn as a square whose area is its size: the 2017 paper, GPT-1 and GPT-2 are tiny dots, and GPT-3 is a huge square. Under each is the text it learned from and an estimate of what it cost to train, rising from about 1,000 dollars to millions. The last step is ChatGPT, with 100 million users in two months."><path class="draw" style="--d:.2" pathLength="1" d="M124 20H1100" stroke="#111" stroke-width="4" fill="none"/><g font-size="13"><text x="6" y="150">SIZE</text><text x="6" y="262">LEARNED</text><text x="6" y="279">FROM</text><text x="6" y="313">COST TO</text><text x="6" y="330">TRAIN</text></g><line x1="6" y1="240" x2="1104" y2="240" stroke="#111" stroke-width="2" stroke-dasharray="3 7"/><line x1="6" y1="292" x2="1104" y2="292" stroke="#111" stroke-width="2" stroke-dasharray="3 7"/><g class="fade" style="--d:0.4"><rect x="181.0" y="5" width="76" height="30" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="219" y="27" font-size="18" text-anchor="middle">2017</text><text x="219" y="62" font-size="21" font-weight="800" text-anchor="middle">Google's paper</text><text x="219" y="229" font-size="14" font-weight="400" font-family="sans-serif" text-anchor="middle">213 million parameters</text><text x="219" y="262" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">Translated</text><text x="219" y="280" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">sentences</text><text x="219" y="322" font-size="19" font-weight="800" text-anchor="middle">about $1,000</text></g><rect class="pop" style="--d:0.7" x="216.8" y="203.5" width="4.5" height="4.5" fill="var(--hl)" stroke="#111" stroke-width="2"/><g class="fade" style="--d:1.3"><rect x="379.0" y="5" width="76" height="30" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="417" y="27" font-size="18" text-anchor="middle">2018</text><text x="417" y="62" font-size="21" font-weight="800" text-anchor="middle">GPT-1</text><text x="417" y="229" font-size="14" font-weight="400" font-family="sans-serif" text-anchor="middle">117 million parameters</text><text x="417" y="262" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">7,000 self-published</text><text x="417" y="280" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">novels, scraped</text><text x="417" y="322" font-size="19" font-weight="800" text-anchor="middle">under $10,000</text></g><rect class="pop" style="--d:1.6" x="415.3" y="204.6" width="3.4" height="3.4" fill="var(--hl)" stroke="#111" stroke-width="2"/><g class="fade" style="--d:2.2"><rect x="577.0" y="5" width="76" height="30" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="615" y="27" font-size="18" text-anchor="middle">2019</text><text x="615" y="62" font-size="21" font-weight="800" text-anchor="middle">GPT-2</text><text x="615" y="229" font-size="14" font-weight="400" font-family="sans-serif" text-anchor="middle">1.5 billion parameters</text><text x="615" y="262" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">8 million web pages</text><text x="615" y="280" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">linked from Reddit</text><text x="615" y="322" font-size="19" font-weight="800" text-anchor="middle">about $43,000</text></g><rect class="pop" style="--d:2.5" x="609.0" y="196.0" width="12" height="12" fill="var(--hl)" stroke="#111" stroke-width="2"/><g class="fade" style="--d:3.2"><rect x="775.0" y="5" width="76" height="30" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="813" y="27" font-size="18" text-anchor="middle">2020</text><text x="813" y="62" font-size="21" font-weight="800" text-anchor="middle">GPT-3</text><text x="813" y="229" font-size="14" font-weight="400" font-family="sans-serif" text-anchor="middle">175 billion parameters</text><text x="813" y="262" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">Much of the public web,</text><text x="813" y="280" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">books and Wikipedia</text><text x="813" y="322" font-size="19" font-weight="800" text-anchor="middle">$4.6 to $12 million</text></g><rect class="pop" style="--d:3.5" x="748.0" y="78.0" width="130" height="130" fill="var(--sky)" stroke="#111" stroke-width="3"/><g class="fade" style="--d:4.8"><rect x="956.0" y="5" width="110" height="30" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="1011" y="27" font-size="18" text-anchor="middle">Nov 2022</text><text x="1011" y="62" font-size="21" font-weight="800" text-anchor="middle">ChatGPT</text><text x="1011" y="229" font-size="14" font-weight="400" font-family="sans-serif" text-anchor="middle">GPT-3.5: size not published</text><text x="1011" y="262" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">The same kind of text,</text><text x="1011" y="280" font-size="14.5" font-weight="400" font-family="sans-serif" text-anchor="middle">plus example chats</text><text x="1011" y="322" font-size="16" font-weight="800" text-anchor="middle">a few million, at a guess</text></g><g class="pop" style="--d:5.2"><path d="M919 96H1103V172H971L949 198V172H919Z" fill="var(--hl)" stroke="#111" stroke-width="3" stroke-linejoin="round"/><text x="1011" y="128" font-size="19" font-weight="800" text-anchor="middle">100 million users</text><text x="1011" y="154" font-size="17" text-anchor="middle">in two months</text></g></svg></div>

- **LLM** = large language model. Each one predicts the next word. What grew: **the text** and **the model**
- **Parameters** are the model's **weights**: the numbers that training sets. More parameters, bigger model
- The text was copied from the web. The writers were not asked or paid. The New York Times case against OpenAI is still in court

<p class="small">Each square's area is the model's size. No company published a cost: these are outside estimates. Sources on the lesson page.</p>

---

<!-- _class: big viz -->

## Generational fumble by Google

<style scoped>section { font-size: 23px; } @media screen and (prefers-reduced-motion: no-preference) { @keyframes l1-fumble { 0% { transform: translate(-34px,-123px) rotate(8deg); animation-timing-function: ease-in; } 30% { transform: translate(-22px,-14px) rotate(100deg); animation-timing-function: ease-out; } 46% { transform: translate(-12px,-52px) rotate(230deg); animation-timing-function: ease-in; } 62% { transform: translate(-2px,-2px) rotate(350deg); animation-timing-function: ease-out; } 74% { transform: translate(5px,-18px) rotate(440deg); animation-timing-function: ease-in; } 86% { transform: translate(10px,0) rotate(520deg); } 100% { transform: translate(14px,0) rotate(540deg); } } @keyframes l1-trail { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } } .trail { animation: l1-trail .6s .6s ease-in both; } .ball { transform-box: fill-box; transform-origin: center; animation: l1-fumble 2s .6s linear both; } }</style>

<div class="fig" style="top:150px"><svg viewBox="0 0 400 320" role="img" aria-label="A cartoon football player in a white helmet with the Google G logo on its side, a blue jersey numbered 17 and green pants, sprinting with both gloved hands out and a shocked face while the football falls to the ground in front of him and tumbles away"><defs><mask id="l1-trail" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="320"><path class="trail" pathLength="1" d="M308 172 Q322 206 319 240" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-dasharray="1"/></mask></defs><line x1="14" y1="298" x2="386" y2="298" stroke="#111" stroke-width="4"/><path d="M308 172 Q322 206 319 240" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round" stroke-dasharray="3 11" mask="url(#l1-trail)"/><g stroke="#111" stroke-width="3" stroke-linecap="round"><line x1="60" y1="298" x2="60" y2="288"/><line x1="150" y1="298" x2="150" y2="288"/><line x1="280" y1="298" x2="280" y2="288"/></g><circle cx="176.0" cy="202.0" r="16.0" fill="#111"/><polygon points="162.8,193.0 135.7,239.0 156.3,253.0 189.2,211.0" fill="#111"/><circle cx="146.0" cy="246.0" r="12.5" fill="#111"/><polygon points="140.6,234.7 99.9,257.4 108.1,274.6 151.4,257.3" fill="#111"/><circle cx="104.0" cy="266.0" r="9.5" fill="#111"/><circle cx="176.0" cy="202.0" r="12.0" fill="#2a8a45"/><polygon points="166.1,195.2 139.0,241.2 153.0,250.8 185.9,208.8" fill="#2a8a45"/><circle cx="146.0" cy="246.0" r="8.5" fill="#c5362a"/><polygon points="142.3,238.3 101.6,261.0 106.4,271.0 149.7,253.7" fill="#c5362a"/><circle cx="104.0" cy="266.0" r="5.5" fill="#c5362a"/><g transform="translate(101,270) rotate(52)"><path d="M-9 -5 L9 -5 Q25 -1 27 10 L-11 10 Q-13 2 -9 -5 Z" fill="#111"/></g><g transform="rotate(12 190 202)"><circle cx="214.0" cy="136.0" r="14.0" fill="#111"/><polygon points="204.4,146.2 244.1,180.3 259.9,163.7 223.6,125.8" fill="#111"/><circle cx="252.0" cy="172.0" r="11.5" fill="#111"/><polygon points="257.1,182.3 288.2,164.5 279.8,147.5 246.9,161.7" fill="#111"/><circle cx="284.0" cy="156.0" r="9.5" fill="#111"/><circle cx="288.5" cy="153.8" r="14.0" fill="#111"/><circle cx="293.8" cy="142.1" r="8.3" fill="#111"/><circle cx="300.1" cy="148.0" r="8.3" fill="#111"/><circle cx="301.0" cy="156.4" r="8.3" fill="#111"/><circle cx="281.3" cy="143.9" r="8.1" fill="#111"/><circle cx="214.0" cy="136.0" r="10.0" fill="#3367d6"/><polygon points="207.1,143.3 246.8,177.4 257.2,166.6 220.9,128.7" fill="#3367d6"/><circle cx="252.0" cy="172.0" r="7.5" fill="#f0c49a"/><polygon points="255.4,178.7 286.5,160.9 281.5,151.1 248.6,165.3" fill="#f0c49a"/><circle cx="284.0" cy="156.0" r="5.5" fill="#f0c49a"/><circle cx="288.5" cy="153.8" r="10.5" fill="#FBBC05"/><circle cx="293.8" cy="142.1" r="4.8" fill="#FBBC05"/><circle cx="300.1" cy="148.0" r="4.8" fill="#FBBC05"/><circle cx="301.0" cy="156.4" r="4.8" fill="#FBBC05"/><circle cx="281.3" cy="143.9" r="4.6" fill="#FBBC05"/></g><circle cx="196.0" cy="204.0" r="16.0" fill="#111"/><polygon points="185.4,216.0 223.7,245.3 240.3,226.7 206.6,192.0" fill="#111"/><circle cx="232.0" cy="236.0" r="12.5" fill="#111"/><polygon points="220.0,232.6 210.9,275.4 229.1,280.6 244.0,239.4" fill="#111"/><circle cx="220.0" cy="278.0" r="9.5" fill="#111"/><g class="ball"><g transform="translate(340,279) rotate(-6)"><path d="M-36 0 Q0 -30 36 0 Q0 30 -36 0Z" fill="#9a5a2c" stroke="#111" stroke-width="4" stroke-linejoin="round"/><g stroke="#fff" stroke-width="3.2" stroke-linecap="round"><line x1="-14" y1="0" x2="14" y2="0"/><line x1="-9" y1="-5" x2="-9" y2="5"/><line x1="0" y1="-5" x2="0" y2="5"/><line x1="9" y1="-5" x2="9" y2="5"/></g></g></g><ellipse cx="187" cy="205" rx="31" ry="18" fill="#34A853" stroke="#111" stroke-width="4"/><circle cx="196.0" cy="204.0" r="12.0" fill="#34A853"/><polygon points="188.0,213.0 226.4,242.4 237.6,229.6 204.0,195.0" fill="#34A853"/><circle cx="232.0" cy="236.0" r="8.5" fill="#EA4335"/><polygon points="223.8,233.7 214.7,276.5 225.3,279.5 240.2,238.3" fill="#EA4335"/><circle cx="220.0" cy="278.0" r="5.5" fill="#EA4335"/><g transform="translate(220,286)"><path d="M-9 -5 L9 -5 Q25 -1 27 10 L-11 10 Q-13 2 -9 -5 Z" fill="#111"/></g><g transform="rotate(12 190 202)"><path d="M158 110 Q142 112 140 128 Q141 140 152 148 Q152 178 156 200 L222 206 Q232 178 240 150 Q252 144 252 130 Q250 114 236 110 Q196 101 158 110 Z" fill="#4285F4" stroke="#111" stroke-width="4" stroke-linejoin="round"/><text x="194" y="184" font-size="32" font-weight="800" fill="#fff" stroke="#111" stroke-width="1.5" text-anchor="middle">17</text><ellipse cx="229" cy="78" rx="23" ry="27" fill="#f0c49a" stroke="#111" stroke-width="4"/><circle cx="225" cy="68" r="7.5" fill="#fff" stroke="#111" stroke-width="2.5"/><circle cx="227" cy="71" r="3.2" fill="#111"/><circle cx="241" cy="69" r="6.2" fill="#fff" stroke="#111" stroke-width="2.5"/><circle cx="242.5" cy="72" r="2.8" fill="#111"/><g stroke="#111" stroke-width="3.2" stroke-linecap="round"><line x1="218" y1="57" x2="228" y2="54"/><line x1="237" y1="55" x2="245" y2="58"/></g><ellipse cx="234" cy="92" rx="5" ry="6.5" fill="#111"/><path d="M232 43 A42 42 0 1 0 206 111.6 L224 110 Q232 101 222 94 L211 76 Q211 56 232 43 Z" fill="#fff" stroke="#111" stroke-width="5" stroke-linejoin="round"/><g transform="translate(164,52) scale(.78)"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></g><g fill="none" stroke="#555" stroke-width="3.5" stroke-linecap="round"><path d="M232 43 Q286 74 224 110"/><path d="M212 81 Q240 78 259 80"/></g><circle cx="232.0" cy="130.0" r="14.0" fill="#111"/><polygon points="228.3,143.5 264.9,151.1 271.1,128.9 235.7,116.5" fill="#111"/><circle cx="268.0" cy="140.0" r="11.5" fill="#111"/><polygon points="276.1,148.1 300.7,120.7 287.3,107.3 259.9,131.9" fill="#111"/><circle cx="294.0" cy="114.0" r="9.5" fill="#111"/><circle cx="297.5" cy="110.5" r="14.0" fill="#111"/><circle cx="298.9" cy="97.7" r="8.3" fill="#111"/><circle cx="306.7" cy="101.3" r="8.3" fill="#111"/><circle cx="310.3" cy="109.1" r="8.3" fill="#111"/><circle cx="287.6" cy="103.4" r="8.1" fill="#111"/><circle cx="232.0" cy="130.0" r="10.0" fill="#4285F4"/><polygon points="229.3,139.6 266.0,147.2 270.0,132.8 234.7,120.4" fill="#4285F4"/><circle cx="268.0" cy="140.0" r="7.5" fill="#f0c49a"/><polygon points="273.3,145.3 297.9,117.9 290.1,110.1 262.7,134.7" fill="#f0c49a"/><circle cx="294.0" cy="114.0" r="5.5" fill="#f0c49a"/><circle cx="297.5" cy="110.5" r="10.5" fill="#FBBC05"/><circle cx="298.9" cy="97.7" r="4.8" fill="#FBBC05"/><circle cx="306.7" cy="101.3" r="4.8" fill="#FBBC05"/><circle cx="310.3" cy="109.1" r="4.8" fill="#FBBC05"/><circle cx="287.6" cy="103.4" r="4.6" fill="#FBBC05"/></g><g fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"><line x1="340" y1="112" x2="352" y2="96"/><line x1="350" y1="128" x2="372" y2="120"/></g></svg><div class="cap">2017: invented the Transformer. 2022: watched OpenAI ship ChatGPT.</div></div>

- **Google** invented the Transformer in 2017, then was slow to ship
  - Bard, its answer to ChatGPT, got a fact wrong in its first demo. Google's value fell about **$100 billion** that day
- **OpenAI** shipped ChatGPT in November 2022 and made the splash
- **Anthropic** shipped **Claude Code** in February 2025
  - A **harness**: the model can read your files, write code and run it
  - OpenAI and Google released their own within months
- **Today** nobody is far ahead: the top models from four companies are nearly tied, each with its own strengths

<p class="small">Bard: NPR, Feb 2023. Claude Code: Anthropic, Feb 2025. Nearly tied: Stanford AI Index 2026 (within 25 points on the Arena rating).</p>

---

<!-- _class: sky viz -->

## Today

<style scoped>section { font-size: 31px; }</style>

<div class="fig photo" style="top:120px"><div class="turk"><img src="mechanical-turk-bg.jpg" alt="A 1789 drawing of the Mechanical Turk chess machine, cut away to show a man hidden inside"><img class="arm" src="mechanical-turk-arm.webp" alt=""><div class="flame" style="left:38%;top:77.2%"></div><div class="flame b" style="left:62.5%;top:76.2%"></div></div><div class="cap"><b>1770:</b> a chess-playing "machine" that toured Europe. The secret was a person hidden inside. Today we open up a modern one. AI isn't magic. It's math.<br><small>Drawing: Joseph Racknitz, 1789, public domain</small></div></div>

- What a language model actually does: predict the next word
- Temperature: how adventurous it is
- Tokens and embeddings: how it sees text
- Attention, and the 2017 paper behind today's AI
- Training vs. inference (using a model)
- Why models make things up
- Hands-on: the lesson 1 explorer, then build your first tool

---

<!-- _class: big viz -->

## Probability: how likely, out of 100 tries

<div class="fig" style="top:112px"><svg viewBox="0 0 390 390"><circle class="mv" style="--dx:0px;--dy:-117px" cx="19.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:0px;--dy:-117px" cx="58.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:0px;--dy:-117px" cx="97.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:0px;--dy:-117px" cx="136.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:156px;--dy:0px"><path class="pop" style="--d:1.00" transform="translate(19.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:39px;--dy:-117px" cx="175.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:195px;--dy:0px"><path class="pop" style="--d:1.05" transform="translate(58.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:195px;--dy:0px"><path class="pop" style="--d:1.10" transform="translate(97.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:195px;--dy:0px"><path class="pop" style="--d:1.15" transform="translate(136.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:195px;--dy:0px"><path class="pop" style="--d:1.20" transform="translate(175.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-195px;--dy:-78px" cx="214.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-156px;--dy:39px"><path class="pop" style="--d:1.25" transform="translate(214.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:-156px;--dy:39px"><path class="pop" style="--d:1.30" transform="translate(253.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-117px;--dy:-78px" cx="253.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-117px;--dy:-78px" cx="292.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-78px;--dy:39px"><path class="pop" style="--d:1.35" transform="translate(292.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-78px;--dy:-78px" cx="331.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:-78px" cx="370.5" cy="136.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:312px;--dy:-117px" cx="19.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:39px;--dy:39px"><path class="pop" style="--d:1.40" transform="translate(331.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-39px;--dy:-78px" cx="58.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-78px" cx="97.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-78px" cx="136.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-78px" cx="175.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-78px" cx="214.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-78px" cx="253.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-78px" cx="292.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-78px;--dy:78px"><path class="pop" style="--d:1.45" transform="translate(370.5 19.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:312px;--dy:39px"><path class="pop" style="--d:1.50" transform="translate(19.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:39px;--dy:-78px" cx="331.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-39px;--dy:78px"><path class="pop" style="--d:1.55" transform="translate(58.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-312px;--dy:-39px" cx="370.5" cy="175.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="19.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="58.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="97.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="136.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="175.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="214.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="253.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:78px;--dy:-78px" cx="292.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-312px;--dy:-39px" cx="331.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-39px;--dy:117px"><path class="pop" style="--d:1.60" transform="translate(97.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-273px;--dy:-39px" cx="370.5" cy="214.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:117px;--dy:-78px" cx="19.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:117px;--dy:-78px" cx="58.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:117px;--dy:-78px" cx="97.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:117px;--dy:117px"><path class="pop" style="--d:1.65" transform="translate(136.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:156px;--dy:-78px" cx="136.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:156px;--dy:-78px" cx="175.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:156px;--dy:-78px" cx="214.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-156px;--dy:156px"><path class="pop" style="--d:1.70" transform="translate(175.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-195px;--dy:-39px" cx="253.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-195px;--dy:-39px" cx="292.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-78px;--dy:156px"><path class="pop" style="--d:1.75" transform="translate(214.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:-78px;--dy:156px"><path class="pop" style="--d:1.80" transform="translate(253.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:-78px;--dy:156px"><path class="pop" style="--d:1.85" transform="translate(292.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-78px;--dy:-39px" cx="331.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:-39px" cx="370.5" cy="253.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:312px;--dy:-78px" cx="19.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:312px;--dy:-78px" cx="58.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:-39px" cx="97.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:-39px" cx="136.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:-39px" cx="175.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:-39px" cx="214.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-156px;--dy:195px"><path class="pop" style="--d:1.90" transform="translate(331.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-39px;--dy:-39px" cx="253.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-39px" cx="292.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-39px;--dy:-39px" cx="331.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-39px;--dy:195px"><path class="pop" style="--d:1.95" transform="translate(370.5 58.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:0px;--dy:-39px" cx="370.5" cy="292.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:0px;--dy:195px"><path class="pop" style="--d:2.00" transform="translate(19.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:39px;--dy:-39px" cx="19.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:39px;--dy:195px"><path class="pop" style="--d:2.05" transform="translate(58.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:78px;--dy:-39px" cx="58.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:78px;--dy:195px"><path class="pop" style="--d:2.10" transform="translate(97.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:117px;--dy:-39px" cx="97.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:117px;--dy:-39px" cx="136.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:156px;--dy:195px"><path class="pop" style="--d:2.15" transform="translate(136.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:156px;--dy:-39px" cx="175.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:156px;--dy:-39px" cx="214.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-234px;--dy:0px" cx="253.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-234px;--dy:0px" cx="292.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-234px;--dy:0px" cx="331.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-39px;--dy:234px"><path class="pop" style="--d:2.20" transform="translate(175.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-195px;--dy:0px" cx="370.5" cy="331.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:0px;--dy:234px"><path class="pop" style="--d:2.25" transform="translate(214.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:234px;--dy:-39px" cx="19.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:234px;--dy:-39px" cx="58.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:234px;--dy:-39px" cx="97.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:117px;--dy:234px"><path class="pop" style="--d:2.30" transform="translate(253.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><g class="mv" style="--dx:-273px;--dy:273px"><path class="pop" style="--d:2.35" transform="translate(292.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-78px;--dy:0px" cx="136.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:0px" cx="175.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:0px" cx="214.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:-78px;--dy:0px" cx="253.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-117px;--dy:273px"><path class="pop" style="--d:2.40" transform="translate(331.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:-39px;--dy:0px" cx="292.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><g class="mv" style="--dx:-78px;--dy:273px"><path class="pop" style="--d:2.45" transform="translate(370.5 97.5)" d="M0 -14C6 -5 10 0 10 4A10 10 0 1 1 -10 4C-10 0 -6 -5 0 -14Z" fill="#4aa8d8" stroke="#111" stroke-width="2.5"/></g><circle class="mv" style="--dx:0px;--dy:0px" cx="331.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/><circle class="mv" style="--dx:0px;--dy:0px" cx="370.5" cy="370.5" r="7" fill="var(--butter)" stroke="#111" stroke-width="2.5"/></svg><div class="cap">100 days like today. It rained on 30.</div></div>

A forecast says **30% chance of rain**.

**"Days like today"** means days with the same conditions:

- Overcast, humid, air pressure dropping, wind picking up

Of 100 past days like that, about **30** were rainy.

It can't tell you what happens *this* time. Only how often, over many tries.

---

## A language model predicts the next word

Given some text, it scores every possible next piece.

<style scoped>.pred { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin: 14px 0 18px; } .pcard { background: #fff; border: 4px solid #111; box-shadow: 7px 7px 0 #111; padding: 16px 18px 14px; } .ps { font-size: 25px; font-weight: 600; line-height: 1.25; min-height: 66px; } .pr { display: grid; grid-template-columns: 104px 1fr 70px; align-items: center; gap: 8px; font-size: 22px; margin: 10px 0; } .pr .w { font-weight: 700; } .track { height: 24px; background: #eee; border: 2px solid #111; box-sizing: border-box; overflow: hidden; } .bar { height: 100%; background: #f08fb5; margin: 0; } .pr .n { text-align: right; font-variant-numeric: tabular-nums; } .pn { font-size: 20px; margin-top: 12px; color: #333; } .blank { display: inline-grid; vertical-align: baseline; } .blank > * { grid-area: 1 / 1; } .blank .fill { display: none; } @media screen and (prefers-reduced-motion: no-preference) { @keyframes l1-out { to { opacity: 0; } } .pr .bar { animation: l1-grow .7s both; animation-delay: calc(var(--d) * 1s + .5s); } .pr:nth-child(3) .bar { animation-delay: calc(var(--d) * 1s + .7s); } .pr:nth-child(4) .bar { animation-delay: calc(var(--d) * 1s + .9s); } .blank i { font-style: normal; animation: l1-out .3s both; animation-delay: calc(var(--d) * 1s + 2s); } .blank .fill { display: block; white-space: nowrap; background: #f59ac0; padding: 0 5px; justify-self: start; animation: l1-in .35s both; animation-delay: calc(var(--d) * 1s + 2s); } }</style>

<div class="pred"><div class="pcard fade" style="--d:0.4"><div class="ps">The best way to start a small business is to <b class="blank"><i>___</i><span class="fill">have</span></b></div><div class="pr"><span class="w">have</span><div class="track"><div class="bar" style="width:11.4%"></div></div><span class="n">11.4%</span></div><div class="pr"><span class="w">start</span><div class="track"><div class="bar" style="width:7.3%"></div></div><span class="n">7.3%</span></div><div class="pr"><span class="w">first</span><div class="track"><div class="bar" style="width:5.7%"></div></div><span class="n">5.7%</span></div><div class="pn">Many good answers: no clear winner</div></div><div class="pcard fade" style="--d:1.0"><div class="ps">The capital of France is <b class="blank"><i>___</i><span class="fill">Paris</span></b></div><div class="pr"><span class="w">Paris</span><div class="track"><div class="bar" style="width:49.9%"></div></div><span class="n">49.9%</span></div><div class="pr"><span class="w">____</span><div class="track"><div class="bar" style="width:7.3%"></div></div><span class="n">7.3%</span></div><div class="pr"><span class="w">a</span><div class="track"><div class="bar" style="width:5.8%"></div></div><span class="n">5.8%</span></div><div class="pn">One clear winner. The blank line: it has met this sentence as a quiz question</div></div><div class="pcard fade" style="--d:1.6"><div class="ps">Two plus two equals <b class="blank"><i>___</i><span class="fill">four</span></b></div><div class="pr"><span class="w">four</span><div class="track"><div class="bar" style="width:81.0%"></div></div><span class="n">81.0%</span></div><div class="pr"><span class="w">what</span><div class="track"><div class="bar" style="width:2.3%"></div></div><span class="n">2.3%</span></div><div class="pr"><span class="w">five</span><div class="track"><div class="bar" style="width:1.0%"></div></div><span class="n">1.0%</span></div><div class="pn">Almost certain</div></div></div>

To write a paragraph, it does this over and over, one piece at a time.

<p class="small">Real numbers from the explorer's model, Qwen2.5-7B-Instruct. The rest of each 100% is spread over thousands of other pieces. Left out: a bare space after "equals" (4.5%).</p>

---

<!-- _class: butter -->

## A language model is not yet a chatbot

<style scoped>section { font-size: 29px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 218"><defs><marker id="ah2" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text x="345" y="18" font-size="17">YOU GIVE IT</text><text x="790" y="18" font-size="17">IT GIVES BACK</text><g class="fade" style="--d:0.8"><rect x="4" y="30" width="300" height="80" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="20" y="64" font-size="25">Language model</text><text x="20" y="91" font-size="17" style="font-weight:400">carries on any text</text><rect x="340" y="42" width="380" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text x="356" y="77" font-size="21" style="font-weight:400">The capital of France is ...</text><path d="M726 70 H778" stroke="#111" stroke-width="4" marker-end="url(#ah2)"/><rect x="786" y="42" width="318" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="800" y="77" font-size="21">Paris, or a blank line ______</text></g><g class="fade" style="--d:1.7"><rect x="4" y="128" width="300" height="80" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="20" y="162" font-size="25">Chatbot</text><text x="20" y="189" font-size="17" style="font-weight:400">same model + training on Q and A</text><rect x="340" y="140" width="380" height="56" fill="#fff" stroke="#111" stroke-width="3"/><text x="356" y="175" font-size="21" style="font-weight:400">What is the capital of France?</text><path d="M726 168 H778" stroke="#111" stroke-width="4" marker-end="url(#ah2)"/><rect x="786" y="140" width="318" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="800" y="175" font-size="19">The capital of France is Paris.</text></g></svg></div>

Both **write one piece at a time**. A chatbot is a language model with extra training on questions and answers.

**Today's apps** run that step many times: think, use a tool, check the result. **Lesson 11**.

---

<!-- _class: big viz -->

## Likely is not the same as true

<div class="fig bars"><div class="bar no" style="--w:89"><span>once</span><i></i><span>44.4%</span></div><div class="bar no" style="--w:48"><span>twice</span><i></i><span>24.0%</span></div><div class="bar" style="--w:15"><span>three</span><i></i><span>7.6%</span></div><div class="cap">What the model gave each next word. Pink is wrong.</div></div>

"The word strawberry contains the letter r exactly"

"once" or "twice": about **68 tries in 100**.

The right answer, "three": about **8**.

**Why might the model pick a likely word that's false?**

---

<!-- _class: viz -->

## Temperature

<div class="fig temp"><div class="bar no" style="--w:100"><span>once</span><i></i><span></span></div><div class="bar no" style="--w:54"><span>twice</span><i></i><span></span></div><div class="bar" style="--w:17"><span>three</span><i></i><span></span></div><div class="track"><b></b></div><div class="ends"><span>0.2 low</span><span>high 2.0</span></div><div class="cap">Each word compared with the favourite, as temperature slides up and down.</div></div>

The model picks at random, using the probabilities like weighted dice.

**Temperature** changes the weighting.

- **Low:** favourite words get even more favoured. Choices sharpen.
- **High:** differences flatten. Choices spread.

At **1.0** the model's scores are left as they are.

Older models let you turn this dial. Some of the newest lock it (**lesson 9**). The randomness is still there, which is why the same question can get different answers.

---

<!-- _class: big viz -->

## Live demo: guess the next word

<style scoped>section { font-size: 30px; } .addr { font-size: 21px; line-height: 1.3; width: fit-content; background: #fff; border: 3px solid #111; padding: 6px 14px; margin: 4px 0 6px; } .addr b { font-family: ui-monospace, Menlo, Consolas, monospace; }</style>

<div class="fig photo" style="top:52px; width:370px"><img src="demo-guess.png" alt="The explorer's first tab after a guess: the model's top ten next words as bars, with the guessed word highlighted"><div class="cap">After Reveal: the blue row is your guess.</div></div>

Explorer, tab 1: "Guess the next word"

<p class="addr">Open <b>vasuchettyphd.github.io/ai-dev-course</b><br>then lessons, 01-what-is-ai, explorer</p>

1. Pick a sentence start
2. Type the word **you** think comes next
3. Press **Reveal**
4. Play with the **temperature**. How do the probabilities change?

Do it for 3 sentence starts. Where did your guess rank?

---

<!-- _class: big -->

## Tokens: how the model sees text

The model chops text into pieces called **tokens**.

<div class="tokrow fade" style="--d:0.8"><div class="toklabel">strawberry <b>3 tokens</b>, 1 word</div><div class="toks"><span>str</span><span>aw</span><span>berry</span></div></div>
<div class="tokrow fade" style="--d:1.3"><div class="toklabel">Revenue grew 12.5% to $3,450,000 in Q3. <b>23 tokens</b>, 7 words</div><div class="toks"><span>Revenue</span><span>·grew</span><span>·</span><span>1</span><span>2</span><span>.</span><span>5</span><span>%</span><span>·to</span><span>·$</span><span>3</span><span>,</span><span>4</span><span>5</span><span>0</span><span>,</span><span>0</span><span>0</span><span>0</span><span>·in</span><span>·Q</span><span>3</span><span>.</span></div></div>
<div class="tokrow fade" style="--d:1.8"><div class="toklabel">El cliente quiere un reembolso. <b>9 tokens</b>, 5 words</div><div class="toks"><span>El</span><span>·cliente</span><span>·quiere</span><span>·un</span><span>·re</span><span>emb</span><span>ol</span><span>so</span><span>.</span></div></div>
<div class="tokrow fade" style="--d:2.3"><div class="toklabel">The best way to start a small business is to <b>10 tokens</b>, 10 words</div><div class="toks"><span>The</span><span>·best</span><span>·way</span><span>·to</span><span>·start</span><span>·a</span><span>·small</span><span>·business</span><span>·is</span><span>·to</span></div></div>

<p class="small">A dot (·) marks a space at the start of a piece. Real splits from the explorer's model.</p>

---

<!-- _class: big -->

## Why tokens matter to you

<style scoped>h2 { margin-bottom: 10px; } .wide-fig { margin: 0 0 16px; } .two { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; } .two .wide-fig { margin-bottom: 8px; } p.small { font-size: 15px; margin: 4px 0 0; } @media screen and (prefers-reduced-motion: no-preference) { @keyframes l1-barx { from { transform: scaleX(0); } } .grow { transform-box: fill-box; transform-origin: left center; animation: l1-barx .7s both; animation-delay: calc(var(--d) * 1s); } @keyframes l1-split { from, 40% { translate: var(--dx) 0; } to { translate: 0 0; } } .split { animation: l1-split 2.6s .8s both; } }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 178" role="img" aria-label="A price table per million tokens: Claude Haiku 5.5 costs 10 cents in and 50 cents out, Claude Fable 5.2 costs 8 dollars in and 40 dollars out. Beside it, two bars compare the cost of sending a 10-page report and getting one page back: a tenth of a cent on Haiku, 11 cents on Fable."><text x="4" y="26" font-size="25" font-weight="800">1. You pay by the token</text><text x="322" y="26" font-size="17" style="font-weight:400;font-family:sans-serif">for what you send (in) and what comes back (out)</text><rect x="4" y="44" width="560" height="34" fill="#111"/><text x="14" y="67" font-size="16" fill="#fff" style="fill:#fff">Per million tokens (about 1,100 pages)</text><text x="408" y="67" font-size="16" style="fill:#fff">In</text><text x="488" y="67" font-size="16" style="fill:#fff">Out</text><rect x="4" y="78" width="560" height="44" fill="#fff" stroke="#111" stroke-width="2.5"/><rect x="4" y="122" width="560" height="44" fill="#fff" stroke="#111" stroke-width="2.5"/><path d="M394 78V166M474 78V166" stroke="#111" stroke-width="2.5"/><text x="14" y="107" font-size="18" style="font-weight:400;font-family:sans-serif">Claude Haiku 5.5, the cheapest</text><text x="408" y="107" font-size="19">$0.10</text><text x="488" y="107" font-size="19">$0.50</text><text x="14" y="151" font-size="18" style="font-weight:400;font-family:sans-serif">Claude Fable 5.2, the most capable</text><text x="408" y="151" font-size="19">$8</text><text x="488" y="151" font-size="19">$40</text><g class="fade" style="--d:.8"><path d="M612 50h40l14 14v50h-54z" fill="var(--butter)" stroke="#111" stroke-width="3" stroke-linejoin="round"/><path d="M652 50v14h14" fill="none" stroke="#111" stroke-width="3" stroke-linejoin="round"/><path d="M621 76h34M621 87h34M621 98h22" stroke="#111" stroke-width="2.5"/><text x="682" y="68" font-size="19">A 10-page report in,</text><text x="682" y="92" font-size="19">one page out</text><text x="606" y="144" font-size="17">Haiku</text><text x="606" y="170" font-size="17">Fable</text></g><rect class="grow" style="--d:1.5" x="672" y="130" width="3" height="18" fill="var(--hl)" stroke="#111" stroke-width="2"/><text class="fade" style="--d:1.7" x="686" y="145" font-size="18" font-weight="800">a tenth of a cent</text><rect class="grow" style="--d:2.2" x="672" y="156" width="290" height="18" fill="var(--hl)" stroke="#111" stroke-width="2"/><text class="fade" style="--d:2.9" x="974" y="171" font-size="18" font-weight="800">11 cents</text></svg></div>

<div class="two"><div class="wide-fig"><svg viewBox="0 0 545 236" role="img" aria-label="A box labelled 1 million tokens at once fills up with six books, then is stamped full."><text x="4" y="26" font-size="25" font-weight="800">2. There is a limit</text><rect x="12" y="54" width="296" height="114" fill="#fff" stroke="#111" stroke-width="3.5" stroke-dasharray="9 6"/><rect class="pop" style="--d:1.20" x="22" y="66" width="38" height="92" fill="var(--sky)" stroke="#111" stroke-width="3"/><path class="pop" style="--d:1.20" d="M28 80h26" stroke="#111" stroke-width="2.5"/><rect class="pop" style="--d:1.55" x="68" y="66" width="38" height="92" fill="var(--peach)" stroke="#111" stroke-width="3"/><path class="pop" style="--d:1.55" d="M74 80h26" stroke="#111" stroke-width="2.5"/><rect class="pop" style="--d:1.90" x="114" y="66" width="38" height="92" fill="var(--hl)" stroke="#111" stroke-width="3"/><path class="pop" style="--d:1.90" d="M120 80h26" stroke="#111" stroke-width="2.5"/><rect class="pop" style="--d:2.25" x="160" y="66" width="38" height="92" fill="var(--butter)" stroke="#111" stroke-width="3"/><path class="pop" style="--d:2.25" d="M166 80h26" stroke="#111" stroke-width="2.5"/><rect class="pop" style="--d:2.60" x="206" y="66" width="38" height="92" fill="var(--sky)" stroke="#111" stroke-width="3"/><path class="pop" style="--d:2.60" d="M212 80h26" stroke="#111" stroke-width="2.5"/><rect class="pop" style="--d:2.95" x="252" y="66" width="38" height="92" fill="var(--peach)" stroke="#111" stroke-width="3"/><path class="pop" style="--d:2.95" d="M258 80h26" stroke="#111" stroke-width="2.5"/><g class="pop" style="--d:3.6"><rect x="222" y="40" width="96" height="32" fill="#111" transform="rotate(8 270 56)"/><text x="270" y="63" font-size="19" text-anchor="middle" style="fill:#fff" transform="rotate(8 270 56)">FULL</text></g><text x="326" y="84" font-size="19" font-weight="800">1 million tokens</text><text x="326" y="108" font-size="17" style="font-weight:400;font-family:sans-serif">is all it can read at once:</text><text x="326" y="134" font-size="17" style="font-weight:400;font-family:sans-serif">about 555,000 words,</text><text x="326" y="160" font-size="19" font-weight="800">or six novels</text><text x="12" y="198" font-size="17" style="font-weight:400;font-family:sans-serif">A long coding session can still fill it.</text><text x="12" y="222" font-size="16" style="font-weight:400;font-family:sans-serif">It reads six novels but writes at most about 140 pages in one reply.</text></svg></div><div class="wide-fig"><svg viewBox="0 0 545 212" role="img" aria-label="The word strawberry splits into three tokens: str, aw and berry. Its three letter r's are spread across two of them."><text x="4" y="26" font-size="25" font-weight="800">3. It explains odd mistakes</text><text x="12" y="64" font-size="19">"How many r's in strawberry?"</text><text x="330" y="64" font-size="17" style="font-weight:400;font-family:sans-serif">It may get it wrong.</text><g class="split" style="--dx:0px"><rect x="120" y="92" width="78" height="52" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="159.0" y="129" font-size="30" font-family="monospace" font-weight="700" text-anchor="middle"><tspan style="fill:#111">st</tspan><tspan style="fill:#d6336c">r</tspan></text></g><g class="split" style="--dx:-22px"><rect x="220" y="92" width="60" height="52" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="250.0" y="129" font-size="30" font-family="monospace" font-weight="700" text-anchor="middle"><tspan style="fill:#111">aw</tspan></text></g><g class="split" style="--dx:-44px"><rect x="302" y="92" width="114" height="52" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="359.0" y="129" font-size="30" font-family="monospace" font-weight="700" text-anchor="middle"><tspan style="fill:#111">be</tspan><tspan style="fill:#d6336c">rr</tspan><tspan style="fill:#111">y</tspan></text></g><text x="12" y="176" font-size="17" style="font-weight:400;font-family:sans-serif">It never saw letters, only these three tokens.</text><text x="12" y="198" font-size="17" style="font-weight:400;font-family:sans-serif">The three r's are split across two of them.</text></svg></div></div>

<p class="small">Anthropic's pricing and models pages; prices change often. Haiku costs more for prompts over 100,000 tokens. The report: an estimate, 9,000 tokens in, 900 out. A novel: about 90,000 words. Fable writes up to 128,000 tokens a reply.</p>

---

<!-- _class: big viz -->

## Live demo: tokens

<div class="fig photo" style="top:190px; width:460px"><img src="demo-tokens.png" alt="The explorer's second tab: a typed sentence split into coloured token chips, 29 tokens for 6 words"><div class="cap">Type in the box. The chips change as you type.</div></div>

Explorer, tab 2: "How it sees text"

1. Type your **name**. How many tokens?
2. Type a **price**, a date, an email address
3. Try a sentence in **another language**

Find the most surprising split. What takes the most tokens per word?

---

<!-- _class: sky lead -->

# Break

5 minutes

---

<!-- _class: big -->

## Computers work with numbers, not words

A computer can't do anything with the word "refund". All it can do is **arithmetic**.

So before the model does any work, each token is swapped for a long list of numbers: its **embedding**.

<div class="wide-fig embed"><span class="tokchip">·refund</span><span class="arrow">→</span><span class="nums"><span class="fade" style="--d:1.60">-0.012</span><span class="fade" style="--d:1.78">-0.019</span><span class="fade" style="--d:1.96">-0.015</span><span class="fade" style="--d:2.14">-0.013</span><span class="fade" style="--d:2.32">0.009</span><span class="fade" style="--d:2.50">-0.001</span><span class="fade" style="--d:2.68">-0.010</span><span class="fade" style="--d:2.86">-0.004</span><span class="fade more" style="--d:3.2">... 3,576 more</span></span></div>

That is the real list for "refund" in the explorer's model: **3,584 numbers**. The model learned them in training. No person chose them.

---

<!-- _class: big viz -->

## Similar meaning, similar numbers

<div class="fig"><svg viewBox="0 0 400 310"><path class="draw" style="--d:3.2" pathLength="1" d="M60 115 L175 55" stroke="#111" stroke-width="3" fill="none"/><path class="draw" style="--d:3.4" pathLength="1" d="M60 115 L160 175" stroke="#111" stroke-width="3" fill="none"/><g class="pop" style="--d:1.0"><circle cx="60" cy="115" r="11" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="30" y="95" font-size="21">refund</text></g><g class="pop" style="--d:1.3"><circle cx="175" cy="55" r="11" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="192" y="62" font-size="21">invoice</text></g><g class="pop" style="--d:1.6"><circle cx="160" cy="175" r="11" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="177" y="182" font-size="21">receipt</text></g><g class="pop" style="--d:2.0"><circle cx="245" cy="120" r="11" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="262" y="127" font-size="21">payment</text></g><g class="pop" style="--d:2.4"><circle cx="215" cy="270" r="11" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="232" y="277" font-size="21">apple</text></g><g class="pop" style="--d:2.7"><circle cx="285" cy="235" r="11" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="302" y="242" font-size="21">pear</text></g></svg><div class="cap">A sketch of real distances in the explorer's model: "refund" is nearer to "invoice", "receipt" and "payment" than to "apple" or "pear".</div></div>

Words used in similar ways end up with **similar lists**.

Each list is a **vector**: a point in a space with thousands of dimensions. "Similar" is math, such as **cosine similarity**: the angle between two vectors.

So the model can treat "refund" and "money back" alike, with no letters in common.

**Lesson 10** builds a search tool on this: finding text by meaning, not exact words.

---

## Before vs. after attention

<style scoped>section { font-size: 26px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 302"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker><marker id="ahw3" viewBox="0 0 10 10" refX="2" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker><marker id="ahw6" viewBox="0 0 10 10" refX="2" refY="5" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker><marker id="ahw4" viewBox="0 0 10 10" refX="2" refY="5" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker><marker id="ahw8" viewBox="0 0 10 10" refX="2" refY="5" markerUnits="userSpaceOnUse" markerWidth="28" markerHeight="28" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text x="40" y="24" font-size="23">BEFORE: one word at a time, passing a running summary along</text><g class="fade" style="--d:0.80"><rect x="40" y="36" width="130" height="46" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="105" y="68" font-size="25" text-anchor="middle">The</text></g><g class="fade" style="--d:1.25"><rect x="220" y="36" width="130" height="46" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="285" y="68" font-size="25" text-anchor="middle">laptop</text><path d="M172 59 H216" stroke="#111" stroke-width="4" marker-end="url(#ah)"/></g><g class="fade" style="--d:1.70"><rect x="400" y="36" width="130" height="46" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="465" y="68" font-size="25" text-anchor="middle">came</text><path d="M352 59 H396" stroke="#111" stroke-width="4" marker-end="url(#ah)"/></g><g class="fade" style="--d:2.15"><rect x="580" y="36" width="130" height="46" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="645" y="68" font-size="25" text-anchor="middle">back</text><path d="M532 59 H576" stroke="#111" stroke-width="4" marker-end="url(#ah)"/></g><g class="fade" style="--d:2.60"><rect x="760" y="36" width="130" height="46" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="825" y="68" font-size="25" text-anchor="middle">...</text><path d="M712 59 H756" stroke="#111" stroke-width="4" marker-end="url(#ah)"/></g><g class="fade" style="--d:3.05"><rect x="940" y="36" width="130" height="46" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="1005" y="68" font-size="25" text-anchor="middle">it</text><path d="M892 59 H936" stroke="#111" stroke-width="4" marker-end="url(#ah)"/></g><text class="fade" style="--d:3.8" x="40" y="122" font-size="23">AFTER: each word looks back at all the earlier ones at once</text><g class="fade" style="--d:3.8"><rect x="40" y="250" width="130" height="46" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="105" y="282" font-size="25" text-anchor="middle">The</text></g><g class="fade" style="--d:3.8"><rect x="220" y="250" width="130" height="46" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="285" y="282" font-size="25" text-anchor="middle">laptop</text></g><g class="fade" style="--d:3.8"><rect x="400" y="250" width="130" height="46" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="465" y="282" font-size="25" text-anchor="middle">came</text></g><g class="fade" style="--d:3.8"><rect x="580" y="250" width="130" height="46" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="645" y="282" font-size="25" text-anchor="middle">back</text></g><g class="fade" style="--d:3.8"><rect x="760" y="250" width="130" height="46" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="825" y="282" font-size="25" text-anchor="middle">...</text></g><g class="fade" style="--d:3.8"><rect x="940" y="250" width="130" height="46" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="1005" y="282" font-size="25" text-anchor="middle">it</text></g><path class="draw" style="--d:4.40" pathLength="1" d="M961 248 C961 208 825 208 825 233.6" stroke="#111" stroke-width="3" fill="none" marker-end="url(#ahw3)"/><path class="draw" style="--d:4.75" pathLength="1" d="M983 248 C983 183 645 183 645 228.8" stroke="#111" stroke-width="6" fill="none" marker-end="url(#ahw6)"/><path class="draw" style="--d:5.10" pathLength="1" d="M1005 248 C1005 158 465 158 465 232.0" stroke="#111" stroke-width="4" fill="none" marker-end="url(#ahw4)"/><path class="draw" style="--d:5.45" pathLength="1" d="M1027 248 C1027 132 285 132 285 225.6" stroke="#111" stroke-width="8" fill="none" marker-end="url(#ahw8)"/><path class="draw" style="--d:5.80" pathLength="1" d="M1049 248 C1049 107 105 107 105 233.6" stroke="#111" stroke-width="3" fill="none" marker-end="url(#ahw3)"/></svg></div>

**2017:** eight Google researchers publish *Attention Is All You Need*. It drops the word-by-word chain and relies on attention alone.

**Thicker line, more attention.** The model scores every earlier word for how useful it is here. A model that writes, like ours, only looks back, never ahead.

<span class="small">This is the simplified picture. Inside a real model the mechanics are far more complicated.</span>

---

## Live demo: where the model looks

Explorer, tab 3: "Where it looks"

**A. Predict first.** Two sentences, one word apart.

<div class="wide-fig"><svg viewBox="0 0 1110 212"><defs><marker id="ah17" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text x="8" y="43" font-size="24">I couldn't fit the</text><rect x="212" y="10" width="104" height="48" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="264" y="43" font-size="24" text-anchor="middle">trophy</text><text x="328" y="43" font-size="24">in the</text><rect x="404" y="10" width="124" height="48" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="466" y="43" font-size="24" text-anchor="middle">suitcase</text><text x="540" y="43" font-size="24">because it was too</text><rect x="782" y="10" width="150" height="48" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="857" y="43" font-size="24" text-anchor="middle">big / small</text><text x="938" y="43" font-size="24">.</text><text x="8" y="189" font-size="24">To be clear, what was too</text><rect x="304" y="156" width="150" height="48" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="379" y="189" font-size="24" text-anchor="middle">big / small</text><text x="466" y="189" font-size="24">was</text><rect x="522" y="156" width="64" height="48" fill="#fff" stroke="#111" stroke-width="3"/><text x="554" y="189" font-size="24" text-anchor="middle">the</text><rect x="598" y="156" width="150" height="48" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="8 6"/><text x="673" y="189" font-size="24" text-anchor="middle">next word</text><path class="draw" style="--d:1.0" pathLength="1" d="M540 154 Q380 120 272 64" stroke="#111" stroke-width="4" stroke-dasharray="1" fill="none" marker-end="url(#ah17)"/><g class="pop" style="--d:1.9"><circle cx="372" cy="112" r="19" fill="#fff" stroke="#111" stroke-width="3"/><text x="372" y="121" font-size="26" text-anchor="middle">?</text></g><path class="draw" style="--d:1.6" pathLength="1" d="M566 154 Q540 110 478 64" stroke="#111" stroke-width="4" stroke-dasharray="1" fill="none" marker-end="url(#ah17)"/><g class="pop" style="--d:2.5"><circle cx="536" cy="108" r="19" fill="#fff" stroke="#111" stroke-width="3"/><text x="536" y="117" font-size="26" text-anchor="middle">?</text></g></svg></div>

1. Each sentence stops just before the word for what was too big, or too small
2. Which word will the model look back at most: **trophy** or **suitcase**?
3. Choose for both, then press **Reveal**

Then scroll down: the same test on a model **15 times smaller**.

---

## What we found in A

<style scoped>section { font-size: 27px; } p { margin: 10px 0; } .wide-fig { margin-bottom: 18px; } @media screen and (prefers-reduced-motion: no-preference) { @keyframes l1-barx { from { transform: scaleX(0); } } .grow { transform-box: fill-box; transform-origin: left center; animation: l1-barx .6s both; animation-delay: calc(var(--d) * 1s); } }</style>

<div class="wide-fig"><svg viewBox="-4 0 1142 196" role="img" aria-label="Two panels. The large model, 7.6 billion parameters: for too big it looks 24 percent at trophy and 3 percent at suitcase and answers trophy, correct; for too small it looks 7 percent at trophy and 38 percent at suitcase and answers suitcase, correct. The model 15 times smaller, 0.5 billion parameters: for too big it looks 37 percent at trophy and 16 percent at suitcase and answers trophy, correct; for too small it looks 36 percent at trophy and 16 percent at suitcase and answers size, wrong."><g class="fade" style="--d:0.30"><text x="4" y="24" font-size="22" font-weight="800">THE LARGE MODEL</text><text x="212" y="24" font-size="16" style="font-weight:400;font-family:sans-serif">7.6 billion parameters</text><text x="100" y="56" font-size="13">LOOKS AT TROPHY</text><text x="266" y="56" font-size="13">LOOKS AT SUITCASE</text><text x="432" y="56" font-size="13">NEXT WORD</text></g><g class="fade" style="--d:0.60"><text x="4" y="102" font-size="18" style="font-weight:400;font-family:sans-serif">too <tspan style="font-weight:800;font-family:inherit">big</tspan></text><rect x="100" y="83" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/><rect x="266" y="83" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/></g><rect class="grow" style="--d:0.80" x="100" y="83" width="66.0" height="26" fill="#4aa8d8" stroke="#111" stroke-width="2"/><text class="fade" style="--d:1.10" x="218" y="102" font-size="19" font-weight="800" >24%</text><rect class="grow" style="--d:1.00" x="266" y="83" width="8.2" height="26" fill="#f0a36b" stroke="#111" stroke-width="2"/><text class="fade" style="--d:1.30" x="384" y="102" font-size="16" font-weight="400" style="font-weight:400;font-family:sans-serif">3%</text><g class="pop" style="--d:1.60"><rect x="432" y="74" width="106" height="44" fill="#fff" stroke="#111" stroke-width="3"/><text x="485" y="94" font-size="17" font-weight="800" text-anchor="middle">trophy</text><text x="485" y="111" font-size="13" text-anchor="middle" style="font-weight:400;font-family:sans-serif">43%</text></g><g class="pop" style="--d:1.95"><g transform="translate(538 74)"><circle r="13" fill="#8fdcab" stroke="#111" stroke-width="2.5"/><path d="M-6 0l4 5l8 -10" fill="none" stroke="#111" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g></g><g class="fade" style="--d:1.80"><text x="4" y="170" font-size="18" style="font-weight:400;font-family:sans-serif">too <tspan style="font-weight:800;font-family:inherit">small</tspan></text><rect x="100" y="151" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/><rect x="266" y="151" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/></g><rect class="grow" style="--d:2.00" x="100" y="151" width="19.2" height="26" fill="#4aa8d8" stroke="#111" stroke-width="2"/><text class="fade" style="--d:2.30" x="218" y="170" font-size="16" font-weight="400" style="font-weight:400;font-family:sans-serif">7%</text><rect class="grow" style="--d:2.20" x="266" y="151" width="104.5" height="26" fill="#f0a36b" stroke="#111" stroke-width="2"/><text class="fade" style="--d:2.50" x="384" y="170" font-size="19" font-weight="800" >38%</text><g class="pop" style="--d:2.80"><rect x="432" y="142" width="106" height="44" fill="#fff" stroke="#111" stroke-width="3"/><text x="485" y="162" font-size="17" font-weight="800" text-anchor="middle">suitcase</text><text x="485" y="179" font-size="13" text-anchor="middle" style="font-weight:400;font-family:sans-serif">49%</text></g><g class="pop" style="--d:3.15"><g transform="translate(538 142)"><circle r="13" fill="#8fdcab" stroke="#111" stroke-width="2.5"/><path d="M-6 0l4 5l8 -10" fill="none" stroke="#111" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g></g><line x1="567" y1="4" x2="567" y2="192" stroke="#111" stroke-width="2" stroke-dasharray="6 6"/><g class="fade" style="--d:3.20"><text x="584" y="24" font-size="22" font-weight="800">15 TIMES SMALLER</text><text x="805" y="24" font-size="16" style="font-weight:400;font-family:sans-serif">0.5 billion parameters</text><text x="680" y="56" font-size="13">LOOKS AT TROPHY</text><text x="846" y="56" font-size="13">LOOKS AT SUITCASE</text><text x="1012" y="56" font-size="13">NEXT WORD</text></g><g class="fade" style="--d:3.50"><text x="584" y="102" font-size="18" style="font-weight:400;font-family:sans-serif">too <tspan style="font-weight:800;font-family:inherit">big</tspan></text><rect x="680" y="83" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/><rect x="846" y="83" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/></g><rect class="grow" style="--d:3.70" x="680" y="83" width="101.8" height="26" fill="#4aa8d8" stroke="#111" stroke-width="2"/><text class="fade" style="--d:4.00" x="798" y="102" font-size="19" font-weight="800" >37%</text><rect class="grow" style="--d:3.90" x="846" y="83" width="44.0" height="26" fill="#f0a36b" stroke="#111" stroke-width="2"/><text class="fade" style="--d:4.20" x="964" y="102" font-size="16" font-weight="400" style="font-weight:400;font-family:sans-serif">16%</text><g class="pop" style="--d:4.50"><rect x="1012" y="74" width="106" height="44" fill="#fff" stroke="#111" stroke-width="3"/><text x="1065" y="94" font-size="17" font-weight="800" text-anchor="middle">trophy</text><text x="1065" y="111" font-size="13" text-anchor="middle" style="font-weight:400;font-family:sans-serif">14%</text></g><g class="pop" style="--d:4.85"><g transform="translate(1118 74)"><circle r="13" fill="#8fdcab" stroke="#111" stroke-width="2.5"/><path d="M-6 0l4 5l8 -10" fill="none" stroke="#111" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g></g><g class="fade" style="--d:4.70"><text x="584" y="170" font-size="18" style="font-weight:400;font-family:sans-serif">too <tspan style="font-weight:800;font-family:inherit">small</tspan></text><rect x="680" y="151" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/><rect x="846" y="151" width="110" height="26" fill="#eee" stroke="#111" stroke-width="2"/></g><rect class="grow" style="--d:4.90" x="680" y="151" width="99.0" height="26" fill="#4aa8d8" stroke="#111" stroke-width="2"/><text class="fade" style="--d:5.20" x="798" y="170" font-size="19" font-weight="800" >36%</text><rect class="grow" style="--d:5.10" x="846" y="151" width="44.0" height="26" fill="#f0a36b" stroke="#111" stroke-width="2"/><text class="fade" style="--d:5.40" x="964" y="170" font-size="16" font-weight="400" style="font-weight:400;font-family:sans-serif">16%</text><g class="pop" style="--d:5.70"><rect x="1012" y="142" width="106" height="44" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="1065" y="162" font-size="17" font-weight="800" text-anchor="middle">size</text><text x="1065" y="179" font-size="13" text-anchor="middle" style="font-weight:400;font-family:sans-serif">19%</text></g><g class="pop" style="--d:6.05"><g transform="translate(1118 142)"><circle r="13" fill="#ff6b6b" stroke="#111" stroke-width="2.5"/><path d="M-5 -5l10 10M5 -5l-10 10" stroke="#111" stroke-width="3.5" stroke-linecap="round"/></g></g></svg></div>

The large model **switches** where it looks. The small one never does, and gets the second one wrong.

Same training. The difference is **size**: more **weights** to train, so more room to learn what everyday sentences mean.

Small models still have a place, but in **niche jobs**: one narrow task they were trained for.

---

## Live demo: guess where it looks, then explore

<style scoped>section { font-size: 27px; }</style>

**B. Guess where it looks.** The model is about to write the next word.

<div class="wide-fig"><svg viewBox="0 0 1110 180"><defs><marker id="ah19" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><rect x="60" y="120" width="110" height="48" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="115" y="153" font-size="25" text-anchor="middle">Paris</text><text x="237" y="153" font-size="25" text-anchor="middle">is in</text><rect x="304" y="120" width="120" height="48" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="364" y="153" font-size="25" text-anchor="middle">France</text><text x="481" y="153" font-size="25" text-anchor="middle">and</text><rect x="538" y="120" width="120" height="48" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="598" y="153" font-size="25" text-anchor="middle">Berlin</text><text x="705" y="153" font-size="25" text-anchor="middle">is</text><rect x="752" y="120" width="70" height="48" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="787" y="153" font-size="25" text-anchor="middle">in</text><rect x="844" y="120" width="90" height="48" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="8 6"/><text x="889" y="153" font-size="25" text-anchor="middle">?</text><path class="draw" style="--d:1.0" pathLength="1" d="M771 118 Q443 -60 115 116" stroke="#111" stroke-width="4" fill="none" marker-end="url(#ah19)"/><g class="pop" style="--d:1.8"><circle cx="443" cy="28" r="17" fill="#fff" stroke="#111" stroke-width="3"/><text x="443" y="36" font-size="24" text-anchor="middle">?</text></g><path class="draw" style="--d:1.6" pathLength="1" d="M785 118 Q574 -18 364 116" stroke="#111" stroke-width="4" fill="none" marker-end="url(#ah19)"/><g class="pop" style="--d:2.4"><circle cx="574" cy="49" r="17" fill="#fff" stroke="#111" stroke-width="3"/><text x="574" y="57" font-size="24" text-anchor="middle">?</text></g><path class="draw" style="--d:2.2" pathLength="1" d="M799 118 Q698 33 598 116" stroke="#111" stroke-width="4" fill="none" marker-end="url(#ah19)"/><g class="pop" style="--d:3.0"><circle cx="698" cy="74" r="17" fill="#fff" stroke="#111" stroke-width="3"/><text x="698" y="82" font-size="24" text-anchor="middle">?</text></g></svg></div>

1. Which earlier word should the model look at **most**? Click your guess
2. Tick **Include the first word**. What changes?

**C. Explore.** Pick a sentence and click any word.

<p class="small">Models park a lot of attention on the first word, so the numbers leave it out unless you tick the box.</p>

---

<!-- _class: big -->

## It is all one model

<style scoped>section { font-size: 28px; }</style>

There is no separate "attention model" and "next-word model". Attention is **one step inside** the model that predicts the next word. The white boxes follow "Paris is in France and Berlin is in" through it.

<div class="wide-fig"><svg viewBox="0 0 1110 292"><defs><marker id="ah21" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><g class="fade" style="--d:0.5"><rect x="14" y="16" width="196" height="124" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="26" y="46" font-size="22" font-weight="700">1. Tokens</text><text x="26" y="74" font-size="16.5" font-weight="400" font-family="sans-serif">Chop the text</text><text x="26" y="97" font-size="16.5" font-weight="400" font-family="sans-serif">into pieces.</text><path d="M112 140 V154" stroke="#111" stroke-width="2" stroke-dasharray="3 3"/><rect x="22" y="154" width="180" height="38" fill="#fff" stroke="#111" stroke-width="2"/><text x="112" y="179" font-size="18" text-anchor="middle" font-family="sans-serif">Berlin | is | in</text></g><g class="fade" style="--d:1.2"><rect x="234" y="16" width="196" height="124" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="246" y="46" font-size="22" font-weight="700">2. Numbers</text><text x="246" y="74" font-size="16.5" font-weight="400" font-family="sans-serif">Swap each piece for</text><text x="246" y="97" font-size="16.5" font-weight="400" font-family="sans-serif">3,584 numbers.</text><path d="M332 140 V154" stroke="#111" stroke-width="2" stroke-dasharray="3 3"/><rect x="242" y="154" width="180" height="38" fill="#fff" stroke="#111" stroke-width="2"/><text x="332" y="179" font-size="18" text-anchor="middle" font-family="sans-serif">in = 3,584 numbers</text></g><path class="fade" style="--d:1.2" d="M210 78 H231" stroke="#111" stroke-width="4" marker-end="url(#ah21)"/><g class="fade" style="--d:1.9"><rect x="454" y="16" width="196" height="124" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="466" y="46" font-size="22" font-weight="700">3. Attention</text><text x="466" y="74" font-size="16.5" font-weight="400" font-family="sans-serif">The last word mixes</text><text x="466" y="97" font-size="16.5" font-weight="400" font-family="sans-serif">in earlier words'</text><text x="466" y="120" font-size="16.5" font-weight="400" font-family="sans-serif">numbers. 28 rounds.</text><path d="M552 140 V154" stroke="#111" stroke-width="2" stroke-dasharray="3 3"/><rect x="462" y="154" width="180" height="38" fill="#fff" stroke="#111" stroke-width="2"/><text x="552" y="179" font-size="18" text-anchor="middle" font-family="sans-serif">&quot;in&quot; + &quot;Berlin&quot;</text></g><path class="fade" style="--d:1.9" d="M430 78 H451" stroke="#111" stroke-width="4" marker-end="url(#ah21)"/><g class="fade" style="--d:2.6"><rect x="674" y="16" width="196" height="124" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="686" y="46" font-size="22" font-weight="700">4. Scores</text><text x="686" y="74" font-size="16.5" font-weight="400" font-family="sans-serif">Compare its numbers</text><text x="686" y="97" font-size="16.5" font-weight="400" font-family="sans-serif">with every token.</text><text x="686" y="120" font-size="16.5" font-weight="400" font-family="sans-serif">Good fit, high score.</text><path d="M772 140 V154" stroke="#111" stroke-width="2" stroke-dasharray="3 3"/><rect x="682" y="154" width="180" height="38" fill="#fff" stroke="#111" stroke-width="2"/><text x="772" y="179" font-size="18" text-anchor="middle" font-family="sans-serif">Germany 99.7%</text></g><path class="fade" style="--d:2.6" d="M650 78 H671" stroke="#111" stroke-width="4" marker-end="url(#ah21)"/><g class="fade" style="--d:3.3"><rect x="894" y="16" width="196" height="124" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="906" y="46" font-size="22" font-weight="700">5. Pick one</text><text x="906" y="74" font-size="16.5" font-weight="400" font-family="sans-serif">Choose a word</text><text x="906" y="97" font-size="16.5" font-weight="400" font-family="sans-serif">by its score.</text><path d="M992 140 V154" stroke="#111" stroke-width="2" stroke-dasharray="3 3"/><rect x="902" y="154" width="180" height="38" fill="#fff" stroke="#111" stroke-width="2"/><text x="992" y="179" font-size="18" text-anchor="middle" font-family="sans-serif">Germany</text></g><path class="fade" style="--d:3.3" d="M870 78 H891" stroke="#111" stroke-width="4" marker-end="url(#ah21)"/><path class="draw" style="--d:4.2" pathLength="1" d="M992 194 V238 H112 V198" stroke="#111" stroke-width="4" fill="none" marker-end="url(#ah21)"/><text class="fade" style="--d:4.8" x="555" y="274" font-size="21" text-anchor="middle">Add the new word to the text and go round again</text></svg></div>

Steps 1 to 3 are how it **reads**. Steps 4 and 5 are how it **writes**. A whole paragraph is this loop, once per token.

---

## What is a parameter?

<style scoped>section { font-size: 26px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 272" role="img" aria-label="Text goes in on the left and passes through a neural network: circles called neurons joined by lines of different thickness. One line is highlighted and labelled as one parameter, a weight of 0.73. The next word comes out on the right."><g class="fade" style="--d:.3"><rect x="10" y="90" width="270" height="90" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="145" y="128" font-size="22" text-anchor="middle">Text in</text><text x="145" y="156" font-size="16" font-weight="600" text-anchor="middle">"The capital of France is"</text></g><g class="fade" style="--d:.9"><path d="M290 135H372" stroke="#111" stroke-width="4" fill="none"/><path d="M384 135l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.2"><rect x="390" y="8" width="340" height="256" fill="#fbe3ec" stroke="#111" stroke-width="4"/><text x="560" y="36" font-size="21" text-anchor="middle">The model: a neural network</text><line x1="432" y1="98" x2="517" y2="98" stroke="#111" stroke-width="2" opacity=".55"/><line x1="432" y1="98" x2="517" y2="136" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="432" y1="98" x2="517" y2="174" stroke="#111" stroke-width="3" opacity=".55"/><line x1="432" y1="98" x2="517" y2="212" stroke="#111" stroke-width="1" opacity=".55"/><line x1="432" y1="155" x2="517" y2="98" stroke="#111" stroke-width="1" opacity=".55"/><line x1="432" y1="155" x2="517" y2="136" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="432" y1="155" x2="517" y2="174" stroke="#111" stroke-width="1" opacity=".55"/><line x1="432" y1="155" x2="517" y2="212" stroke="#111" stroke-width="2" opacity=".55"/><line x1="432" y1="212" x2="517" y2="98" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="432" y1="212" x2="517" y2="136" stroke="#111" stroke-width="1" opacity=".55"/><line x1="432" y1="212" x2="517" y2="174" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="432" y1="212" x2="517" y2="212" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="517" y1="98" x2="602" y2="98" stroke="#111" stroke-width="1" opacity=".55"/><line x1="517" y1="98" x2="602" y2="174" stroke="#111" stroke-width="1" opacity=".55"/><line x1="517" y1="98" x2="602" y2="212" stroke="#111" stroke-width="3" opacity=".55"/><line x1="517" y1="136" x2="602" y2="98" stroke="#111" stroke-width="3" opacity=".55"/><line x1="517" y1="136" x2="602" y2="136" stroke="#111" stroke-width="1" opacity=".55"/><line x1="517" y1="136" x2="602" y2="174" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="517" y1="136" x2="602" y2="212" stroke="#111" stroke-width="1" opacity=".55"/><line x1="517" y1="174" x2="602" y2="98" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="517" y1="174" x2="602" y2="136" stroke="#111" stroke-width="3" opacity=".55"/><line x1="517" y1="174" x2="602" y2="174" stroke="#111" stroke-width="1" opacity=".55"/><line x1="517" y1="174" x2="602" y2="212" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="517" y1="212" x2="602" y2="98" stroke="#111" stroke-width="1" opacity=".55"/><line x1="517" y1="212" x2="602" y2="136" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="517" y1="212" x2="602" y2="174" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="517" y1="212" x2="602" y2="212" stroke="#111" stroke-width="1" opacity=".55"/><line x1="602" y1="98" x2="687" y2="98" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="602" y1="98" x2="687" y2="155" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="602" y1="98" x2="687" y2="212" stroke="#111" stroke-width="3" opacity=".55"/><line x1="602" y1="136" x2="687" y2="98" stroke="#111" stroke-width="1" opacity=".55"/><line x1="602" y1="136" x2="687" y2="155" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="602" y1="136" x2="687" y2="212" stroke="#111" stroke-width="1" opacity=".55"/><line x1="602" y1="174" x2="687" y2="98" stroke="#111" stroke-width="4.5" opacity=".55"/><line x1="602" y1="174" x2="687" y2="155" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="602" y1="174" x2="687" y2="212" stroke="#111" stroke-width="2" opacity=".55"/><line x1="602" y1="212" x2="687" y2="98" stroke="#111" stroke-width="3" opacity=".55"/><line x1="602" y1="212" x2="687" y2="155" stroke="#111" stroke-width="1.5" opacity=".55"/><line x1="602" y1="212" x2="687" y2="212" stroke="#111" stroke-width="4.5" opacity=".55"/></g><g class="fade" style="--d:1.6"><circle cx="432" cy="98" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="432" cy="155" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="432" cy="212" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="517" cy="98" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="517" cy="136" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="517" cy="174" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="517" cy="212" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="602" cy="98" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="602" cy="136" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="602" cy="174" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="602" cy="212" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="687" cy="98" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="687" cy="155" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="687" cy="212" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><text x="432" y="76" font-size="15" font-weight="600" text-anchor="middle">neuron</text></g><g class="fade" style="--d:2.2"><line x1="517" y1="98" x2="602" y2="136" stroke="#e0457f" stroke-width="7"/><circle cx="517" cy="98" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><circle cx="602" cy="136" r="13" fill="#fff" stroke="#111" stroke-width="3.5"/><path d="M560 76V112" stroke="#111" stroke-width="2.5"/><rect x="492" y="50" width="136" height="26" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="560" y="68" font-size="15" font-weight="700" text-anchor="middle">weight: 0.73</text><text x="560" y="250" font-size="16" font-weight="600" text-anchor="middle">Each line is one parameter</text></g><g class="fade" style="--d:2.6"><path d="M740 135H822" stroke="#111" stroke-width="4" fill="none"/><path d="M834 135l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.9"><rect x="840" y="90" width="260" height="90" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="970" y="128" font-size="22" text-anchor="middle">Next word out</text><text x="970" y="156" font-size="16" font-weight="600" text-anchor="middle">"Paris"</text></g></svg></div>

- The model is a **neural network**: millions of simple units called **neurons**, joined by connections
- A **parameter** is the number on one connection, its **weight**: how strongly one neuron's signal passes to the next
- It isn't an input, an output or a step. **Training** sets every weight. Nobody sets them by hand
- **Model size** = how many parameters. GPT-3 has **175 billion**

---

<!-- _class: big -->

## Training vs. inference

<style scoped>section { font-size: 28px; }</style>

<div class="wide-fig"><svg viewBox="0 0 1110 270"><defs><marker id="ah22" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><text x="14" y="28" font-size="23">TRAINING: before you meet the model</text><g class="fade" style="--d:0.5"><rect x="14" y="44" width="232" height="56" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="26" y="74" font-size="17" font-weight="700">The capital of France is ...</text></g><g class="fade" style="--d:1.1"><rect x="290" y="44" width="110" height="56" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="302" y="74" font-size="22" font-weight="700">London</text></g><g class="fade" style="--d:1.7"><rect x="444" y="44" width="90" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="456" y="74" font-size="22" font-weight="700">Paris</text></g><text class="fade" style="--d:1.1" x="345" y="126" font-size="17" text-anchor="middle" font-family="sans-serif" font-weight="400">its guess</text><text class="fade" style="--d:1.7" x="489" y="126" font-size="17" text-anchor="middle" font-family="sans-serif" font-weight="400">real word</text><path class="fade" style="--d:1.1" d="M250 72 H286" stroke="#111" stroke-width="4" marker-end="url(#ah22)"/><text class="fade" style="--d:1.7" x="422" y="80" font-size="24" text-anchor="middle">vs</text><g class="fade" style="--d:2.4"><rect x="14" y="150" width="520" height="100" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="26" y="180" font-size="22" font-weight="700">Learn from the miss</text><text x="26" y="208" font-size="17" font-weight="400" font-family="sans-serif">Wrong? Nudge the model's parameters a tiny bit.</text><text x="26" y="231" font-size="17" font-weight="400" font-family="sans-serif">Repeat billions of times, on huge amounts of text.</text></g><line x1="555" y1="8" x2="555" y2="262" stroke="#111" stroke-width="2" stroke-dasharray="6 6"/><text class="fade" style="--d:3.2" x="578" y="28" font-size="23">INFERENCE: when you type a question</text><g class="fade" style="--d:3.2"><rect x="578" y="44" width="170" height="56" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="590" y="74" font-size="22" font-weight="700">Your text</text></g><g class="fade" style="--d:3.8"><rect x="800" y="44" width="130" height="56" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="812" y="74" font-size="22" font-weight="700">Model</text></g><g class="fade" style="--d:4.4"><rect x="982" y="44" width="114" height="56" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="994" y="74" font-size="22" font-weight="700">1 token</text></g><path class="fade" style="--d:3.8" d="M752 72 H796" stroke="#111" stroke-width="4" marker-end="url(#ah22)"/><path class="fade" style="--d:4.4" d="M934 72 H978" stroke="#111" stroke-width="4" marker-end="url(#ah22)"/><path class="draw" style="--d:5" pathLength="1" d="M1040 102 V128 H662 V104" stroke="#111" stroke-width="4" fill="none" marker-end="url(#ah22)"/><g class="fade" style="--d:5.6"><rect x="578" y="150" width="518" height="100" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="590" y="180" font-size="22" font-weight="700">The parameters are frozen</text><text x="590" y="208" font-size="17" font-weight="400" font-family="sans-serif">It adds the token and goes again.</text><text x="590" y="231" font-size="17" font-weight="400" font-family="sans-serif">It learns nothing new from your conversation.</text></g></svg></div>

**Inference** is the industry's word for using a trained model. The **parameters** are what the model learned. The explorer's model has about **7.6 billion** of them. The largest models have far more.

There is **no search engine inside**. It only looks things up if given a **tool** (**lesson 11**).

---

<!-- _class: sky big -->

## Which model, and how much effort?

<style scoped>section { font-size: 26px; }</style>

Think of it as **hiring**: who does the job, and how many hours you pay for.

<div class="wide-fig"><svg viewBox="0 0 1110 318"><text x="18" y="52" font-size="24" font-weight="800">WHO YOU HIRE</text><text x="18" y="80" font-size="19">= model size</text><g class="fade" style="--d:0.3"><g transform="translate(400 112) scale(0.78) translate(-400 -112)"><path d="M374 112q0 -44 26 -44q26 0 26 44z" fill="#b3def0" stroke="#111" stroke-width="3"/><circle cx="400" cy="50" r="17" fill="#fff" stroke="#111" stroke-width="3"/></g><rect x="444" y="104" width="52" height="8" fill="#f6eaa4" stroke="#111" stroke-width="2"/><text x="410" y="138" font-size="20" font-weight="800" text-anchor="middle">SMALL</text><text x="410" y="160" font-size="18" text-anchor="middle">quick, cheap, routine work</text></g><g class="fade" style="--d:0.7"><g transform="translate(655 112) scale(0.92) translate(-655 -112)"><path d="M629 112q0 -44 26 -44q26 0 26 44z" fill="#f9c9a3" stroke="#111" stroke-width="3"/><circle cx="655" cy="50" r="17" fill="#fff" stroke="#111" stroke-width="3"/></g><rect x="699" y="104" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="702" y="95" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="699" y="86" width="52" height="8" fill="#f6eaa4" stroke="#111" stroke-width="2"/><text x="665" y="138" font-size="20" font-weight="800" text-anchor="middle">MEDIUM</text></g><g class="fade" style="--d:1.1"><g transform="translate(930 112) scale(1.08) translate(-930 -112)"><path d="M904 112q0 -44 26 -44q26 0 26 44z" fill="#f59ac0" stroke="#111" stroke-width="3"/><circle cx="930" cy="50" r="17" fill="#fff" stroke="#111" stroke-width="3"/></g><rect x="974" y="104" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="977" y="95" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="974" y="86" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="977" y="77" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="974" y="68" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="977" y="59" width="52" height="8" fill="#fff" stroke="#111" stroke-width="2"/><rect x="974" y="50" width="52" height="8" fill="#f6eaa4" stroke="#111" stroke-width="2"/><text x="940" y="138" font-size="20" font-weight="800" text-anchor="middle">LARGE</text><text x="940" y="160" font-size="18" text-anchor="middle">harder work, costs more</text></g><line x1="10" y1="176" x2="1100" y2="176" stroke="#111" stroke-width="2.5" stroke-dasharray="3 7"/><text x="18" y="226" font-size="24" font-weight="800">HOURS YOU PAY FOR</text><text x="18" y="254" font-size="19">= effort</text><g class="fade" style="--d:1.7"><circle cx="410" cy="232" r="34" fill="#fff" stroke="#111" stroke-width="3"/><path d="M410 232L410 198A34 34 0 0 1 429.5 204.1z" fill="#f59ac0" stroke="#111" stroke-width="3" stroke-linejoin="round"/><text x="410" y="290" font-size="20" font-weight="800" text-anchor="middle">LOW</text><text x="410" y="311" font-size="18" text-anchor="middle">a quick answer now</text></g><g class="fade" style="--d:2.1"><circle cx="665" cy="232" r="34" fill="#fff" stroke="#111" stroke-width="3"/><path d="M665 232L665 198A34 34 0 0 1 682.0 261.4z" fill="#f59ac0" stroke="#111" stroke-width="3" stroke-linejoin="round"/><text x="665" y="290" font-size="20" font-weight="800" text-anchor="middle">MEDIUM</text></g><g class="fade" style="--d:2.5"><circle cx="940" cy="232" r="34" fill="#fff" stroke="#111" stroke-width="3"/><path d="M940 232L940 198A34 34 0 1 1 920.5 204.1z" fill="#f59ac0" stroke="#111" stroke-width="3" stroke-linejoin="round"/><text x="940" y="290" font-size="20" font-weight="800" text-anchor="middle">HIGH</text><text x="940" y="311" font-size="18" text-anchor="middle">go away, draft it, check it</text></g></svg></div>

**Why bigger is better:** same lectures, bigger **notebook**. Small keeps the gist, large keeps the detail.

**More of either:** fewer mistakes, more waiting, a bigger bill. Start small and move up when it gets things wrong.

---

<!-- _class: big viz -->

## Why models make things up

<div class="fig bars wc"><div class="bar no" style="--w:92"><span>Argentina</span><i></i><span>12.6%</span></div><div class="bar no" style="--w:46"><span>France</span><i></i><span>6.3%</span></div><div class="bar no" style="--w:39"><span>Brazil</span><i></i><span>5.3%</span></div><div class="bar no" style="--w:28"><span>Germany</span><i></i><span>3.9%</span></div><div class="bar no" style="--w:25"><span>Croatia</span><i></i><span>3.4%</span></div><div class="cap">The explorer's model on "The 2030 World Cup final was won by". After "the" and "a", these are its top words. That match had not been played.</div></div>

The job is a **likely** next word, not a **true** one.

- Usually likely and true agree
- When it has no real answer, it still writes something that **sounds right**
- It has no built-in "I don't know"

So check its work. **Lesson 12, Evaluation:** measure how often it is right on your task.

---

<!-- _class: film -->
<!-- _paginate: false -->

<iframe class="film-frame" src="animation/index.html#embed" title="Recap film: how an LLM writes, one word at a time"></iframe>

---

<!-- _class: big viz -->

## Build your first tool

<div class="fig"><svg viewBox="0 0 400 330"><text x="20" y="30" font-size="23">FOOD TRUCK, ONE DAY</text><g class="fade" style="--d:0.6"><rect x="20" y="46" width="360" height="46" fill="#fff" stroke="#111" stroke-width="3"/><text x="34" y="77" font-size="21">Lunches sold</text><text x="366" y="77" font-size="23" text-anchor="end">30</text></g><g class="fade" style="--d:0.9"><rect x="20" y="98" width="360" height="46" fill="#fff" stroke="#111" stroke-width="3"/><text x="34" y="129" font-size="21">Price each</text><text x="366" y="129" font-size="23" text-anchor="end">$10</text></g><g class="fade" style="--d:1.2"><rect x="20" y="150" width="360" height="46" fill="#fff" stroke="#111" stroke-width="3"/><text x="34" y="181" font-size="21">Ingredients each</text><text x="366" y="181" font-size="23" text-anchor="end">$4</text></g><g class="fade" style="--d:1.5"><rect x="20" y="202" width="360" height="46" fill="#fff" stroke="#111" stroke-width="3"/><text x="34" y="233" font-size="21">Fixed costs</text><text x="366" y="233" font-size="23" text-anchor="end">$100</text></g><g class="pop" style="--d:2.4"><rect x="20" y="266" width="360" height="54" fill="var(--hl)" stroke="#111" stroke-width="4"/><text x="34" y="302" font-size="24">Profit</text><text x="366" y="302" font-size="28" text-anchor="end">$80</text></g></svg><div class="cap">Know the answer before you ask: 30 × $10, minus 30 × $4, minus $100.</div></div>

20 minutes, at **claude.ai**. Nothing to install.

1. **Predict.** Work out the profit by hand
2. **Build.** Ask Claude for a food truck profit calculator
3. **Check.** Does it say **$80**? With zero sales, a **$100 loss**?
4. **Show a partner**, then ask for one improvement

---

<!-- _class: big -->

## One prompt got you a working tool

It worked because the tool is **small**, and you **knew the right answer**.

A real product has many parts, real users, and no answer written down in advance.

<div class="wide-fig"><svg viewBox="0 0 1110 110"><defs><marker id="ahp" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0 0L10 5L0 10z" fill="#111"/></marker></defs><g class="pop" style="--d:0.8"><rect x="40" y="24" width="200" height="62" fill="var(--sky)" stroke="#111" stroke-width="3"/><text x="140" y="65" font-size="28" text-anchor="middle">Plan</text></g><path class="fade" style="--d:1.05" d="M246 55 H304" stroke="#111" stroke-width="4" marker-end="url(#ahp)"/><g class="pop" style="--d:1.3"><rect x="310" y="24" width="200" height="62" fill="var(--butter)" stroke="#111" stroke-width="3"/><text x="410" y="65" font-size="28" text-anchor="middle">Build</text></g><path class="fade" style="--d:1.55" d="M516 55 H574" stroke="#111" stroke-width="4" marker-end="url(#ahp)"/><g class="pop" style="--d:1.8"><rect x="580" y="24" width="200" height="62" fill="var(--peach)" stroke="#111" stroke-width="3"/><text x="680" y="65" font-size="28" text-anchor="middle">Review</text></g><path class="fade" style="--d:2.05" d="M786 55 H844" stroke="#111" stroke-width="4" marker-end="url(#ahp)"/><g class="pop" style="--d:2.3"><rect x="850" y="24" width="200" height="62" fill="var(--hl)" stroke="#111" stroke-width="3"/><text x="950" y="65" font-size="28" text-anchor="middle">Test</text></g></svg></div>

The rest of this course is the **process** that gets you from one to the other.

---

<!-- _class: sky big -->

## This lesson's assignment: 20 business ideas

Write down **20 business ideas**, numbered, one line each. They do not have to be good.

- AI lets you try an idea in an afternoon, so you can **fail faster**
- Failing faster gets you to the idea that works **sooner**
- Use AI to help if you like

Then **star 3** you would most like to build, with a sentence on who would use each. You use those in **lessons 3 and 4**.

One document. 10 points. Due **Wed Jan 20, 11:59 PM**. **Bonus: 100 ideas earns 2 extra points.**
