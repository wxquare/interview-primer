#include <array>
#include <cctype>
#include <functional>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;

namespace digitDp {
constexpr int kMod = 1'000'000'007;

namespace {
string normalize(string value) {
    if (value.empty())
        throw invalid_argument("bound must not be empty");
    for (char digit : value) {
        if (!isdigit(static_cast<unsigned char>(digit))) {
            throw invalid_argument("bound must contain decimal digits only");
        }
    }
    const size_t first = value.find_first_not_of('0');
    return first == string::npos ? "0" : value.substr(first);
}

bool lessThan(const string &lhs, const string &rhs) {
    return lhs.size() != rhs.size() ? lhs.size() < rhs.size() : lhs < rhs;
}

string subtractOne(string value) {
    if (value == "0")
        return {};
    size_t index = value.size();
    while (index > 0 && value[index - 1] == '0') {
        value[index - 1] = '9';
        --index;
    }
    --value[index - 1];
    return normalize(value);
}

int countUpTo(const string &bound) {
    if (bound.empty())
        return 0;
    const size_t length = bound.size();
    using MemoEntry = array<array<int, 2>, 11>;
    vector<MemoEntry> memo(length);
    for (auto &entry : memo) {
        for (auto &previous : entry)
            previous.fill(-1);
    }
    function<int(size_t, int, bool, bool)> search = [&](size_t position, int previous, bool started,
                                                        bool tight) -> int {
        if (position == length)
            return 1;
        int &cached = memo[position][static_cast<size_t>(previous)][started ? 1U : 0U];
        if (!tight && cached != -1)
            return cached;
        const int upper = tight ? bound[position] - '0' : 9;
        long long result = 0;
        for (int digit = 0; digit <= upper; ++digit) {
            const bool nextTight = tight && digit == upper;
            if (!started && digit == 0) {
                result += search(position + 1, 10, false, nextTight);
            } else if (!started || digit == previous - 1 || digit == previous + 1) {
                result += search(position + 1, digit, true, nextTight);
            }
            result %= kMod;
        }
        if (!tight)
            cached = static_cast<int>(result);
        return static_cast<int>(result);
    };
    return search(0, 10, false, true);
}
} // namespace

int countSteppingNumbers(string low, string high) {
    low = normalize(std::move(low));
    high = normalize(std::move(high));
    if (lessThan(high, low))
        throw invalid_argument("low must not exceed high");
    const int result = countUpTo(high) - countUpTo(subtractOne(low));
    return (result + kMod) % kMod;
}
} // namespace digitDp
