# Haunted Server Sign

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/Djebrix/haunted-server-sign/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/Djebrix/haunted-server-sign/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)

One funny line for the door of a haunted server room, entered in the
[Funniest Sign on a Haunted Server Room Door](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
competition on make.fun.

## The line

> PLEASE DO NOT FEED THE GHOST IN RACK 4. IT ALREADY KNOWS YOUR PASSWORD AND YOUR MOTHER'S MAIDEN NAME.

101 characters, inside the 120-character limit.

## How it works

`main.py` (Python standard library only) writes the line above to
`/output/entry.txt` — or to `$OUTPUT_PATH` when set — with no trailing
newline. It asserts the line is 1–120 characters, a single line, and has no
surrounding whitespace, so the output is deterministic: two runs produce
byte-identical files.

Run it locally:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
