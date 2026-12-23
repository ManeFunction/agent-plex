# Changelog

All notable changes to this project are listed here.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.2.0] - 2026-12-23
### Added
- New `snow` theme, with white, cyan and light blue snowflakes slowly falling behind the chat. You can use the same
  effect in your own themes too, just add `effect = "snow"`.

## [1.1.0] - 2026-12-03
### Added
- One-shot answers (`plex "question"`) are now saved to the history too, so you can ask something quickly and then
  reopen it with `plex -r` or in the chat. If you don't want that, set `save_one_shot = false` in `config.toml`.

### Changed
- One-shot questions still delete conversations older than `keep_days`, but now it happens while the answer is on its
  way, and not before the question is sent.

## [1.0.0] - 2026-11-21
### Added
- When you select text in the chat with the mouse, it's copied to the clipboard right away, and a toast tells you how
  much was copied.

### Changed
- The prompt doesn't lose focus anymore when you click the chat, the slash menu or any blank spot, so you can just keep
  typing.
- The short version flag is now `-v` instead of `-V` (`--version` is still the same).

## [0.9.0] - 2026-11-19
The first public release of agent-plex, a fast and good-looking Perplexity chat for your terminal, built on
Perplexity's Agent API. You can install it from PyPI as `agent-plex` or with Homebrew from `manefunction/tap`, and the
command is just `plex`.

