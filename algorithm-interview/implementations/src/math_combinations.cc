#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <vector>

using namespace std;

namespace combinatorics {
using i64 = long long;

i64 choose(unsigned n, unsigned k) {
    if (k > n)
        return 0;
    if (k > n - k)
        k = n - k;
    i64 result = 1;
    for (unsigned index = 1; index <= k; ++index) {
        result = result * static_cast<i64>(n - k + index) / static_cast<i64>(index);
    }
    return result;
}

i64 modPower(i64 base, i64 exponent, i64 modulus) {
    if (modulus <= 1 || exponent < 0)
        throw invalid_argument("invalid modular power arguments");
    base %= modulus;
    i64 result = 1 % modulus;
    while (exponent > 0) {
        if ((exponent & 1) != 0)
            result = result * base % modulus;
        base = base * base % modulus;
        exponent >>= 1;
    }
    return result;
}

class ModCombinations {
  public:
    ModCombinations(size_t maximum, i64 modulus)
        : modulus(modulus), factorial(maximum + 1, 1), inverseFactorial(maximum + 1, 1) {
        if (modulus <= 1)
            throw invalid_argument("modulus must be greater than one");
        for (size_t value = 1; value <= maximum; ++value) {
            factorial[value] = factorial[value - 1] * static_cast<i64>(value) % modulus;
        }
        inverseFactorial[maximum] = modPower(factorial[maximum], modulus - 2, modulus);
        for (size_t value = maximum; value > 0; --value) {
            inverseFactorial[value - 1] =
                inverseFactorial[value] * static_cast<i64>(value) % modulus;
        }
    }

    i64 choose(size_t n, size_t k) const {
        if (k > n || n >= factorial.size())
            return 0;
        return factorial[n] * inverseFactorial[k] % modulus * inverseFactorial[n - k] % modulus;
    }

  private:
    i64 modulus;
    vector<i64> factorial;
    vector<i64> inverseFactorial;
};

namespace {
i64 chooseSmallMod(i64 n, i64 k, i64 prime) {
    if (k < 0 || k > n)
        return 0;
    if (k > n - k)
        k = n - k;
    i64 numerator = 1, denominator = 1;
    for (i64 index = 1; index <= k; ++index) {
        numerator = numerator * (n - k + index) % prime;
        denominator = denominator * index % prime;
    }
    return numerator * modPower(denominator, prime - 2, prime) % prime;
}
} // namespace

i64 lucas(i64 n, i64 k, i64 prime) {
    if (n < 0 || k < 0 || prime <= 1)
        throw invalid_argument("invalid Lucas arguments");
    i64 result = 1;
    while (n > 0 || k > 0) {
        const i64 digitN = n % prime;
        const i64 digitK = k % prime;
        if (digitK > digitN)
            return 0;
        result = result * chooseSmallMod(digitN, digitK, prime) % prime;
        n /= prime;
        k /= prime;
    }
    return result;
}
} // namespace combinatorics
