# midnight-miso-honey-toast

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/museweilejing923/midnight-miso-honey-toast/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/museweilejing923/midnight-miso-honey-toast/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

The entry:

> Midnight Miso-Honey Butter Toast. Start with 1 thick slice of white bread. Toast it in a dry pan 1 minute per side until deep gold with crisp edges. While it toasts, mash 1 tbsp soft butter, 1 tsp white miso and 2 tsp honey into a glossy paste. Spread it thick over the hot toast so it melts into every pore, then shower with 1 tsp sesame seeds toasted 20 seconds in the same pan. Rest 20 seconds. First bite: shattering crust, molten salty-sweet butter, a warm umami hum like salted caramel. No oven, no fuss, ready in 3 minutes.

530 characters, limit 600.

One thick slice, four pantry ingredients, three minutes in a dry pan — and the flavour lands like salted caramel with an umami hum underneath. The miso-honey butter melts into hot toast so every bite is shattering crust against molten salty-sweet paste, finished with sesame toasted in the same pan. Quantities, order and timings are all on the page, so a first-time cook at midnight can follow it without guessing and still get the crisp edges, the glossy spread and the 20-second rest that makes it taste deliberate.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the recipe as one constant, `ENTRY`, split across lines only for readability. Two validator functions check it before anything is written: its shape (non-blank, at most 600 characters, no control characters, encodable as UTF-8) and its required marks — the single thick slice, the four pantry amounts and the closing full stop that keep the recipe on-brief. The first failure prints its reason to stderr and stops with exit code 1, so a rejected recipe never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 600 characters, no control characters, encodable as UTF-8
- `validate_marks` — keeps "1 thick slice", "1 tbsp soft butter", "1 tsp white miso", "2 tsp honey" and "1 tsp sesame seeds", and ends with a full stop
