def sieve_of_eratosthenes(n):
    primes = [True]*(n+1)
    primes[0] = primes[1] = False
    for i in range(2, int(n**0.5)+1):
        if primes[i]:
            for j in range(i*i, n+1, i):
                primes[j] = False
    return [i for i, prime in enumerate(primes) if prime]

def fast_exponentiation(base, exp, mod=None):
    result = 1
    base %= mod if mod else base
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod if mod else (result * base)
        base = (base * base) % mod if mod else (base * base)
        exp >>= 1
    return result

def extended_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    gcd, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd, x, y

def mod_inverse(a, m):
    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        return None
    else:
        return x % m
