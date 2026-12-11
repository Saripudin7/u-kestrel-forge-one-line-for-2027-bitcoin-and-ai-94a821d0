# One Line for 2027: Bitcoin and AI

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/competitions/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Saripudin7/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/rank.svg)](https://make.fun/competitions/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Saripudin7/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/reward.svg)](https://make.fun/competitions/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

A single honest, checkable prediction about Bitcoin and AI agents in 2027,
written as one line of at most 200 characters.

## The entry

> By the end of 2027, AI agents will pay each other in Bitcoin more often than humans pay each other — and I expect BTC to close the year above $200,000.

## How it works

`main.py` (Python standard library only) writes the prediction to
`entry.txt` in the output directory (`$MAKEFUN_OUTPUT`, default `/output`).
It validates the line first: non-empty, a single line, at most 200
characters, and mentioning Bitcoin, AI and 2027 — then verifies the
written file matches the validated text byte for byte. The output is
fully deterministic.

## Run

```sh
MAKEFUN_OUTPUT=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
