#include <algorithm>
#include <functional>
#include <numeric>
#include <random>
#include <stdexcept>
#include <vector>

using namespace std;

namespace numberTheory {
bool isPrime(int value) {
    if (value < 2)
        return false;
    for (int divisor = 2; divisor <= value / divisor; ++divisor) {
        if (value % divisor == 0)
            return false;
    }
    return true;
}

vector<int> primesUpTo(int limit) {
    if (limit < 2)
        return {};
    vector<bool> prime(static_cast<size_t>(limit + 1), true);
    prime[0] = prime[1] = false;
    for (int value = 2; value <= limit / value; ++value) {
        if (!prime[static_cast<size_t>(value)])
            continue;
        for (int multiple = value * value; multiple <= limit; multiple += value) {
            prime[static_cast<size_t>(multiple)] = false;
        }
    }
    vector<int> result;
    for (int value = 2; value <= limit; ++value) {
        if (prime[static_cast<size_t>(value)])
            result.push_back(value);
    }
    return result;
}

vector<int> primeFactors(int value) {
    if (value == 0)
        throw invalid_argument("zero has no finite prime factorization");
    value = abs(value);
    vector<int> factors;
    for (int divisor = 2; divisor <= value / divisor; ++divisor) {
        while (value % divisor == 0) {
            factors.push_back(divisor);
            value /= divisor;
        }
    }
    if (value > 1)
        factors.push_back(value);
    return factors;
}

vector<int> commonPrimeFactors(const vector<int> &values) {
    if (values.empty())
        return {};
    int common = 0;
    for (int value : values)
        common = gcd(common, value);
    auto factors = primeFactors(common);
    factors.erase(unique(factors.begin(), factors.end()), factors.end());
    return factors;
}

int gcd(int first, int second) {
    return std::gcd(first, second);
}
int lcm(int first, int second) {
    return std::lcm(first, second);
}

struct ExtendedGcdResult {
    long long gcd;
    long long x;
    long long y;
};

ExtendedGcdResult extendedGcd(long long first, long long second) {
    if (second == 0) {
        const long long sign = first < 0 ? -1 : 1;
        return {first * sign, sign, 0};
    }
    const auto next = extendedGcd(second, first % second);
    return {next.gcd, next.y, next.x - (first / second) * next.y};
}

long long modPower(long long base, long long exponent, long long modulus) {
    if (modulus <= 1 || exponent < 0)
        throw invalid_argument("invalid modular power arguments");
    base %= modulus;
    if (base < 0)
        base += modulus;
    long long result = 1 % modulus;
    while (exponent > 0) {
        if ((exponent & 1) != 0)
            result = result * base % modulus;
        base = base * base % modulus;
        exponent >>= 1;
    }
    return result;
}

long long combinationMod(long long n, long long k, long long primeModulus) {
    if (k < 0 || k > n)
        return 0;
    if (k > n - k)
        k = n - k;
    long long numerator = 1, denominator = 1;
    for (long long index = 1; index <= k; ++index) {
        numerator = numerator * ((n - k + index) % primeModulus) % primeModulus;
        denominator = denominator * (index % primeModulus) % primeModulus;
    }
    return numerator * modPower(denominator, primeModulus - 2, primeModulus) % primeModulus;
}

int rand10(const function<int()> &rand7) {
    while (true) {
        const int value = (rand7() - 1) * 7 + (rand7() - 1);
        if (value >= 0 && value < 40)
            return value % 10 + 1;
    }
}

vector<int> reservoirSample(const vector<int> &values, size_t count, mt19937 &generator) {
    if (count > values.size())
        throw invalid_argument("sample is larger than input");
    vector<int> sample(values.begin(), values.begin() + static_cast<ptrdiff_t>(count));
    for (size_t index = count; index < values.size(); ++index) {
        uniform_int_distribution<size_t> distribution(0, index);
        const size_t position = distribution(generator);
        if (position < count)
            sample[position] = values[index];
    }
    return sample;
}

void shuffle(vector<int> &values, mt19937 &generator) {
    shuffle(values.begin(), values.end(), generator);
}
} // namespace numberTheory
