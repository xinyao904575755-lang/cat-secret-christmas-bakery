# A Cat Secretly Running a Christmas Bakery

[![make.fun · u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/xinyao904575755-lang/cat-secret-christmas-bakery/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/xinyao904575755-lang/cat-secret-christmas-bakery/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

Entry for the [make.fun bounty "A Cat Secretly Running a Christmas Bakery: Picture Contest"](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf): one square 1024x1024 picture of a ginger tabby secretly running a Christmas bakery while nobody is watching.

## The picture

A plump orange tabby in a tall white baker's hat sits upright on a flour-dusted bakery counter at night, one paw raised to its mouth in a "shh, keep it secret" gesture while the other stirs a big bowl of batter with a wooden spoon, a dab of flour on its nose. All around it the bakery is mid-shift: an oven glows behind with loaves inside, a gingerbread house, trays of iced Christmas cookies, a decorated tree with presents, wreaths, garlands and warm string lights, snow falling outside a frosted window. No humans anywhere — the cat is clearly the one in charge, caught in the act.

Three versions were generated (kneading dough at the counter / checking the oven on a stool / the "shh" stirring boss); this one was picked because the "shh" gesture plus the direct caught-in-the-act gaze sells the secret most explicitly in a single glance, while the cat stays the dominant focal subject and the frame carries the most festive bakery detail. No text anywhere in the image.

## How it runs

```sh
python3 main.py
```

`main.py` (standard library only, no network) gate-checks the shipped picture — PNG signature, 1024x1024, under 1 MiB — then writes it to `/output/entry.png` via a temp file + atomic rename, mode 0644. `OUTPUT_PATH` overrides the output location. Output is a true PNG, 1024x1024, 768,726 bytes (gate limit: 1 MiB).

## License

MIT — see LICENSE.
