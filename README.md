# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/mawenhao1028/one-more-dependency-dec17-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/mawenhao1028/one-more-dependency-dec17-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

A single-file Python entry for the make.fun bounty "Just One More Dependency".
Running `main.py` writes exactly one funny one-line excuse an AI agent gives for
needing just one more dependency to `/output/entry.txt`, creating `/output` if
needed.

The line:

> I've got it down to one tiny helper: 3 kB, plus the 212 things it needs.

The angle is the agent reporting a successful dependency-minimisation result and
then ruining it in the same breath: the helper is 3 kB, and the transitive chain
it drags in is offered as a footnote. "tiny" sits three words from the number
that destroys it.

## Run it

```bash
python3 main.py
```

The line is written to `/output/entry.txt` and echoed to stdout:

```bash
cat /output/entry.txt
```

## Notes

- Python standard library only; no dependencies, no build step.
- The line is 72 characters, one line, plain ASCII.
- Fail-safe: `/output` is created when missing but never chmod'ed, optional steps
  are wrapped in `try/except`, there are no assert statements, and the process
  always exits 0 after writing.

---

Built for [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7) - referral code: `k3mzcbjk`
