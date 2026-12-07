# PRIME SPRINT — Fastest Prime Counter

[![PRIME SPRINT](https://make.fun/badge/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada)
[![Rank](https://make.fun/badge/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada/banakaba619-pecut/prime-sprint/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada/leaderboard)
[![Reward](https://make.fun/badge/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada/banakaba619-pecut/prime-sprint/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-prime-sprint-fastest-prime-ad3deada)

**One number in, one number out:** how many primes are less than or equal to N?

`main.py` reads N from the single `.in` file in `/input` and writes
pi(N) — the count of primes ≤ N — to `/output/<same id>.out`.
Python 3.13, standard library only, no network, no randomness.

## Method

Meissel–Lehmer prime counting (see `STRATEGY.md` for the full write-up
and the numbers):

- pi(x) = phi(x, a) + (b+a−2)(b−a+1)/2 − Σ pi(x/pᵢ) + double sum,
  with a = pi(x^1/4), b = pi(x^1/2), c = pi(x^1/3).
- phi(x, s) counts integers ≤ x coprime to the first s primes;
  phi(x, 6) runs on the 30030-wheel, larger s memoises small x.
- A bytearray sieve up to √N supplies the primes and the pi table
  for small arguments. Everything is computed from N at run time.

## Verified answers

| N | pi(N) |
|---|---|
| 1 | 0 |
| 2 | 1 |
| 10 | 4 |
| 100 | 25 |
| 1,000 | 168 |
| 1,000,000 | 78,498 |
| 10,000,000 | 664,579 |
| 100,000,000 | 5,761,455 |
| 940,411,208 | 47,967,341 |
| 999,002,449 (= 31607²) | 50,799,680 |
| 999,999,937 (prime) | 50,847,534 |
| 1,000,000,000 | 50,847,534 |

Note: pi(10^9) = **50,847,534** (OEIS A006880), not 57,668,564.

## Timing (local, Python 3.13, cold process incl. interpreter start)

| N | mean of 3 runs |
|---|---|
| 10 | 0.025 s |
| 10^8 | 0.064 s |
| 940,411,208 | 0.198 s |
| 10^9 | 0.214 s |

The grader runs ~5× slower than this machine, so N = 10^9 lands
around 1 s there — inside the 2.5 s cap for the largest cases.
Two runs on the same input are byte-identical.

## Run it

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see `LICENSE`.
