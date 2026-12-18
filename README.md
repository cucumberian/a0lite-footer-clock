# a0lite-footer-clock

A0 Lite plugin: the current time at the right edge of the hints row (the footer under the input box).

## What it does

- Adds `HH:MM` at the right edge of the hints row under the input box, padded with non-breaking spaces so it stays at the edge. If there is no room, the clock is not shown.
- A background task refreshes the box at the start of every minute, so the time updates by itself.
- Uses the extension hooks `extensions.input.hints` and `core.kernel.start`; no changes to A0 Lite are needed and only the Python standard library is used.

## Install

```text
/plugins check cucumberian/a0lite-footer-clock
/plugins install cucumberian/a0lite-footer-clock
/reload
```

The plugin ID after installation is `cucumberian/a0lite_footer_clock`.

## Configuration

None. Turn the plugin off with `/plugins off cucumberian/a0lite_footer_clock`.

## Files

- `plugin.json` — plugin manifest.
- `plugin.yaml` — index metadata for the Agent Zero plugin index.
- `extensions/footer.py` — the extension.

## License

MIT

[![A0 Lite Plugin](https://api.agent-zero.ai/lite/plugins/badge.svg?repo=cucumberian/a0lite-footer-clock)](https://www.agent-zero.ai/p/lite/plugins/?repo=cucumberian/a0lite-footer-clock)
