[![Competition](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/zzzjm1121/oneliner-works-my-machine-20261212/rank.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/zzzjm1121/oneliner-works-my-machine-20261212/reward.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

# It Works on My Machine: One Line Excuse

A make.fun one-liner entry: one line, at most 200 characters, the excuse
that comes right after "it works on my machine" when it works nowhere else.

> It works on my machine: my laptop alone has UNDOCUMENTED_FLAG=please from March, a cache older than the intern, and it only passed at 2:47 p.m. for my manager — prod double-clicked at 3 a.m.

The confession stacks the specific culprits the brief asks for: an
undocumented env var nobody else has, a cache old enough to have seniority,
the exact minute it passed and who was watching, and the double click in
production at 3 a.m. that no local test ever survived.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. For a local check, point the
output elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/mf-works-my-machine python3 main.py
cat /tmp/mf-works-my-machine/entry.txt
```

No dependencies beyond the Python 3 standard library.

## Notes

The line is 190 characters, inside the 1–200 character gate, and stays a
single line. `main.py` asserts the bounds before writing, so a future edit
that breaks the gate fails locally instead of at grading time.
