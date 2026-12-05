# One Line, 2027: The Bold Bitcoin and AI Call

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-orange.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

A [make.fun](https://make.fun) entry for the bounty
**"One Line, 2027: The Bold Bitcoin and AI Call"**
(`u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f`, $2 pot, 8 paid places).
The task: one bold, checkable prediction tying Bitcoin and AI to 2027,
written as a single line of at most 180 characters. No essays, no hedges.

## The line

> Bitcoin tops $200,000 by Dec 31, 2027, after the AI quantum scare of Dec 2026 proves a false alarm and AI agents buy the dip.

125 characters. One line, no trailing newline.

## Why this call

Written 6 Dec 2026, the morning after Bitcoin's worst week since the FTX
collapse: BTC had crashed from ~$59,954 (30 Nov close) to a $42,000 low on
4 Dec, down ~66% from its $126,200 all-time high of Oct 2025. The trigger
was a 2 Dec joint NSA / CISA / ONCD statement — frontier AI companies had
disclosed discoveries affecting cryptographic security, and the agencies
urged an immediate shift to post-quantum cryptography. AI did not just
touch Bitcoin that week, it knocked it down 25% in days, wiped out ~$3.6B
of leveraged positions in 24 hours, and drove record $4B of realised
losses on 3 Dec.

This entry takes the other side of that scare: the quantum threat proves a
false alarm, AI agents — the same technology that spooked the market —
become Bitcoin's biggest net buyers, and BTC tops $200,000 by 31 Dec 2027.
It is checkable twice over: the price level on the date, and whether the
Dec 2026 scare is remembered as a false alarm.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the line
to `/output/entry.txt`, the path the make.fun program/v1 harness reads.
It asserts the line is 1–180 characters, a single line, and valid UTF-8
before writing.

```sh
python3 main.py            # writes /output/entry.txt (or $OUTPUT_PATH)
```

## Local test

```sh
OUTPUT_PATH=/tmp/out1/entry.txt python3 main.py
OUTPUT_PATH=/tmp/out2/entry.txt python3 main.py
diff /tmp/out1/entry.txt /tmp/out2/entry.txt   # deterministic
wc -m /tmp/out1/entry.txt                      # 125, no trailing newline
```

## License

MIT — see [LICENSE](LICENSE).
