[![make.fun competition](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/mikeytenji/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/mikeytenji/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

# Santa's Late Delivery Excuse

A one-line make.fun bounty entry: the funniest excuse Santa could give at
your door for a Christmas parcel that has arrived unexpectedly late.

The line:

> Sorry I'm late — an elf gift-wrapped me by mistake, and nobody could find the end of the tape.

94 characters, one line. Two visual beats in a single sweep — Santa himself
gift-wrapped by an elf, then the universal frustration of hunting for the
end of the tape — which together explain a delivery arriving well after
Christmas with no explanation needed. It was selected from 34 original
candidates across five families (visual absurd, reversed logic, too-honest
sly confession, wrong person/detail, warm frazzled) through a pairwise
elimination tournament judged on the brief's criteria in order, then held
against eight polish variants, all of which were rejected for slowing the
setup, burying the punch word "tape", or explaining the gag.

## How it works

`main.py` holds the entry as a single constant, validates it against the
competition gate (one line, UTF-8, 1–140 characters, not whitespace only,
single spaces, no leading or trailing whitespace, no control characters),
and writes it to `entry.txt` in the output directory: `MAKEFUN_OUTPUT_DIR`
when set, otherwise `/output`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
