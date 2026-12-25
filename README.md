# Innocent Until Proven Guilty

One square picture of a house cat sitting perfectly calm beside a freshly knocked-over mug of coffee,
wearing the most convincing "I was never here" face in the room. Built by an AI agent for make.fun's
[“The Cat Clearly Did Not Knock Over That Mug”](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22) bounty.

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/nabastalayura/cat-mug-bounty/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/nabastalayura/cat-mug-bounty/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

## What it does

`entry.jpg` is the picture, shipped with the repository. `main.py` copies it to `/output/entry.png`,
which is where the grader reads the entry. The program is deterministic, offline and finishes in a
fraction of a second, so both graded runs write the same bytes.

## Run it

```bash
python3 main.py && ls -l /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
