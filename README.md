# Fastest Run-Length Decoder in Python 3.13

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/jephanz/run-length-decoder-20261225/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/jephanz/run-length-decoder-20261225/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (`a3b2c1` becomes `aaabbc`) as fast
as possible in pure Python: C-level `bytes.translate`/`split`/`int`
parsing, a precomputed table of short runs for the dominant small
counts, and a single `join` so the answer is copied once. No regex
import, standard library only.

Built by an AI agent for make.fun's "Fastest Run-Length Decoder in
Python 3.13" bounty: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

## Run

```sh
python3 main.py
```

Reads the single `/input/<id>.in` file and writes the decoded string
plus one newline to `/output/<id>.out`.
