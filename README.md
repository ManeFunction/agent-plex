# agent-plex

A fast and good-looking [Perplexity](https://www.perplexity.ai/) chat for your terminal. You ask, it researches and streams the answer live, with sources, and keeps the chat history.

```
brew install manefunction/tap/agent-plex
```
```
pip install agent-plex
```

plex works through Perplexity's [Agent API](https://docs.perplexity.ai/) (`/v1/agent`), so you **don't** need a Perplexity subscription. The package is called `agent-plex`, but the command it installs is just `plex`.

> The API is billed per use with an API key, and a Perplexity Pro subscription doesn't cover it. But a typical `fast` answer costs about $0.002, and plex shows the cost under every answer, so you always know what you pay for.

You can use it as a full-featured shell. The UI and commands should feel familiar if you've used other popular agentic CLIs, like Claude Code or OpenCode.
![](https://raw.githubusercontent.com/wiki/ManeFunction/agent-plex/shell-ui.png)

Or you can just ask a quick question right in the terminal and get the answer in place, without interrupting your work or switching to another tool.
![](https://raw.githubusercontent.com/wiki/ManeFunction/agent-plex/in-place-answer.png)

So why not just use one of those big harnesses? Because they spend more than 10K tokens on every first message only to "set up" the model, and that is unnecessary when all you want is a quick answer.
Perplexity is mainly a search-and-summarize engine, and **plex is your door to it with nothing in between**, built for quick use with minimal time and tokens spent.

> [!IMPORTANT]
> This design has a downside: Perplexity doesn't store your context on the server side,
> so every new message in a chat resends the whole history, and the cost grows with it.
> You can continue a chat, of course, but plex is not meant for long conversations.

## Features

- Chat UI with streamed answers, inline source citations and the cost under every answer.
- One-shot mode, handy for scripts: `plex "question"`. You can also pipe something in, and it will be appended to the question.
- Effort presets from `fast` to `ultra`, or you can pick a specific model and its reasoning effort yourself.
- Saved conversations: reopen the last one, find one by id or title, rename, delete, or clear everything at once.
- History sidebar, command palette, `/commands` with tab completion, and a command to copy the last answer.
- Themes: some keep your terminal's own colors, a few are full-color, and you can add your own with a small TOML file.
- Your API key is stored in a file that only you can read, or taken from `PERPLEXITY_API_KEY` if you prefer that.

## Installation

I recommend installing **agent-plex** with `brew` or `pip` if you can, because then it's easy to keep it up to date.

1) **brew (Recommended for Mac and Linux users)**
    - Run `brew tap manefunction/tap && brew trust manefunction/tap` in your terminal to add my tap (app source), if you haven't done it already.
    - Run `brew install agent-plex` to install the app.
    - Verify the installation with `plex --version`.
    - That's it: run `plex` from any folder.
2) **pip (Recommended for everyone with a Python environment)**
    - First of all, check that you have Python 3.11 or newer: run `python --version` in your terminal. Mac and Linux
      usually have it already, and on Windows you can get it from the [official website](https://www.python.org/downloads/).
    - Run `pip install agent-plex` to install the app from [PyPI](https://pypi.org/project/agent-plex). On a Mac you
      may need `pip3` instead of `pip`. And remember that the package is `agent-plex`, but the command is `plex`.
    - Verify the installation with `plex --version`.
    - That's it: run `plex` from any folder.
3) **From source (for advanced users)**
    - Clone the repository or download the source code from GitHub.
    - Go to the folder with the code in your terminal and run `pip install .`
    - Verify the installation with `plex --version`.

## Usage

### Log in

```sh
plex auth login           # paste a key from https://www.perplexity.ai/account/api
```

It works the same way as in OpenCode: the key is stored in `~/.local/share/plex/auth.json` with mode `600`. Or you can skip this step and just start `plex`, it will ask for a key the first time. If you have `PERPLEXITY_API_KEY` in the environment, it takes precedence over the stored key.

| Command | |
|---|---|
| `plex auth status` | shows which key is in use (masked) |
| `plex auth logout` | removes the stored key |

### Chat

```sh
plex                      # open the chat
plex -r                   # reopen the last conversation
plex -o "python"          # reopen a conversation by id or title text
plex --history            # list saved conversations
plex --clear              # delete all saved conversations (asks y/n first)

plex "what's new in Python 3.15?"      # one-shot: print the answer and exit
git diff | plex "review this"          # piped input is appended to the question
plex -p high "compare uv and pip"      # pick an effort preset
plex -m openai/gpt-6-luna -e high "…"  # a specific model and its effort
```

### Keys

| Key | Action |
|---|---|
| `enter` | send |
| `shift+enter` / `alt+enter` / `ctrl+j` | new line |
| `↑` / `↓` on an empty prompt | recall earlier questions |
| `esc` | cancel the answer being written |
| `ctrl+n` | new chat |
| `ctrl+s` | history sidebar |
| `ctrl+e` | effort preset picker |
| `ctrl+p` | command palette |
| `ctrl+q` | quit |

### Commands

Type `/` to see the suggestions, then press `tab` to complete the one you need.

| Command | |
|---|---|
| `/new`, `/clear` | new conversation |
| `/history` | browse history |
| `/preset [level]` | effort preset: `fast` · `low` · `medium` · `high` · `xhigh` · `ultra` (drops a selected model) |
| `/effort [level]` | effort for the selected model: `minimal` · `low` · `medium` · `high` · `xhigh` · `max` · `default` (in preset mode, asks for a model first) |
| `/model [id]` / `/model off` | pick a model from the list your key can use, or give an id (e.g. `perplexity/sonar`) / go back to presets |
| `/search [on\|off]` | toggle web search |
| `/sources` | sources of the last answer |
| `/copy` | copy the last answer |
| `/rename <title>` | rename this conversation |
| `/delete` | delete this conversation |
| `/theme` | change the theme |
| `/login` | set the API key |
| `/help` | keys and commands |
| `/quit`, `/exit` | exit |

### Files

| Path | |
|---|---|
| `~/.local/share/plex/auth.json` | API key (0600) |
| `~/.local/share/plex/sessions/*.json` | conversations, saved after every answer; ones not updated in 64 days (`keep_days`) are deleted when plex starts |
| `~/.local/share/plex/state.json` | last used effort, model, reasoning effort, search and theme, plus the model last seen for each effort level |
| `~/.config/plex/config.toml` | optional defaults (see below) |

### Themes

| Theme | Description |
| --- | --- |
| `terminal` (default) | Your terminal's own background, text and palette, even the accent, so it fits any color scheme you have, light or dark |
| `terminal-coral`, `terminal-green`, `terminal-violet` | Your terminal's own background, text and palette, plus a single accent color |
| `tokyo-night`, `catppuccin-mocha`, `dracula`, `gruvbox` | Full-color themes with their own palettes |
| `matrix` | Mostly just a gimmick: `terminal-green` with dim digital rain falling behind the chat. |
| `snow` | Another gimmick, but a cozy one: your terminal's own background with white, cyan and light blue snow falling behind the chat. |

Each theme is just one TOML file, named after the theme. The bundled ones live in [`src/plex_cli/themes/`](https://github.com/ManeFunction/agent-plex/tree/main/src/plex_cli/themes), so you can use them as examples.

To add your own, put a file in `~/.config/plex/themes/` (or `$XDG_CONFIG_HOME/plex/themes/` if that's set, the same on Linux and macOS). You don't need to create this folder yourself, plex does it the first time you open the chat UI (but not for one-shot questions) and leaves an empty `PUT_YOUR_THEMES_HERE` file in it, so it's hard to miss.

Your themes are loaded together with the bundled ones and show up in `/theme` the next time plex starts. If your file has the same name as a bundled theme, it replaces that theme. And if there is a mistake in a file, plex skips it and tells you why at startup.

For a terminal-style theme you only need an accent:

```toml
# ~/.config/plex/themes/terminal-teal.toml
terminal = true       # use the terminal's own background, text and palette
accent = "#2AA198"    # any hex color, or a terminal color like "ansi_cyan"
# effect = "snow"     # optional animated background ("rain" is the one `matrix` uses)
```

A full-color theme sets its own colors. Only `primary` is required, everything else is optional:

```toml
# ~/.config/plex/themes/my-theme.toml
primary = "#88C0D0"     # highlights
secondary = "#81A1C1"   # your messages, key hints
accent = "#EBCB8B"      # answer bar, focused input
warning = "#EBCB8B"
error = "#BF616A"
success = "#A3BE8C"
foreground = "#D8DEE9"  # text
background = "#2E3440"
surface = "#3B4252"     # sidebar, menus, dialogs
panel = "#434C5E"       # borders
dark = true             # false for light themes

[variables]             # optional fine-tuning with Textual theme variables
border = "#88C0D0"
```

## Notes

plex is built on the [Perplexity Python SDK](https://github.com/perplexityai/perplexity-py), [Textual](https://textual.textualize.io/) and [Rich](https://github.com/Textualize/rich).
It's an unofficial client, and it is not affiliated with Perplexity AI in any way.

## Author

I'm Ilia Petrov-Komotskii ([Mane Function](https://github.com/ManeFunction)), and I made agent-plex. If it saves you some time, you can [support it on GitHub Sponsors](https://github.com/sponsors/ManeFunction).

## Repository info

This repo follows the [Conventional Commits](https://www.conventionalcommits.org/) specification.

[![GitHub release (latest by date)](https://img.shields.io/github/v/release/ManeFunction/agent-plex)](https://github.com/ManeFunction/agent-plex/releases/latest)
[![GitHub All Releases](https://img.shields.io/github/downloads/ManeFunction/agent-plex/total)](https://github.com/ManeFunction/agent-plex/releases)
[![PyPI version](https://img.shields.io/pypi/v/agent-plex)](https://pypi.org/project/agent-plex/)
[![PyPI downloads](https://img.shields.io/pypi/dm/agent-plex)](https://pypi.org/project/agent-plex/)
[![GitHub Sponsors](https://img.shields.io/github/sponsors/ManeFunction?label=Sponsor&logo=GitHubSponsors&style=flat)](https://github.com/sponsors/ManeFunction)
