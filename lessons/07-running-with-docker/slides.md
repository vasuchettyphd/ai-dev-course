---
marp: true
theme: course
transition: drop
paginate: true
title: Lesson 7 - Running what you build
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
  .two-up { display: flex; gap: 40px; align-items: stretch; margin-top: 18px; }
  .two-up > div { flex: 1; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 14px 16px; font-size: 24px; line-height: 1.3; }
  .two-up img { display: block; width: 100%; height: auto; margin: 0 auto 12px; border: 2px solid #111; box-sizing: border-box; }
  .two-up small { color: #555; font-size: 17px; }
  .split { display: flex; gap: 30px; align-items: flex-start; }
  .split > div { flex: 1; }
  .split figure { margin: 0; width: 370px; background: #fff; border: 3px solid #111; box-shadow: 8px 8px 0 #111; padding: 8px 10px; font-size: 17px; line-height: 1.25; }
  .split figure img { display: block; width: 100%; height: auto; margin-bottom: 6px; }
  .split svg { display: block; width: 100%; height: auto; }
  .wide-shot { display: block; margin: 10px 0 0; border: 3px solid #111; box-shadow: 8px 8px 0 #111; }
  .cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin: 14px 0; }
  .cards div { background: #fff; border: 3px solid #111; box-shadow: 5px 5px 0 #111; padding: 12px 14px; font-weight: 700; font-size: 22px; line-height: 1.25; }
  .cards div small { display: block; font-weight: 400; font-size: 17px; margin-top: 8px; }
  .cards div code { font-size: 17px; background: #eee; color: #111; font-weight: 600; }
  .cards div:nth-child(4n+1) { background: #f5b9cf; } .cards div:nth-child(4n+3) { background: #b3def0; } .cards div:nth-child(4n+4) { background: #f9c9a3; }
  svg text { font-weight: 700; fill: #111; }
  @media screen and (prefers-reduced-motion: no-preference) {
    @keyframes l7-in { from { opacity: 0; } to { opacity: 1; } }
    section .fade { animation: l7-in .5s calc(var(--d) * 1s) ease-out both; }
  }
---

<!-- _class: lead -->

# Lesson 7: Running what you build

From Prompt to Product: Vibe Coding Your Next Venture

---

<!-- _class: why big viz -->

## Why it matters for your venture

<div class="fig" style="top:176px"><img src="img/ideal-x-1956.png" alt="An old black and white photo of the cargo ship Ideal X at sea, with its name painted on the bow"><div class="cap"><b>The Ideal X, 1956.</b> It carried 58 metal containers from Newark to Houston. Software borrowed the idea: pack it once, and it travels anywhere.<br><small>Photo: via Port Houston</small></div></div>

"It works on my laptop" is not a product.

A container is how what you built runs the same way on a co-founder's laptop and, later, on a server.

---

## Before class: two readings

<div class="two-up"><div><img src="img/docker-reading.png" alt="The top of Docker's guide page, titled What is a container?, by Michael Irwin of Docker"><b>What is a container?</b><br>Docker, 11 minutes<br><small>Image: docs.docker.com</small></div><div><img src="img/google-reading.png" alt="The top of Google Cloud's page, titled What are Containers?, with its first paragraph"><b>What are containers?</b><br>Google Cloud, 4 minutes<br><small>Image: cloud.google.com</small></div></div>

---

<!-- _class: sky -->

## Today

<div class="wide-fig"><svg viewBox="0 0 1110 140"><g class="fade" style="--d:0.30"><rect x="10" y="14" width="155" height="112" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="87.5" y="58.35" font-size="21" text-anchor="middle">Why</text><text x="87.5" y="80.35" font-size="14" font-weight="600" text-anchor="middle">"works on my</text><text x="87.5" y="100.35" font-size="14" font-weight="600" text-anchor="middle">machine"</text></g><g class="fade" style="--d:0.55"><path d="M169 70H181" stroke="#111" stroke-width="4" fill="none"/><path d="M194 70l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:0.70"><rect x="197" y="14" width="155" height="112" fill="#fff" stroke="#111" stroke-width="4"/><text x="274.5" y="58.35" font-size="21" text-anchor="middle">Install</text><text x="274.5" y="80.35" font-size="14" font-weight="600" text-anchor="middle">Docker Desktop,</text><text x="274.5" y="100.35" font-size="14" font-weight="600" text-anchor="middle">before class</text></g><g class="fade" style="--d:0.95"><path d="M356 70H368" stroke="#111" stroke-width="4" fill="none"/><path d="M381 70l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.10"><rect x="384" y="14" width="155" height="112" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="461.5" y="58.35" font-size="21" text-anchor="middle">Dockerfile</text><text x="461.5" y="80.35" font-size="14" font-weight="600" text-anchor="middle">branch, then</text><text x="461.5" y="100.35" font-size="14" font-weight="600" text-anchor="middle">Claude adapts</text></g><g class="fade" style="--d:1.35"><path d="M543 70H555" stroke="#111" stroke-width="4" fill="none"/><path d="M568 70l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.50"><rect x="571" y="14" width="155" height="112" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="648.5" y="58.35" font-size="21" text-anchor="middle">Build, run</text><text x="648.5" y="80.35" font-size="14" font-weight="600" text-anchor="middle">program and tests</text><text x="648.5" y="100.35" font-size="14" font-weight="600" text-anchor="middle">in a container</text></g><g class="fade" style="--d:1.75"><path d="M730 70H742" stroke="#111" stroke-width="4" fill="none"/><path d="M755 70l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:1.90"><rect x="758" y="14" width="155" height="112" fill="#f9c9a3" stroke="#111" stroke-width="4"/><text x="835.5" y="58.35" font-size="21" text-anchor="middle">Review</text><text x="835.5" y="80.35" font-size="14" font-weight="600" text-anchor="middle">safe-and-private</text><text x="835.5" y="100.35" font-size="14" font-weight="600" text-anchor="middle">checks the files</text></g><g class="fade" style="--d:2.15"><path d="M917 70H929" stroke="#111" stroke-width="4" fill="none"/><path d="M942 70l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.30"><rect x="945" y="14" width="155" height="112" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="1022.5" y="58.35" font-size="21" text-anchor="middle">Merge</text><text x="1022.5" y="80.35" font-size="14" font-weight="600" text-anchor="middle">push, read</text><text x="1022.5" y="100.35" font-size="14" font-weight="600" text-anchor="middle">Files changed</text></g></svg></div>

- First: why containers, and image vs container
- Install Docker Desktop **before class**
- Claude adapts the deal screener's `Dockerfile` and `.dockerignore`
- The reviewer is your lesson 6 `safe-and-private`
- Last: the assignment, and next lesson

---

<!-- _class: big -->

## "It works on my machine"

You send your project to a classmate. It fails on their laptop.

<div class="wide-fig"><svg viewBox="0 0 1110 220"><g class="fade" style="--d:0.30"><rect x="10" y="10" width="420" height="200" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="220" y="48" font-size="24" text-anchor="middle">Your laptop</text><path d="M40 92l8 9l16 -20" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><text x="82" y="100" font-size="20" font-weight="600">Python 3.12</text><path d="M40 130l8 9l16 -20" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><text x="82" y="138" font-size="20" font-weight="600">every package it needs</text></g><g class="fade" style="--d:0.90"><rect x="130" y="158" width="180" height="40" fill="#fff" stroke="#111" stroke-width="3"/><text x="220" y="186" font-size="22" text-anchor="middle">It works</text></g><g class="fade" style="--d:1.50"><text x="555" y="92" font-size="19" text-anchor="middle">the same code</text><path d="M444 112H657" stroke="#111" stroke-width="4" fill="none"/><path d="M670 112l-13 -8v16z" fill="#111"/></g><g class="fade" style="--d:2.10"><rect x="680" y="10" width="420" height="200" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="890" y="48" font-size="24" text-anchor="middle">A classmate&#39;s laptop</text><path d="M708 82l20 20M728 82l-20 20" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="748" y="100" font-size="20" font-weight="600">a different Python, or none</text><path d="M708 120l20 20M728 120l-20 20" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/><text x="748" y="138" font-size="20" font-weight="600">a package is missing</text></g><g class="fade" style="--d:2.70"><rect x="800" y="158" width="180" height="40" fill="#fff" stroke="#111" stroke-width="3"/><text x="890" y="186" font-size="22" text-anchor="middle">It fails</text></g></svg></div>

Nothing is wrong with your code. Everything **around** it is different.

---

## A container packs everything

A **container** packs your program with everything around it. Docker runs it the same way on every laptop.

<div class="split"><div>

<svg viewBox="0 0 600 292"><g class="fade" style="--d:0.30"><rect x="10" y="8" width="580" height="152" fill="#f5b9cf" stroke="#111" stroke-width="5"/><text x="300" y="38" font-size="23" text-anchor="middle">The container</text><text x="300" y="62" font-size="16" font-weight="600" text-anchor="middle">inside: always a small Linux computer</text></g><g class="fade" style="--d:0.70"><rect x="30" y="78" width="170" height="62" fill="#fff" stroke="#111" stroke-width="3"/><text x="115" y="115.65" font-size="19" text-anchor="middle">your files</text></g><g class="fade" style="--d:1.00"><rect x="215" y="78" width="170" height="62" fill="#fff" stroke="#111" stroke-width="3"/><text x="300" y="115.65" font-size="19" text-anchor="middle">the packages</text></g><g class="fade" style="--d:1.30"><rect x="400" y="78" width="170" height="62" fill="#fff" stroke="#111" stroke-width="3"/><text x="485" y="115.65" font-size="19" text-anchor="middle">Python 3.12</text></g><g class="fade" style="--d:1.80"><path d="M115 166V200" stroke="#111" stroke-width="4" fill="none"/><path d="M115 212l-8 -13h16z" fill="#111"/><rect x="30" y="216" width="170" height="66" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="115" y="255.3" font-size="18" text-anchor="middle">Mac, Apple chip</text></g><g class="fade" style="--d:2.15"><path d="M300 166V200" stroke="#111" stroke-width="4" fill="none"/><path d="M300 212l-8 -13h16z" fill="#111"/><rect x="215" y="216" width="170" height="66" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="300" y="255.3" font-size="18" text-anchor="middle">Intel Mac</text></g><g class="fade" style="--d:2.50"><path d="M485 166V200" stroke="#111" stroke-width="4" fill="none"/><path d="M485 212l-8 -13h16z" fill="#111"/><rect x="400" y="216" width="170" height="66" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="485" y="255.3" font-size="18" text-anchor="middle">Windows</text></g></svg>

</div><figure><img src="img/docker-containers-figure.png" alt="Docker's diagram: six apps, A to F, side by side, each in its own container, sitting on Docker, then the host operating system, then the infrastructure">Docker's own picture: many apps, each in its own container, on one computer.<br><small>Image: Docker, docker.com/resources/what-container</small></figure></div>

---

## Image vs container: a recipe and a dish

<div class="wide-fig"><svg viewBox="0 0 1110 302"><g class="fade" style="--d:0.30"><rect x="10" y="40" width="260" height="150" fill="#f6eaa4" stroke="#111" stroke-width="4"/><text x="140" y="93.4" font-size="24" text-anchor="middle">Dockerfile</text><text x="140" y="116.4" font-size="15" font-weight="600" text-anchor="middle">the recipe card you write</text><text x="140" y="137.4" font-size="15" font-weight="600" text-anchor="middle">start from this base,</text><text x="140" y="158.4" font-size="15" font-weight="600" text-anchor="middle">add these files, run this</text></g><g class="fade" style="--d:0.90"><path d="M280 115H383" stroke="#111" stroke-width="4" fill="none"/><path d="M396 115l-13 -8v16z" fill="#111"/><text x="338" y="101" font-size="14" text-anchor="middle" font-family="JetBrains Mono, monospace">docker build</text></g><g class="fade" style="--d:1.30"><rect x="400" y="40" width="260" height="150" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="530" y="93.4" font-size="24" text-anchor="middle">Image</text><text x="530" y="116.4" font-size="15" font-weight="600" text-anchor="middle">the recipe, every ingredient</text><text x="530" y="137.4" font-size="15" font-weight="600" text-anchor="middle">measured and packed</text><text x="530" y="158.4" font-size="15" font-weight="600" text-anchor="middle">it doesn&#39;t change</text></g><g class="fade" style="--d:1.90"><path d="M670 115H773" stroke="#111" stroke-width="4" fill="none"/><path d="M786 115l-13 -8v16z" fill="#111"/><text x="728" y="101" font-size="14" text-anchor="middle" font-family="JetBrains Mono, monospace">docker run</text></g><g class="fade" style="--d:2.30"><rect x="814" y="24" width="286" height="150" fill="#b3def0" stroke="#111" stroke-width="4"/><rect x="802" y="32" width="286" height="150" fill="#b3def0" stroke="#111" stroke-width="4"/><rect x="790" y="40" width="286" height="150" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="933" y="103.4" font-size="24" text-anchor="middle">Container</text><text x="933" y="126.4" font-size="15" font-weight="600" text-anchor="middle">a dish cooked from the recipe</text><text x="933" y="147.4" font-size="15" font-weight="600" text-anchor="middle">cook many, each the same</text></g><g class="fade" style="--d:2.90"><rect x="10" y="226" width="650" height="68" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="9 6"/><text x="335" y="254" font-size="18" text-anchor="middle">.dockerignore: what stays out of the kitchen</text><text x="335" y="279" font-size="16" font-weight="600" text-anchor="middle">files Docker must not pack: secrets, git history, add-on folders</text></g><g class="fade" style="--d:3.30"><rect x="790" y="226" width="310" height="68" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="9 6"/><text x="945" y="254" font-size="18" text-anchor="middle">--rm clears the plate</text><text x="945" y="279" font-size="16" font-weight="600" text-anchor="middle">the container goes, the image stays</text></g></svg></div>

Build the image once. Run a container whenever you use the program.

---

<style scoped>section { font-size: 24px; } pre { font-size: 17px; }</style>

## The deal screener's `Dockerfile`

```dockerfile
# Start from the official Python image. 3.12 keeps Python on version 3.12 (it still
# gets small fixes); never use "latest", which can change under you.
FROM python:3.12-slim

# Work in a folder called /app inside the container.
WORKDIR /app

# Copy this folder into /app, leaving out everything listed in .dockerignore.
COPY . .

# Run as "nobody", a user with no special powers (optional: if your program writes
# files inside /app and gets "Permission denied", remove this line or ask Claude).
USER nobody

# The command that runs when the container starts: the deal screener.
CMD ["python", "-m", "dealscreener"]
```

<p class="small">example-project/Dockerfile, comments shortened. No install line: it needs no packages. "Pinned" is the course's word for a fixed version like 3.12; Docker's page doesn't use it.</p>

---

<style scoped>section { font-size: 25px; }</style>

## The deal screener's `.dockerignore`

What Docker leaves **out** of the image (shortened):

<div class="cards"><div class="fade" style="--d:.3">Secrets<br><code>**/.env</code><br><code>**/.env.*</code><br><code>**/*.pem</code><br><code>**/*.key</code><small>must never go into an image</small></div><div class="fade" style="--d:.7">Git's history<br><code>.git</code><small>not needed, and it can hold old secrets</small></div><div class="fade" style="--d:1.1">Add-on folders<br><code>**/.venv</code><br><code>**/venv</code><br><code>**/node_modules</code><br><code>**/__pycache__</code><small>big, and rebuilt inside if needed</small></div><div class="fade" style="--d:1.5">For people and for building<br><code>.claude</code><br><code>docs</code><br><code>REVIEW.md</code><small>the program doesn't need them</small></div></div>

- `**/` means "in this folder or any folder below it". A bare name like `.venv` only matches at the top
- Also logs (`*.log`), spreadsheet exports (`*.csv`), `.superpowers`, `*.pyc`

<p class="small">Full file with a reason for each group: example-project/.dockerignore. Docker's docs: docs.docker.com/build/concepts/context/</p>

---

<style scoped>section { font-size: 23px; padding-right: 530px; }</style>

## Install Docker Desktop: before class

<div class="fig" style="top:170px; width:420px"><img src="img/docker-desktop.png" alt="The Docker Desktop window: a list of containers, and Engine running in the bottom left corner"><img src="img/docker-desktop-engine.png" alt="The bottom left corner of the Docker Desktop window, zoomed in: a whale icon and the words Engine running" style="border:2px solid #111; margin-top:10px; box-sizing:border-box"><div class="cap">Docker Desktop. Zoomed in, its bottom left corner: <b>Engine running</b>.<br><small>Image: Docker, docker.com/products/docker-desktop</small></div></div>

- **Licence:** free for "Personal use", "Education", small businesses (fewer than 250 employees AND less than $10 million revenue) and non-commercial open source. Employer laptop at a bigger company? Ask them first
- **Admin rights:** Mac, "you aren't asked for a password"; Windows, per-user install "needs no administrator privileges". School or work laptop that blocks installs? Ask before class
- **Disk:** Docker gives no number. The deal screener's image: about 180 to 200 MB
- `docker` only works while **Docker Desktop is running**

<p class="small">docs.docker.com/subscription/desktop-license/ and the install pages.</p>

---

<style scoped>section { font-size: 24px; }</style>

## Install on a Mac

Apple menu > **About This Mac**: **Chip** `Apple M1` (Apple chip) or **Processor** Intel (Intel Mac).

Requirements: "the current and two previous major macOS releases", "At least 4 GB of RAM".

1. docs.docker.com/desktop/setup/install/mac-install/: download **Docker Desktop for Mac with Apple silicon** or **... with Intel chip**
2. Double-click `Docker.dmg`, drag Docker to **Applications**
3. Double-click `Docker.app`; accept the **Subscription Service Agreement**
4. Apple chip: Rosetta 2 recommended, "no longer strictly required"
5. macOS asks to allow something for Docker? Allow it

<img class="wide-shot" src="img/mac-download-buttons.png" alt="Docker's Mac install page, with two download buttons: Docker Desktop for Mac with Apple silicon, and Docker Desktop for Mac with Intel chip" style="width:640px">

<p class="small" style="margin-top:16px">Image: docs.docker.com, the two download buttons in step 1.</p>

---

<style scoped>section { font-size: 23px; }</style>

## Install on Windows (WSL 2)

1. `winver`: Windows 10 22H2 (build 19045), or Windows 11 23H2 (build 22631) or higher. Edition (Settings > System > About): Docker lists Pro, Enterprise, Education. **Home: ask your instructor first**
2. In PowerShell: `wsl --version` (2.1.5 or later; `wsl --update` if older), `wsl.exe -l -v` (Ubuntu VERSION 2)
3. Run `Docker Desktop Installer.exe`: **per-user**; tick **Use WSL 2 instead of Hyper-V**; **Close**
4. Start: search **Docker**, choose **Docker Desktop**; **Accept** the agreement
5. **Settings > Resources > WSL Integration**: Ubuntu on (on by default), **Apply**

<p class="small">Also: 8GB RAM, virtualization on in BIOS/UEFI. docs.docker.com/desktop/setup/install/windows-install/ and docs.docker.com/desktop/features/wsl/</p>

---

<!-- _class: big -->

## Windows: which window?

<div class="wide-fig"><svg viewBox="0 0 1110 212"><g class="fade" style="--d:0.30"><rect x="10" y="10" width="500" height="190" fill="#111" stroke="#111" stroke-width="4"/><rect x="10" y="10" width="500" height="42" fill="#b3def0" stroke="#111" stroke-width="4"/><text x="28" y="39" font-size="20">Ubuntu</text><text x="32" y="100" font-size="21" style="fill:#fff" font-family="JetBrains Mono, monospace" font-weight="600">you@laptop:~$ docker ...</text></g><g class="fade" style="--d:0.90"><circle cx="260" cy="150" r="30" fill="#fff" stroke="#111" stroke-width="4"/><path d="M244 152l8 9l16 -20" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g><g class="fade" style="--d:1.50"><rect x="600" y="10" width="500" height="190" fill="#111" stroke="#111" stroke-width="4"/><rect x="600" y="10" width="500" height="42" fill="#f5b9cf" stroke="#111" stroke-width="4"/><text x="618" y="39" font-size="20">PowerShell</text><text x="622" y="100" font-size="21" style="fill:#fff" font-family="JetBrains Mono, monospace" font-weight="600">PS C:\Users\you&gt; docker ...</text></g><g class="fade" style="--d:2.10"><circle cx="850" cy="150" r="30" fill="#fff" stroke="#111" stroke-width="4"/><path d="M840 140l20 20M860 140l-20 20" stroke="#e0245e" stroke-width="6" stroke-linecap="round"/></g></svg></div>

From now on, every `docker` command goes in the **Ubuntu window**, never PowerShell.

A line that starts `PS C:\` means you're in PowerShell.

---

## Check it works

In Terminal (Mac) or the Ubuntu window (Windows):

```bash
docker --version
docker run hello-world
```

```text
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
...

Hello from Docker!
This message shows that your installation appears to be working
correctly.
```

<p class="small">Ours: Docker version 29.8.0, build 88096ef. hello-world uses latest, fine for a one-off test; your own Dockerfile never does.</p>

---

<style scoped>section { font-size: 24px; } table { font-size: 19px; }</style>

## Branch first, and what to answer

`cd ~/semester-project && claude`, `manual mode on`, clean `git status`, then "Switch to main and pull ... make a new branch called **containerize** and switch to it."

| Claude asks to | Choose |
|---|---|
| Edit `Dockerfile`, `.dockerignore`, `README.md`, `REVIEW.md` | **Yes** |
| `git add` / `commit` / `push` on `containerize`, `gh pr create` | plain **Yes** |
| `docker build -t semester-project .`, `docker run --rm semester-project ...` | **Yes** |
| `docker system prune -a` | **No** |
| `--privileged`, or mounting your home folder (`-v ~:...`) | **No** |
| `FROM ...:latest`, or no version | **No** |
| `docker login`, `docker push` | **No** |
| Change `main`, `reset --hard`, `--force`, `git clean`, `rm -rf` | **No** |

---

<style scoped>section { font-size: 23px; } pre { font-size: 16px; }</style>

## Copy, then adapt

Second terminal window:

```bash
cd ~/ai-dev-course && git pull
cd ~/semester-project
cp ~/ai-dev-course/example-project/Dockerfile ~/ai-dev-course/example-project/.dockerignore .
```

In Claude Code (shortened; full prompt in the README, step 3c):

```text
I copied Dockerfile and .dockerignore from a Python project, a rental deal
screener, as a model. ... adapt both files to my project. Rules: start from an
official image on Docker Hub for my language, pinned to a version, never latest
(if my project is Python, use python:3.12-slim, as the model does) ... Never copy
a .env file, passwords, keys or other secrets into the image ... Keep USER nobody
unless my program writes files inside the container ... Don't add --privileged.
If my program isn't typed into, tell me the exact docker run command, ask
before adding a port, and never mount anything except this project folder.
Keep a plain-English comment above every line. Don't build or run anything yet, and don't commit.
```

---

## Read your Dockerfile

```text
Explain each line of the Dockerfile in plain English.
```

Check:

- `FROM`: an **official** image with a **version**, never `latest`
- Nothing copies a `.env` file or a secret
- `CMD`: runs **your** program, not the deal screener
- A line you don't follow? Ask about it until you do

<img class="wide-shot" src="img/hub-python.png" alt="The python page on Docker Hub, with a green Docker Official Image badge beside the name" style="width:800px">

<p class="small" style="margin-top:16px">An official image has this badge on Docker Hub. Image: hub.docker.com/_/python</p>

---

<style scoped>section { font-size: 23px; } pre { font-size: 18px; }</style>

## Build and run

Second terminal window, in `~/semester-project`:

```bash
docker build -t semester-project .
docker run -it --rm semester-project
```

<div class="wide-fig"><svg viewBox="0 0 1110 174"><g class="fade" style="--d:0.30"><rect x="10" y="6" width="210" height="42" fill="#111"/><text x="115" y="35" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">docker build</text><text x="115" y="72" font-size="16" text-anchor="middle">makes the image</text></g><g class="fade" style="--d:0.70"><rect x="400" y="6" width="320" height="42" fill="#111"/><text x="560" y="35" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">-t semester-project</text><text x="560" y="72" font-size="16" text-anchor="middle">the image&#39;s name</text></g><g class="fade" style="--d:1.10"><rect x="950" y="6" width="60" height="42" fill="#111"/><text x="980" y="35" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">.</text><text x="980" y="72" font-size="16" text-anchor="middle">this folder</text></g><g class="fade" style="--d:1.70"><rect x="10" y="96" width="180" height="42" fill="#111"/><text x="100" y="125" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">docker run</text><text x="100" y="162" font-size="16" text-anchor="middle">starts a container</text></g><g class="fade" style="--d:2.10"><rect x="250" y="96" width="80" height="42" fill="#111"/><text x="290" y="125" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">-it</text><text x="290" y="162" font-size="16" text-anchor="middle">you can type into it</text></g><g class="fade" style="--d:2.50"><rect x="545" y="96" width="90" height="42" fill="#111"/><text x="590" y="125" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">--rm</text><text x="590" y="162" font-size="16" text-anchor="middle">container deleted at the end; image stays</text></g><g class="fade" style="--d:2.90"><rect x="830" y="96" width="270" height="42" fill="#111"/><text x="965" y="125" font-size="21" text-anchor="middle" style="fill:#f6eaa4" font-family="JetBrains Mono, monospace" font-weight="600">semester-project</text><text x="965" y="162" font-size="16" text-anchor="middle">the image to run</text></g></svg></div>

- `-it`: `-i` keeps your typing connected, `-t` acts like a terminal
- No `-it`? The deal screener prints `Stopped before all the numbers were typed.`

Type your **lesson 5 hand-worked example**: same answer? **Screenshot.** Not typed into? Use the run command from step 4b with your example as input (a web page: a screenshot of the page in your browser).

<p class="small">Near the end it prints "naming to docker.io/library/semester-project:latest" (Docker Desktop adds an "unpacking to" line): that latest is your own image's label, fine.</p>

---

<style scoped>section { font-size: 24px; } pre { font-size: 17px; }</style>

## Tests in the container, and what's inside

Ask Claude for your test command (don't run it), then type it yourself:

```bash
docker run --rm semester-project python -m unittest
```

```text
Ran 39 tests in 0.002s

OK
```

**Screenshot.** Then check what went in:

```bash
docker run --rm semester-project ls -a
```

```text
.  ..  .dockerignore  Dockerfile  PLAN.md  README.md  dealscreener  tests
```

No `.env`, `.git`, `.venv`, `.claude`, `__pycache__`. Then commit: "Run the project in Docker".

<p class="small">Deal screener output (its image is called dealscreener; ls -a prints one name per line). Node.js: maybe npm test.</p>

---

<style scoped>section { font-size: 23px; } pre { font-size: 16px; }</style>

## Review it with `safe-and-private`

```text
Run the safe-and-private reviewer as a subagent on Dockerfile and .dockerignore
only. Then add a new section at the end of REVIEW.md, headed "## Lesson 7:
Dockerfile review", with one table with the columns #, Label, Finding
(file:line), Found by, Decision, Reason. Number the findings D1, D2 and so on,
so they don't clash with lesson 6's numbers. Sort the rows: Must fix first, then
Should fix, then Nice to have. Keep each finding's wording close to what the
reviewer wrote, and keep its file and line numbers. Leave Decision and Reason
empty. Do not add any finding the reviewer did not report, and do not change
any file except REVIEW.md. After the table, list in a few words the areas where
the reviewer said "Nothing found".
```

**Yes** to `REVIEW.md` (an edit, or a `cat >> REVIEW.md` command), **No** to any other file. Commit: "Review of the Dockerfile".

---

<style scoped>section { font-size: 24px; } table { font-size: 19px; }</style>

## Triage and fix, as in lesson 6

The deal screener's reviewer: 4 findings, all Nice to have. 2 `Fix`, 2 `Won't fix`.

| # | Finding | Decision | Reason |
|---|---|---|---|
| D2 | `.venv` and `venv` match only at the top folder | Fix | A bare name only matches at the top, so now `**/` |
| D3 | `FROM` uses a tag, not a digest, so the image can change | Won't fix | A digest stops security fixes arriving; `3.12-slim` is the course's pin |

- Check each finding first; every `Won't fix` needs a reason
- "Fix finding D1 in REVIEW.md. Change only Dockerfile or .dockerignore ..."
- After each fix: build again, run the tests, `ls -a` again

<p class="small">Shortened. Full section: example-project/REVIEW.md, "Lesson 7: Dockerfile review".</p>

---

<style scoped>section { font-size: 23px; }</style>

## Finish

<div class="wide-fig"><svg viewBox="0 0 1110 190"><g class="fade" style="--d:0.30"><path d="M40 150H1070" stroke="#111" stroke-width="5"/><text x="40" y="182" font-size="18">main</text><circle cx="130" cy="150" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/></g><g class="fade" style="--d:0.80"><path d="M130 150C200 150 190 70 260 70H800C870 70 860 150 930 150" stroke="#111" stroke-width="5" fill="none"/><text x="262" y="112" font-size="17">containerize (a branch)</text></g><g class="fade" style="--d:1.30"><circle cx="330" cy="70" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="330" y="40" font-size="17" text-anchor="middle">Docker files</text></g><g class="fade" style="--d:1.70"><circle cx="520" cy="70" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="520" y="40" font-size="17" text-anchor="middle">the review</text></g><g class="fade" style="--d:2.10"><circle cx="710" cy="70" r="14" fill="#f59ac0" stroke="#111" stroke-width="3.5"/><text x="710" y="40" font-size="17" text-anchor="middle">fixes, README</text></g><g class="fade" style="--d:2.60"><rect x="490" y="92" width="290" height="44" fill="#f6eaa4" stroke="#111" stroke-width="3"/><text x="635" y="121" font-size="17" text-anchor="middle">pull request: read Files changed</text></g><g class="fade" style="--d:3.10"><circle cx="930" cy="150" r="14" fill="#b3def0" stroke="#111" stroke-width="3.5"/><text x="930" y="182" font-size="18" text-anchor="middle">merge</text></g></svg></div>

1. "Add a short section called 'How to run with Docker' to README.md ..." (build, test, run commands)
2. "Push the containerize branch to GitHub and open a pull request into main titled 'Run in Docker'."
3. **Files changed:** `Dockerfile`, `.dockerignore`, `README.md`, `REVIEW.md` (and any fix): nothing else. **No `.env`**
4. **Merge pull request**, **Confirm merge** (or **Squash and merge**), then "Switch back to main and pull the latest changes from GitHub."

Tidy up, optional, typed yourself: `docker image prune` deletes only unused leftovers (`[y/N]`). Never `docker system prune -a`.

<p class="small">Committed to main? Lesson 5's rescue steps, with rescue-containerize.</p>

---

<style scoped>section { font-size: 23px; } table { font-size: 19px; }</style>

## When it goes wrong

| What you see | Most likely |
|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktop isn't running: start it, wait until it says it is running, try again |
| `docker` not found, or Ubuntu suggests `snap install docker` | Don't install Docker in Ubuntu: **WSL Integration**: Ubuntu on, **Apply**, new Ubuntu window |
| Line starts `PS C:\` | You're in PowerShell: use the Ubuntu window |
| `Unexpected WSL error` | Virtualization off in BIOS/UEFI: office hours |
| `Stopped before all the numbers were typed.` | You left out `-it` |
| `Permission denied` or `EACCES` (program or tests) | Remove `USER nobody`, or ask Claude |
| `exec format error`, `no matching manifest` | Made for another chip: ask Claude for official images for your chip |
| `ls -a` shows `.env` or `.git` | Add it to `.dockerignore` with `**/`, build, check again |

---

<!-- _class: sky -->

<style scoped>section { font-size: 24px; } table { font-size: 19px; }</style>

## Assignment

- The **merged PR** address: `Dockerfile`, `.dockerignore`, README section, `REVIEW.md`
- Screenshot: **tests passing in the container**
- Screenshot: **your program in the container** on your own example, hand-worked answer beside it
- Reflection: one thing the container made you notice; what `safe-and-private` said and what you did

| Criterion | Points |
|---|---|
| Dockerfile and `.dockerignore` merged by PR: pinned official base, last line runs your program, nothing secret or unneeded copied in | 4 |
| Tests and program in the container, screenshots, hand-worked comparison | 3 |
| Reflection | 3 |

**Next lesson: Debugging with AI, and midterm check-in.** Bring your merged containerize PR.
