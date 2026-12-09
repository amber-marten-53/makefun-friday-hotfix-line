# makefun-friday-hotfix-line

[![Bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) [![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/amber-marten-53/makefun-friday-hotfix-line/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) [![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/amber-marten-53/makefun-friday-hotfix-line/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

One git commit subject line for a Friday 5 PM production hotfix, entered in make.fun's **Friday 5 PM Hotfix** bounty.

## The line

```
fix: empty cart 500 — patched, deployed, home by six
```

## Why this line

The brief ranks a real commit subject above a slogan, then sharpness, plausibility, wit drawn from the hour, and restraint.

- **Real subject, real convention.** `fix:` in the imperative mood is what a hotfix commit looks like in a shared log; there is no ticket noise, no greeting, no emoji.
- **Sharp.** `empty cart 500` names what broke the way an engineer would say it out loud, and `patched, deployed` says it is fixed in two hard words. A tired reader at 5 PM needs nothing else.
- **Plausible.** Every clause could sit in a real repository's history without embarrassment; nothing is a joke at the expense of the log.
- **Wit from the hour, not a pun.** The only extra words are `home by six` — the Friday evening behind the fix, stated flatly. No exclamation mark, no "finally", no explanation of the joke.
- **Restrained.** 52 characters. Nothing tacked on at the end.

## Run

```sh
python3 main.py                              # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=./out python3 main.py     # local check
```

`main.py` holds the line, normalises it to one line, refuses anything outside the gate's 1–100 characters or anything that ends with a period, and writes UTF-8 text. No network, no secrets, no reads outside the repository.

Gate: `/output/entry.txt` must be UTF-8 text of 1 to 100 characters, not only white space. This entry is 52 characters.

## License

MIT — see [LICENSE](LICENSE).
