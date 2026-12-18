# Divisor Sum Sprint: Fastest Python

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) [![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/qsc985/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) [![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/qsc985/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

`main.py` (Python 3.13, standard library only) reads `N` followed by `N`
integers `X` (2 ≤ X ≤ 2^62 − 1) from the sole `/input/<id>.in` file and
writes σ(X), the sum of all positive divisors of each X, one per line to
`/output/<id>.out`. For local testing, `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` override those directories, and stdin/stdout are used
when no input file is present.

Method: trial division by the primes below 1000, a perfect-square shortcut
via `math.isqrt`, deterministic Miller–Rabin for n < 2^64 (the known
seven-base set), and Pollard's rho with Brent's cycle search, batched gcd,
and deterministic retries with a different polynomial/start when a cycle
closes without a factor. σ is then the exact product of
(p^(e+1) − 1)/(p − 1) over the prime factorisation, with repeated inputs
cached.
