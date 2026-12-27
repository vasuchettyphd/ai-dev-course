---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 11 - Tools, agents and MCP
style: |
  section { font-size: 28px; }
  table { font-size: 22px; }
  pre { font-size: 18px; }
  .small { font-size: 20px; color: #555; }
  .credit { font-size: 15px; color: #555; }
  .wide-fig { background: #fff; border: 4px solid #111; box-shadow: 8px 8px 0 #111; padding: 10px 14px; margin: 14px 0; }
  .wide-fig svg { display: block; width: 100%; height: auto; }
  section.viz { padding-right: 560px; }
  .fig { position: absolute; right: 56px; top: 160px; width: 440px; box-sizing: border-box; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 16px 20px; rotate: 1deg; font-size: 22px; line-height: 1.3; }
  .fig img, .fig svg { display: block; width: 100%; height: auto; }
  .fig .cap { font-size: 18px; color: #333; margin-top: 10px; }
  .fig small { color: #555; font-size: 14px; }
  .two-up { display: flex; gap: 40px; align-items: stretch; margin: 18px 0 30px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; width: 100%; height: auto; margin: 0 0 12px; border: 2px solid #111; box-sizing: border-box; }
  .two-up .fix { background: #b3def0; border: 2.5px solid #111; padding: 8px 12px; margin-top: 14px; }
  .two-up .tag { display: inline-block; background: #111; color: #fff; font-weight: 700; padding: 2px 12px; margin-bottom: 10px; }
  .two-up ul { margin: 6px 0 0; padding-left: 0; list-style: none; }
  .two-up li { margin: 10px 0; padding-left: 44px; position: relative; }
  .two-up li svg { position: absolute; left: 0; top: 2px; width: 30px; height: 30px; }
  .wide-shot { display: block; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .hl-shot { position: relative; border: 3px solid #111; box-shadow: 8px 8px 0 #111; margin: 6px 0 20px; line-height: 0; }
  .hl-shot img { display: block; width: 100%; height: auto; }
  .hl-shot i { position: absolute; background: #f59ac0; mix-blend-mode: multiply; }
  .cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 18px; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 14px 16px; font-weight: 700; font-size: 27px; line-height: 1.2; min-height: 132px; }
  .cards div small { display: block; font-weight: 400; font-size: 23px; line-height: 1.3; margin-top: 10px; }
  .cards div b { display: inline-block; background: #111; color: #fff; padding: 0 10px; margin-right: 8px; }
  .cards div:nth-child(1), .cards div:nth-child(5) { background: #f5b9cf; } .cards div:nth-child(3), .cards div:nth-child(4) { background: #b3def0; } .cards div:nth-child(6) { background: #f9c9a3; }
  .cmd { background: #111; color: #fff; font-family: "JetBrains Mono", monospace; font-size: 15px; line-height: 2; padding: 10px 16px; white-space: nowrap; box-shadow: 6px 7px 0 rgba(0,0,0,.26); margin: 6px 0 14px; }
  .cmd span, .parts code { color: #111; padding: 2px 4px; }
  .c1 { background: #b3def0 !important; } .c2 { background: #f9c9a3 !important; } .c3 { background: #f5b9cf !important; }
  .parts { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin: 0 0 14px; }
  .parts div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 10px 14px; font-size: 22px; line-height: 1.3; }
  .parts code { display: inline-block; margin-bottom: 6px; font-size: 17px; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l11-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l11-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 11: Tools, agents and MCP

From Prompt to Product: Vibe Coding Your Next Venture

Let the model use your code instead of guessing

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:118px; width:390px; right:90px"><img src="img/project-vend-fridge.jpg" alt="A small office fridge of drinks with a tablet on top for paying. A hand reaches in for a metal cube."><div class="cap"><b>Project Vend, 2025.</b> Anthropic let Claude run a small shop in its office for about a month, with tools to search the web and set prices. It lost money.<br><small>Photo: Anthropic, via anthropic.com</small></div></div>

Tools turn a model from something that talks into something that acts for your customer.

They are also where the risk goes up, so you decide what it may do.

---

## Before class: two readings

<div class="two-up"><div><img src="img/willison-agent-post.png" alt="The top of Simon Willison's blog post. Its bold line reads: An LLM agent runs tools in a loop to achieve a goal."><b>"Agent" may finally have an agreed definition</b><br>Simon Willison, 5 minutes<br><span class="credit">Image: simonwillison.net</span></div><div><img src="img/anthropic-agent-loop.png" alt="Anthropic's figure of an agent: a human talks to an LLM call, which sends an action to the environment, gets feedback, and goes round until it stops"><b>Building effective AI agents</b><br>Anthropic, 9 minutes<br><span class="credit">Image: Anthropic, from the article</span></div></div>

---

<!-- _class: sky big -->

## Today

- Tool use: the model asks, your code runs
- An agent: that, in a loop, with a limit
- The deal screener's calculator as a tool
- Checking every input the model sends
- One safe tool in your project
- MCP: your tool, inside Claude Code
- Review, Docker, pull request

---

<!-- _class: big -->

## The tool cycle

<div class="wide-fig"><svg viewBox="0 0 1110 370" role="img" aria-label="Four arrows between your program and the model: the question and tool description go out, a request to run the tool comes back, the result goes out, the answer comes back"><g class="fade" style="--d:0.2"><rect x="10" y="10" width="230" height="350" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="125" y="48" font-size="24" text-anchor="middle">Your program</text><rect x="870" y="10" width="230" height="350" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="985" y="48" font-size="24" text-anchor="middle">The model</text><text x="985" y="204" font-size="18" font-weight="600" text-anchor="middle">asks for the tool,</text><text x="985" y="228" font-size="18" font-weight="600" text-anchor="middle">never runs it</text></g><g class="fade" style="--d:0.6"><text x="555" y="76" font-size="19" text-anchor="middle">1. The question and the tool&#39;s description</text><path d="M252 90H844" stroke="#111" stroke-width="4"/><path d="M858 90l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.2"><text x="555" y="151" font-size="19" text-anchor="middle">2. &quot;Please run percent_change with old 1500, new 1700&quot;</text><path d="M858 165H266" stroke="#111" stroke-width="4"/><path d="M252 165l13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.8"><rect x="28" y="182" width="194" height="58" fill="#fff" stroke="#111" stroke-width="3"/><text x="125" y="218" font-size="19" text-anchor="middle">runs the tool</text></g><g class="fade" style="--d:2.2"><text x="555" y="241" font-size="19" text-anchor="middle">3. The result: 13.33</text><path d="M252 255H844" stroke="#111" stroke-width="4"/><path d="M858 255l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.8"><text x="555" y="316" font-size="19" text-anchor="middle">4. The answer, using your number</text><path d="M858 330H266" stroke="#111" stroke-width="4"/><path d="M252 330l13 -8v16z" fill="#111"/></g></svg></div>

The model **never runs anything** itself.

---

<style scoped>pre { font-size: 17px; }</style>

## What goes back and forth

Claude's request (`stop_reason: "tool_use"`):

```json
{"type": "tool_use", "id": "toolu_...", "name": "percent_change",
 "input": {"old": 1500, "new": 1700}}
```

Your reply (first in the next user message):

```json
{"type": "tool_result", "tool_use_id": "toolu_...", "content": "13.33"}
```

Two calls, both paid: about **$0.00016** in our run.

---

<!-- _class: big -->

## An agent: the cycle in a loop

<div class="wide-fig"><svg viewBox="0 0 1110 330" role="img" aria-label="The agent loop: send to the model; if it replies end_turn, print the answer; if it replies tool_use, check the inputs, run the tool and go back to the start; after 5 rounds, stop"><g class="fade" style="--d:0.3"><rect x="10" y="20" width="290" height="100" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="155.0" y="54" font-size="21" text-anchor="middle">1. Send</text><text x="155.0" y="80" font-size="16" font-weight="600" text-anchor="middle">the question, the tool,</text><text x="155.0" y="101" font-size="16" font-weight="600" text-anchor="middle">the conversation so far</text></g><g class="fade" style="--d:0.7"><path d="M306 70H382" stroke="#111" stroke-width="4"/><path d="M396 70l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.9"><rect x="400" y="20" width="290" height="100" fill="#fff" stroke="#111" stroke-width="4"/><text x="545.0" y="76" font-size="21" text-anchor="middle">The model replies</text></g><g class="fade" style="--d:1.3"><path d="M696 70H792" stroke="#111" stroke-width="4"/><path d="M806 70l-13 -8v16z" fill="#111"/><text x="750" y="56" font-size="17" text-anchor="middle">end_turn</text></g><g class="fade" style="--d:1.5"><rect x="810" y="20" width="290" height="100" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="955.0" y="65" font-size="21" text-anchor="middle">2. Print the answer</text><text x="955.0" y="91" font-size="16" font-weight="600" text-anchor="middle">Done.</text></g><g class="fade" style="--d:1.9"><path d="M545 126V192" stroke="#111" stroke-width="4"/><path d="M545 206l-8 -13h16z" fill="#111"/><text x="560" y="170" font-size="17">tool_use</text></g><g class="fade" style="--d:2.1"><rect x="400" y="210" width="290" height="100" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="545.0" y="255" font-size="21" text-anchor="middle">3. Check the inputs</text><text x="545.0" y="281" font-size="16" font-weight="600" text-anchor="middle">run the tool, add the result</text></g><g class="fade" style="--d:2.6"><path d="M394 260H155V140" stroke="#111" stroke-width="4" fill="none"/><path d="M155 126l-8 13h16z" fill="#111"/><text x="278" y="246" font-size="17" text-anchor="middle">back to 1</text></g><g class="fade" style="--d:3.1"><path d="M696 260H792" stroke="#111" stroke-width="4"/><path d="M806 260l-13 -8v16z" fill="#111"/><text x="750" y="246" font-size="17" text-anchor="middle">5 times?</text></g><g class="fade" style="--d:3.3"><rect x="810" y="210" width="290" height="100" fill="#f59ac0" stroke="#111" stroke-width="4"/><text x="955.0" y="255" font-size="21" text-anchor="middle">4. Stop</text><text x="955.0" y="281" font-size="16" font-weight="600" text-anchor="middle">and say so</text></g></svg></div>

The limit of 5 is the course's rule: Anthropic's docs don't set one.

---

<!-- _class: viz -->

<style scoped>section { font-size: 31px; } pre { font-size: 17px; }</style>

## Let code do the maths, let the model talk

<div class="fig" style="top:190px"><svg viewBox="0 0 400 330" role="img" aria-label="Claude picks the nine numbers and writes the words. Your code does every sum."><g class="fade" style="--d:0.4"><rect x="10" y="10" width="380" height="96" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="200" y="50" font-size="23" text-anchor="middle">Claude</text><text x="200" y="80" font-size="17" font-weight="600" text-anchor="middle">picks the nine numbers</text></g><g class="fade" style="--d:1.0"><path d="M200 112V128" stroke="#111" stroke-width="4"/><path d="M200 142l-8 -13h16z" fill="#111"/></g><g class="fade" style="--d:1.2"><rect x="10" y="146" width="380" height="96" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="200" y="186" font-size="23" text-anchor="middle">Your code</text><text x="200" y="216" font-size="17" font-weight="600" text-anchor="middle">does every sum: $430.53</text></g><g class="fade" style="--d:1.8"><path d="M200 248V264" stroke="#111" stroke-width="4"/><path d="M200 278l-8 -13h16z" fill="#111"/></g><g class="fade" style="--d:2.0"><rect x="10" y="282" width="380" height="40" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="200" y="309" font-size="19" text-anchor="middle">Claude writes the answer</text></g></svg></div>

The deal screener's one tool: `screen_listing`, the lesson 5 calculator.

```text
Use the screen_listing tool for every number you report;
never work numbers out yourself.
```

Our run: `Monthly cash flow: $430.53`, exactly as in lesson 5. 2 turns, about **$0.00080**.

---

<!-- _class: big -->

## What the live runs taught

<div class="two-up"><div class="fade" style="--d:0.4"><span class="tag">First prompt</span><br>Claude said the calculator <b>left out</b> vacancy and repairs. (It doesn't.)<div class="fix fade" style="--d:1.4"><b>Fix:</b> the tool's description names what's included.</div></div><div class="fade" style="--d:2.0"><span class="tag">Second</span><br>It rounded $430.53 to "about $431" and did its own sums.<div class="fix fade" style="--d:3.0"><b>Fix:</b> the prompt says "give the numbers exactly".</div></div></div>

**Test your prompt with real runs, and read the answers.**

---

<style scoped>table { font-size: 20px; } td, th { padding: 6px 12px; } .wide-fig { margin-bottom: 26px; }</style>

## Never trust the inputs

<div class="wide-fig"><svg viewBox="0 0 1110 178" role="img" aria-label="The model sends inputs to your check. If they pass, screen_listing runs. If not, a refusal goes back to the model."><g class="fade" style="--d:0.3"><rect x="10" y="14" width="250" height="90" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="135.0" y="54" font-size="21" text-anchor="middle">The model</text><text x="135.0" y="80" font-size="16" font-weight="600" text-anchor="middle">can send anything</text></g><g class="fade" style="--d:0.7"><path d="M266 59H402" stroke="#111" stroke-width="4"/><path d="M416 59l-13 -8v16z" fill="#111"/><text x="340" y="45" font-size="17" text-anchor="middle">inputs</text></g><g class="fade" style="--d:0.9"><rect x="420" y="14" width="270" height="90" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="555.0" y="54" font-size="21" text-anchor="middle">Your check</text><text x="555.0" y="80" font-size="16" font-weight="600" text-anchor="middle">every field</text></g><g class="fade" style="--d:1.3"><path d="M696 59H832" stroke="#111" stroke-width="4"/><path d="M846 59l-13 -8v16z" fill="#111"/><text x="770" y="45" font-size="17" text-anchor="middle">all fine</text></g><g class="fade" style="--d:1.5"><rect x="850" y="14" width="250" height="90" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="975.0" y="54" font-size="21" text-anchor="middle">screen_listing</text><text x="975.0" y="80" font-size="16" font-weight="600" text-anchor="middle">does the sums</text></g><g class="fade" style="--d:2.1"><path d="M555 110V160H135V124" stroke="#e0245e" stroke-width="4" fill="none"/><path d="M135 110l-8 13h16z" fill="#e0245e"/><text x="345" y="146" font-size="17" text-anchor="middle">refused: is_error: true, and why</text></g></svg></div>

| Sent | Result |
|---|---|
| a missing field, words, a negative | refused, with the field named |
| a 250% rate, 30.5 years | refused |
| an interest rate of `0.07` | refused if sent ("percentages are written as 7 for 7%"); in our runs Claude sent 7 |

A refusal lets the model fix it or ask you.

---

<!-- _class: bigger -->

## Missing numbers? Ask, don't guess

```text
If the question is missing any of the nine numbers,
ask the user for them and do not call the tool.
```

Our run: it listed the seven missing numbers and called no tool (about **$0.00031**).

---

<!-- _class: big -->

<style scoped>.two-up > div { font-size: 28px; } .two-up { margin-bottom: 26px; }</style>

## Safe first tools

<div class="two-up"><div class="fade" style="--d:0.3"><span class="tag">Good in this lesson</span><ul><li><svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M8 15l5 6l9 -11" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>A calculator you already have</li><li><svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M8 15l5 6l9 -11" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>Looking up your own course-safe data</li><li><svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="#b3def0" stroke="#111" stroke-width="3"/><path d="M8 15l5 6l9 -11" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>Fixed conversions</li></ul></div><div class="fade" style="--d:1.2"><span class="tag">Not in this lesson</span><ul><li><svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M9 9l12 12M21 9l-12 12" stroke="#111" stroke-width="4" stroke-linecap="round"/></svg>Delete, send, pay, post, write files</li><li><svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M9 9l12 12M21 9l-12 12" stroke="#111" stroke-width="4" stroke-linecap="round"/></svg>Other people's accounts or data</li><li><svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13" fill="#f59ac0" stroke="#111" stroke-width="3"/><path d="M9 9l12 12M21 9l-12 12" stroke="#111" stroke-width="4" stroke-linecap="round"/></svg>Running code the model writes</li></ul></div></div>

Lesson 13 is planned to cover what can go wrong with more powerful tools.

---

<!-- _class: big -->

<style scoped>.wide-fig { margin-bottom: 30px; }</style>

## MCP in one picture

<div class="wide-fig"><svg viewBox="0 0 1110 150" role="img" aria-label="Claude Code speaks MCP to your MCP server, which calls your function"><g class="fade" style="--d:0.3"><rect x="10" y="20" width="280" height="110" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="150.0" y="70" font-size="24" text-anchor="middle">Claude Code</text><text x="150.0" y="96" font-size="16" font-weight="600" text-anchor="middle">the AI app</text></g><g class="fade" style="--d:0.9"><path d="M318 75H432" stroke="#111" stroke-width="4"/><path d="M304 75l13 -8v16z" fill="#111"/><path d="M446 75l-13 -8v16z" fill="#111"/><text x="375" y="58" font-size="18" text-anchor="middle">speaks MCP</text></g><g class="fade" style="--d:1.3"><rect x="450" y="20" width="300" height="110" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="600.0" y="70" font-size="24" text-anchor="middle">Your MCP server</text><text x="600.0" y="96" font-size="16" font-weight="600" text-anchor="middle">a small program on your laptop</text></g><g class="fade" style="--d:1.9"><path d="M756 75H832" stroke="#111" stroke-width="4"/><path d="M846 75l-13 -8v16z" fill="#111"/><text x="800" y="58" font-size="18" text-anchor="middle">calls</text></g><g class="fade" style="--d:2.3"><rect x="850" y="20" width="250" height="110" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="975.0" y="70" font-size="24" text-anchor="middle">Your function</text><text x="975.0" y="96" font-size="16" font-weight="600" text-anchor="middle">screen_listing</text></g></svg></div>

- MCP: a standard way to package tools for AI apps
- Write the tool once; Claude Code can use it while it works

---

## One standard, many apps and tools

<img class="wide-shot" src="img/mcp-official-diagram.png" alt="The MCP project's own diagram: AI apps such as Claude Code on the left, data and tools on the right, and MCP, a standardized protocol, in the middle" style="width:1040px; margin-bottom:22px">

The MCP docs: "Think of MCP like a USB-C port for AI applications."

<p class="credit">Image: modelcontextprotocol.io</p>

---

<style scoped>pre { font-size: 17px; }</style>

## The server

```python
from mcp.server import MCPServer

mcp = MCPServer("dealscreener")

@mcp.tool()
def screen_listing(...):
    ...same checks, same calculator...
```

- `mcp[cli]==2.3.0`, Python **3.11 or newer**
- Old tutorials say `FastMCP`: that name is gone in 2.3.0

<img class="wide-shot" src="img/github-mcp-python-sdk.png" alt="The python-sdk repository on GitHub, by modelcontextprotocol: public, described as the official Python SDK for Model Context Protocol servers and clients" style="width:640px; margin-bottom:16px">

<p class="credit">The official package's page: github.com/modelcontextprotocol/python-sdk</p>

---

## Connect it to Claude Code

In a **new window with no key loaded**: Claude Code's servers would get it.

<div class="cmd"><div>claude mcp add dealscreener <span class="c1">--scope project</span> <span class="c2">-e PYTHONPATH="$PWD"</span> -- <span class="c3">"$PWD/.venv/bin/python"</span> -m dealscreener.mcp_server</div><div>claude mcp list</div></div>

<div class="parts"><div class="fade" style="--d:0.5"><code class="c1">--scope project</code><br>Saved in <b>.mcp.json</b>, this project only</div><div class="fade" style="--d:1.2"><code class="c2">-e PYTHONPATH="$PWD"</code><br>Python can find your code from anywhere</div><div class="fade" style="--d:1.9"><code class="c3">"$PWD/.venv/bin/python"</code><br>Full path to the .venv's Python: saved exactly as typed</div></div>

"Pending approval": approve it when you start `claude` (pick "Use this MCP server").

---

## Trust before you connect

<div class="hl-shot" style="width:900px"><img src="img/claude-code-mcp-security.png" alt="The MCP security section of Claude Code's security page. It says: We encourage either writing your own MCP servers or using MCP servers from providers that you trust. Anthropic does not security-audit or manage any MCP server."><i class="fade" style="--d:1.0; left:1.6%; top:66.6%; width:95.8%; height:6.8%"></i><i class="fade" style="--d:1.0; left:1.6%; top:74.8%; width:10.4%; height:6.8%"></i><i class="fade" style="--d:2.0; left:1.6%; top:91.2%; width:56.8%; height:6.8%"></i></div>

<p class="credit">Image: Claude Code's security page, code.claude.com/docs/en/security</p>

In this lesson: connect only the server **you** wrote.

---

<!-- _class: big -->

## Your tool, step by step

<div class="cards"><div class="fade" style="--d:0.3"><b>1</b>Branch first<small>call it <code>tool</code></small></div><div class="fade" style="--d:0.7"><b>2</b>Pick a tool<small>one that reads or calculates</small></div><div class="fade" style="--d:1.1"><b>3</b>Plan, then build<small><code>/superpowers:writing-plans</code> with the guardrails</small></div><div class="fade" style="--d:1.5"><b>4</b>Ask three questions<small>answerable, missing input, bad input</small></div><div class="fade" style="--d:1.9"><b>5</b>Tests pass<small>with <code>.env</code> moved out</small></div><div class="fade" style="--d:2.3"><b>6</b>MCP server<small><code>claude mcp add</code>, and a screenshot of Claude Code calling it</small></div></div>

---

<!-- _class: big -->

## Tests that never call Anthropic

- A fake model that **asks for the tool**
- A bad input, and two tool calls in one reply
- Hitting the 5-turn limit
- One live test, only with `RUN_LIVE_TESTS=1`
- The deal screener: 184 tests

---

<!-- _class: sky big -->

## The assignment

| Criterion | Points |
|---|---|
| Merged PR: read-or-calculate tool, capped loop, checked inputs, fake-model tests, no key | 4 |
| MCP server connected: command, screenshot, one agent run's output | 3 |
| Reflection: when to call a tool, and what could go wrong with a tool that changes things | 3 |

Next lesson: evaluation.
