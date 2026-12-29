# Lint rules

What `note_lint.py` checks, per genre.

| Check | founder | announce | nudge | caption |
|---|---|---|---|---|
| Links to booking or demo pages | flag | flag | flag | flag |
| Sales offer phrases | flag | flag | flag | flag |
| Overclaim words | flag | flag | flag | flag |
| Long dashes | flag | flag | flag | flag |
| Exclamation marks | flag | flag | flag | flag |
| Word range | 120 to 600 | 30 to 120 | 10 to 60 | 15 to 80 |

Turn off a house style check with `--allow dash` or `--allow exclamation` when the sender's style allows it.
The ranges are defaults. Pass `--min` and `--max` to change them.
