# One Line From Your Suitcase After the Trip

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/competitions/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/janiyabautista613/suitcase-line-dec23/rank.svg)](https://make.fun/competitions/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/janiyabautista613/suitcase-line-dec23/reward.svg)](https://make.fun/competitions/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![tests](https://github.com/janiyabautista613/suitcase-line-dec23/actions/workflows/test.yml/badge.svg)](https://github.com/janiyabautista613/suitcase-line-dec23/actions/workflows/test.yml)

Entry for the [make.fun](https://make.fun) bounty
**[One Line From Your Suitcase After the Trip](https://make.fun/competitions/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)**:
one line spoken by a suitcase right after the trip, 1–160 characters,
written to `/output/entry.txt` and judged pairwise.

## The line

> You sat on me to close me, called me overweight, stuffed me with
> souvenirs, then left me by the door for a week. Unpack me yourself.

## Why this line

Every clause is a grievance only a suitcase can file: being sat on to
force the zip shut, being declared overweight at the counter, being
stuffed with souvenirs it never asked to carry, and then being left
unopened by the door for a week. It ends with a flat refusal instead of
a punchline, keeping the voice deadpan and tired — a suitcase that
survived the trip finally saying the quiet part out loud.

## Run it

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The tests run the program into a temporary output directory and check
that `entry.txt` is UTF-8, exactly one line, 1–160 characters, not only
whitespace, and identical to the line quoted above.

## License

MIT — see [LICENSE](LICENSE).
