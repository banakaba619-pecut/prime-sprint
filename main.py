#!/usr/bin/env python3
"""Prime Sprint: count primes <= N (Meissel-Lehmer prime counting).

Reads N from the single .in file in /input, writes pi(N) to
/output/<same id>.out. Standard library only; nothing is read from
stdin and nothing is printed. The answer is computed from N at run
time; no table of answers is stored.

Method: Meissel-Lehmer. pi(x) = phi(x, a) + (b+a-2)(b-a+1)/2
- sum pi(x/p_i) + double sum, with a = pi(x^1/4), b = pi(x^1/2),
c = pi(x^1/3). phi(x, s) counts integers <= x coprime to the first s
primes; phi(x, 6) is evaluated on the 30030-wheel, smaller s by the
plain recurrence, larger s with memoisation for small x. A sieve up
to sqrt(N) supplies the primes and the pi table for small arguments.
"""
import os
from math import isqrt


def prime_pi(n):
    """Number of primes <= n."""
    if n < 2:
        return 0
    sq = isqrt(n)

    # primes up to sqrt(n) and pi(i) for i <= sqrt(n), by sieve
    sieve = bytearray(b"\x01") * (sq + 1)
    sieve[0] = 0
    if sq >= 1:
        sieve[1] = 0
    for i in range(2, isqrt(sq) + 1):
        if sieve[i]:
            sieve[i * i:sq + 1:i] = b"\x00" * ((sq - i * i) // i + 1)
    primes = [i for i in range(2, sq + 1) if sieve[i]]
    pi_small = [0] * (sq + 1)
    c = 0
    for i in range(sq + 1):
        if sieve[i]:
            c += 1
        pi_small[i] = c

    # wheel for phi(x, 6): numbers <= i coprime to 2,3,5,7,11,13
    wheel = [0] * 30031
    cnt = 0
    for i in range(1, 30031):
        if i % 2 and i % 3 and i % 5 and i % 7 and i % 11 and i % 13:
            cnt += 1
        wheel[i] = cnt

    cache = {}

    def phi(x, s):
        if s == 0:
            return x
        if s == 6:
            return (x // 30030) * 5760 + wheel[x % 30030]
        if s < 6:
            p = primes[s - 1]
            return phi(x, s - 1) - phi(x // p, s - 1)
        if x < 100000:
            key = (x, s)
            v = cache.get(key)
            if v is not None:
                return v
            p = primes[s - 1]
            v = phi(x, s - 1) - phi(x // p, s - 1)
            cache[key] = v
            return v
        p = primes[s - 1]
        return phi(x, s - 1) - phi(x // p, s - 1)

    def pi(x):
        if x < len(pi_small):
            return pi_small[x]
        v = cache.get(("pi", x))
        if v is not None:
            return v
        a = pi(isqrt(isqrt(x)))
        b = pi(isqrt(x))
        cc = pi(round(x ** (1 / 3)))
        while (cc + 1) ** 3 <= x:
            cc += 1
        while cc ** 3 > x:
            cc -= 1
        total = phi(x, a) + (b + a - 2) * (b - a + 1) // 2
        for i in range(a, b):
            w = x // primes[i]
            total -= pi(w)
            if i < cc:
                bi = pi(isqrt(w))
                for j in range(i, bi):
                    total -= pi(w // primes[j]) - j
        cache[("pi", x)] = total
        return total

    return pi(n)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    names.sort()
    in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as fh:
        n = int(fh.read().strip())
    ans = prime_pi(n)
    stem = in_name[:-3]  # strip ".in"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(str(ans).encode("ascii"))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
