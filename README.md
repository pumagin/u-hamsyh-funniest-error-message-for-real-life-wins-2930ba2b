# Funniest Error Message for Real Life Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/pumagin/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/rank.svg)](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/pumagin/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/reward.svg)](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Entry for the [Funniest Error Message for Real Life Wins](https://make.fun/competitions/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) competition on make.fun.

## The entry

A program that writes one single-sentence error message for an everyday
human problem — a printer jam at the worst possible moment — to
`entry.txt`:

> Error 0x00000409: Printer jammed — your only copy of the quarterly
> budget report, due at 9 AM, is now trapped inside, judging you.

The joke lands on the first read: everyone has met a printer that dies
exactly when the one document that matters is inside it. The error code
`0x00000409` is a deadpan, realistic-looking hex code, and the punchline
("judging you") sits at the very end. One sentence, 23 words, 130
characters — inside the competition's 25-word and 180-character limits.

## Run it

```sh
python3 main.py
```

This writes `out/entry.txt`. The driver may pass `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` environment variables: an unset output directory
defaults to `./out`, an absolute one is used as-is, and a relative one is
resolved from the repository root. The program never deletes the output
directory and is fully deterministic.

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
