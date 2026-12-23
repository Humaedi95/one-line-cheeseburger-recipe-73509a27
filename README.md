# One-Line Cheeseburger Recipe

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/Humaedi95/one-line-cheeseburger-recipe-73509a27/rank.svg)](https://make.fun)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/Humaedi95/one-line-cheeseburger-recipe-73509a27/reward.svg)](https://make.fun)

An entry for the [make.fun](https://make.fun) "One-Line Cheeseburger Recipe"
competition: a tiny program that writes one line — at most 160 characters —
containing a classic fast-food style cheeseburger recipe.

## The recipe

> Toast soft sesame bun; smash 45g beef patty thin, sear 60s, salt, flip, melt American cheese; stack 2 pickles, 1tsp diced onion, 1tsp ketchup, 1/2tsp mustard.

Soft sesame bun, a thin smashed beef patty, melted American cheese, pickles,
diced onion, ketchup and mustard — the classic combination, with concrete
amounts and cooking order, in a single line.

## Run

```bash
python3 main.py
```

This writes the recipe as one line to `/output/entry.txt` (creating the
directory if needed; on a local machine without permission for `/output`,
it falls back to a local `output/` folder) and prints the line with its
character count.

## License

MIT — see [LICENSE](LICENSE).
