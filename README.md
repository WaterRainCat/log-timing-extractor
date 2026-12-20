# log-timing-extractor

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Sums every `took=<digits>ms` value in the input log file and writes the
total. Near misses (`took=12s`, `took=1.5ms`, `Took=5ms`, spaces or signs)
add nothing; leading zeros and 30-digit values are exact. Run:
`python3 main.py` (reads `MAKEFUN_INPUT_DIR`, writes
`MAKEFUN_OUTPUT_DIR`).
