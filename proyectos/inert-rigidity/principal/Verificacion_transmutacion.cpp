#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;

u64 mod_mul(u64 a, u64 b, u64 mod) {
    return static_cast<u64>((static_cast<u128>(a) * b) % mod);
}

u64 mod_pow(u64 base, u64 exp, u64 mod) {
    u64 result = 1;
    while (exp > 0) {
        if (exp & 1U) result = mod_mul(result, base, mod);
        base = mod_mul(base, base, mod);
        exp >>= 1U;
    }
    return result;
}

bool is_prime_u64(u64 n) {
    if (n < 2) return false;
    for (u64 p : {2ULL, 3ULL, 5ULL, 7ULL, 11ULL, 13ULL, 17ULL,
                  19ULL, 23ULL, 29ULL, 31ULL, 37ULL}) {
        if (n % p == 0) return n == p;
    }

    u64 d = n - 1;
    int s = 0;
    while ((d & 1U) == 0) {
        d >>= 1U;
        ++s;
    }

    // Deterministic for every unsigned 64-bit integer.
    constexpr u64 witnesses[] = {
        2ULL, 325ULL, 9375ULL, 28178ULL,
        450775ULL, 9780504ULL, 1795265022ULL
    };

    for (u64 a : witnesses) {
        if (a % n == 0) continue;
        u64 x = mod_pow(a % n, d, n);
        if (x == 1 || x == n - 1) continue;

        bool composite = true;
        for (int r = 1; r < s; ++r) {
            x = mod_mul(x, x, n);
            if (x == n - 1) {
                composite = false;
                break;
            }
        }
        if (composite) return false;
    }
    return true;
}

std::vector<bool> prime_sieve(std::uint32_t n) {
    std::vector<bool> prime(n + 1, true);
    prime[0] = prime[1] = false;
    for (std::uint32_t p = 2; static_cast<u64>(p) * p <= n; ++p) {
        if (!prime[p]) continue;
        for (std::uint32_t m = p * p; m <= n; m += p) prime[m] = false;
    }
    return prime;
}

int main() {
    constexpr std::uint32_t N = 20'000'000;
    const std::vector<std::uint32_t> checkpoints = {
        1'000, 10'000, 100'000, 1'000'000,
        5'000'000, 10'000'000, 20'000'000
    };

    auto prime = prime_sieve(N);
    std::vector<std::uint8_t> inert(N + 1, 1);
    inert[0] = 0;
    for (std::uint32_t n = 2; n <= N; n += 2) inert[n] = 0;

    // Remove every integer divisible by a split prime p = 1 (mod 4).
    for (std::uint32_t p = 5; p <= N; ++p) {
        if (!prime[p] || p % 4 != 1) continue;
        for (std::uint32_t m = p; m <= N; m += p) inert[m] = 0;
    }

    u64 count_inert = 0;
    u64 count_prime_output = 0;
    std::size_t next = 0;

    for (std::uint32_t n = 1; n <= N; ++n) {
        if ((n & 1U) && inert[n]) {
            ++count_inert;
            const u64 nn = n;
            const u64 T = (nn * nn + 1) / 2;
            if (is_prime_u64(T)) ++count_prime_output;
        }

        if (next < checkpoints.size() && n == checkpoints[next]) {
            std::cout << checkpoints[next] << ' '
                      << count_inert << ' '
                      << count_prime_output << '\n';
            ++next;
        }
    }
    return 0;
}
