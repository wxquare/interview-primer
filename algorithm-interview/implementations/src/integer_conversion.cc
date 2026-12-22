#include <cctype>
#include <cstdint>
#include <limits>
#include <stdexcept>
#include <string>
#include <string_view>

using namespace std;

namespace integerConversion {
bool parse(string_view text, int &value) {
    size_t begin = 0;
    while (begin < text.size() && isspace(static_cast<unsigned char>(text[begin])))
        ++begin;
    size_t end = text.size();
    while (end > begin && isspace(static_cast<unsigned char>(text[end - 1])))
        --end;
    if (begin == end)
        return false;
    bool negative = false;
    if (text[begin] == '+' || text[begin] == '-') {
        negative = text[begin] == '-';
        if (++begin == end)
            return false;
    }
    const int64_t limit =
        negative ? -static_cast<int64_t>(numeric_limits<int>::min()) : numeric_limits<int>::max();
    int64_t magnitude = 0;
    for (size_t index = begin; index < end; ++index) {
        const char character = text[index];
        if (character < '0' || character > '9')
            return false;
        const int digit = character - '0';
        if (magnitude > (limit - digit) / 10)
            return false;
        magnitude = magnitude * 10 + digit;
    }
    value = static_cast<int>(negative ? -magnitude : magnitude);
    return true;
}

string format(int value, unsigned base) {
    if (base < 2 || base > 36)
        throw invalid_argument("base must be in [2, 36]");
    const bool negative = value < 0;
    uint64_t magnitude = negative ? static_cast<uint64_t>(-static_cast<int64_t>(value))
                                  : static_cast<uint64_t>(value);
    string result;
    do {
        const unsigned digit = static_cast<unsigned>(magnitude % base);
        result.push_back(static_cast<char>(digit < 10 ? '0' + digit : 'a' + digit - 10));
        magnitude /= base;
    } while (magnitude != 0);
    if (negative)
        result.push_back('-');
    return string(result.rbegin(), result.rend());
}
} // namespace integerConversion
