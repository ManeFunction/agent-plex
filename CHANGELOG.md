# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.2.0] - 2026-12-23
### Added
- New `snow` theme: white, cyan and light blue snowflakes slowly falling behind the chat. Your own themes can use it too,
  with `effect = "snow"`.

## [1.1.0] - 2026-12-03
### Added
- One-shot answers (`plex "question"`) are saved to the history too, so you can reopen them with `plex -r` or in the
  chat. Set `save_one_shot = false` in `config.toml` to skip them.

### Changed
- One-shot questions delete conversations older than `keep_days` while the answer is on its way, instead of before
  sending the question.

## [1.0.0] - 2026-11-21
### Added
- Selecting text in the chat with the mouse copies it to the clipboard, with a toast saying how much was copied.

### Changed
- Clicking the chat, the slash menu or any blank spot no longer takes focus away from the prompt, so you can keep typing.
- The short version flag is now `-v` instead of `-V` (`--version` is unchanged).

## [0.9.0] - 2026-11-19
First public release of agent-plex: a fast, good-looking Perplexity chat for your terminal, built on Perplexity's
Agent API. Install it from PyPI as `agent-plex` or with Homebrew from `manefunction/tap`; the command is `plex`.

