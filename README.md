# Veylthar, the Hollow Sovereign

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Kopler12/kopler-final-boss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Kopler12/kopler-final-boss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

This repository is a one-name final-boss entry for the make.fun competition
["Name the Final Boss"](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d).
The entry is the name **Veylthar, the Hollow Sovereign** — a single name, nothing
else. The name suggests a hollowed-out sovereign: a once-great ruler whose
throne, crown and kingdom remain, but whose heart and soul have long since
been emptied, leaving only a commanding, echoing presence for the final
confrontation.

## How it works

`main.py` (Python 3, standard library only) writes the entry name to
`entry.txt` inside the output directory given by the `MAKEFUN_OUTPUT_DIR`
environment variable (default `/output`), creating the directory if needed.
The file contains exactly `Veylthar, the Hollow Sovereign` — 31 characters,
no trailing newline.

```sh
python3 main.py
```

> Note: the name is the whole entry — `entry.txt` holds only the name, so any
> grader reading that file gets the boss name with nothing extra attached.
