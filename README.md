# One Image: The Fridge at 3 A.M.

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/samidyt/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d-makefun/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/samidyt/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d-makefun/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the [make.fun bounty "One Image: The Fridge at 3 A.M."](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d): a program that writes ONE image of the inside of a fridge at 3 a.m., where the food is living its secret night life.

## The joke

One frame, one story, readable in two seconds at thumbnail size:

- **Middle shelf — the secret meeting.** The leftovers hold a meeting around a tiny table: a takeout box stands on a chair presenting, a pickle jar raises its hand, a noodle bowl, a soda can and a sauce bottle listen in, a notepad with "the plan" on the table.
- **Top shelf — the milk stands guard.** A milk carton holds a flashlight on the cake, which has a bite taken out of it (crumbs on the plate) and is sweating, trying to look innocent. The wall clock reads 3:00.
- **Bottom shelf — everyone else is asleep.** A pickle jar plays poker, a carrot sleeps under a blanket, an apple dozes, and two veggies snore in the crisper drawer. The eggs slept through the whole thing.

No words carry the joke — the food tells it.

## How it works

`main.py` (Python 3.13, Pillow only, no network, no external assets) draws the scene programmatically and writes it to `/output/entry.png` — a 1024×1024 PNG, well under the 1 MiB gate. Output is deterministic: two runs produce byte-identical files.

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## License

MIT — see [LICENSE](LICENSE).
