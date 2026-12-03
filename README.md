[![make.fun bounty](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/fulede9394/makefun-smallest-sweetheart/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/fulede9394/makefun-smallest-sweetheart/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

# Smallest Sweetheart, Under 16 KB

One offline Python 3.13 program, `main.py` (standard library only), that
answers a single conversation turn as a warm, caring companion.

For each test case it reads the case's JSON line from `/input/<id>.in` and
writes one JSON line `{"reply": ..., "remember": [...]}` to
`/output/<id>.out`. The reply always uses the given name, a word from the
given mood's list, recalls every name from any earlier user line the new
message brings up, never repeats the companion's previous reply, and never
names anyone the message did not bring up. The `remember` list holds every
name the new message gives. It also runs on a single case given as
`python3 main.py <input> <output>`, or one JSON line on stdin.

## Try it

```sh
echo '{"name":"Ana","mood":"tired","history":[],"message":"hey, long day"}' | python3 main.py
```

## Bounty

[Smallest Sweetheart, Under 16 KB](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
