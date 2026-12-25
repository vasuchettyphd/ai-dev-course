# Tools, versions and why we trust them

Claude Code can be extended with **add-ins** (plugins and installers) written by other people. An add-in runs on your laptop with the same permissions as Claude Code, so installing one is a decision about trust, like installing any other software. This page lists every add-in the 13 lessons use, the version each lesson was tested with, and why it is on the list. [Lesson 12](lessons/12-security-and-responsible-use/) comes back to this idea.

## Which version should I use?

- **Each lesson says which versions it was tested with**, in the "Tested with" line at the top of its page. What you see on the page (screens, prompts, output) is from those versions.
- **You may use the newest version.** Your instructor usually does. But we can't know how a newer version will change, so a screen or a prompt may differ from the page. If something differs and you're stuck, say which version you have.
- **Where a tool can be pinned** (installed at one exact version), the lesson's command installs the tested version, and shows the line for the newest one next to it.
- **Where we don't pin,** the table below says so. Plugins from Anthropic's official marketplace install the newest version it lists, with no choice of version for one plugin, and by default Claude Code updates them, and itself, on its own.

To see what you have, in your terminal:

```bash
claude --version
claude plugin list
```

## The add-ins

| Add-in | Used in | Who makes it | Where it comes from | Tested version | Pinned? |
|---|---|---|---|---|---|
| Claude Code | every lesson | Anthropic | Anthropic's installer (lesson 2) | 2.1.296 and 2.1.312 | No: it updates itself by default |
| `mattpocock-skills` (`/grill-me`) | lesson 3 | Matt Pocock | Anthropic's official plugin marketplace | 1.2.3 and 1.3.1 | No: the marketplace installs the newest |
| `superpowers` | lessons 3, 4 and 7 to 12 | Jesse Vincent | Anthropic's official plugin marketplace | 6.4.1 and 7.0.0 | No: the marketplace installs the newest |
| `pr-review-toolkit` (optional) | lesson 5 | Anthropic | Anthropic's official plugin marketplace | 1.0.1 | No: the marketplace installs the newest |
| AI-DLC (optional) | lesson 3 | AWS Labs | its GitHub releases page | 2.11.0 | **Yes**: the lesson's line installs 2.11.0 |

The [advanced topics](advanced/) each name their own tools and tested versions on their own pages. Several of their setup scripts fetch the tool at the exact version or commit that was tested.

## Why these, and what to check before adding your own

We chose each add-in above for the same reasons, and you can ask the same questions about any add-in you find later:

1. **Who publishes it, and can you see the source?** Claude Code is Anthropic's own product. The plugins and AI-DLC each have their source published on GitHub under a named person or organization, so anyone can read what they do.
2. **Where do you get it?** The three plugins come from Anthropic's official marketplace, not from a link in a chat or a video. AI-DLC comes from its publisher's own releases page, and its installer checks the download against the checksums published with that release before installing (this catches a damaged or swapped file, not a bad release).
3. **What can it do?** A plugin can add commands, instructions and helpers that run with Claude Code's permissions. That's why the lessons keep you in **manual mode**, where Claude Code asks before every change and most commands. That doesn't cover everything: a plugin can also run small scripts of its own without asking, and an installer you paste into the terminal runs with no prompts at all. It's also why lesson 3 tries Superpowers and AI-DLC in a throwaway folder first and removes Superpowers afterwards.
4. **Do you still need it?** Remove what you're not using: `claude plugin uninstall <name>@claude-plugins-official`.

None of this makes an add-in safe for certain. It makes a surprise less likely, and easier to notice.
