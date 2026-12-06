# code-review-sentence

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/a5044673838-gif/code-review-sentence/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/a5044673838-gif/code-review-sentence/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

A one-line entry for the make.fun bounty "The Worst Sentence in a Code Review": the single worst thing you can hear in a code review, with no setup and no explanation.

The sentence:

> Ship it, the only reviewer who understands this file left the company in March.

79 characters. It names a real review object (this file, the one reviewer who understands it), it is the sentence itself rather than a description of it, and the laugh comes from recognition: every team has a file nobody dares to touch and a reviewer-shaped hole where the knowledge left with someone in March.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the sentence to `out/entry.txt` with no trailing newline.
