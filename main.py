import os
import sys
from math import gcd, isqrt

# Small primes below 1000 (sieve at import; trivial cost).
_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL_PRIMES = tuple(i for i in range(1000) if _sieve[i])
del _sieve, _i

# Deterministic Miller-Rabin bases for n < 2**64.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n (deterministic retries)."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    y0 = 2
    while True:
        y = y0
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    diff = x - y
                    if diff < 0:
                        diff = -diff
                    q = q * diff % n
                g = gcd(q, n)
                k += 128
            r <<= 1
            if r > 1 << 24:  # cycle closed without a factor; retry anew
                g = n
                break
        if g == n:
            # Backtrack through the last batch one step at a time.
            g = 1
            steps = 0
            while g == 1 and steps <= 128:
                ys = (ys * ys + c) % n
                diff = x - ys
                if diff < 0:
                    diff = -diff
                g = gcd(diff, n)
                steps += 1
        if 1 < g < n:
            return g
        # Failed (g == n): try another polynomial / start.
        c += 1
        y0 += 1


def sigma(x):
    n = x
    fac = {}
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            fac[p] = e
            if n == 1:
                break
    if n > 1:
        stack = [n]
        while stack:
            m = stack.pop()
            if m == 1:
                continue
            r = isqrt(m)
            if r * r == m:
                stack.append(r)
                stack.append(r)
                continue
            if is_prime(m):
                fac[m] = fac.get(m, 0) + 1
                continue
            d = pollard_brent(m)
            stack.append(d)
            stack.append(m // d)
    result = 1
    for p, e in fac.items():
        if e == 1:
            result *= p + 1
        else:
            result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in os.listdir(in_dir):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        data = sys.stdin.buffer.read()
    else:
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    count = nums[0]
    values = nums[1 : 1 + count]
    cache = {}
    out = []
    for x in values:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(str(v))
    text = "\n".join(out) + "\n"
    if name is None:
        sys.stdout.write(text)
    else:
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()
