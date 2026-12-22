#include <cstddef>
#include <cstdint>
#include <stdexcept>

using namespace std;

namespace cstringOps {
namespace {
void requirePointer(const void *pointer, size_t count) {
    if (pointer == nullptr && count != 0) {
        throw invalid_argument("null pointer with non-zero length");
    }
}
} // namespace

void *copy(void *destination, const void *source, size_t count) {
    requirePointer(destination, count);
    requirePointer(source, count);
    auto *output = static_cast<unsigned char *>(destination);
    const auto *input = static_cast<const unsigned char *>(source);
    for (size_t index = 0; index < count; ++index)
        output[index] = input[index];
    return destination;
}

void *move(void *destination, const void *source, size_t count) {
    requirePointer(destination, count);
    requirePointer(source, count);
    auto *output = static_cast<unsigned char *>(destination);
    const auto *input = static_cast<const unsigned char *>(source);
    const auto outputAddress = reinterpret_cast<uintptr_t>(output);
    const auto inputAddress = reinterpret_cast<uintptr_t>(input);
    if (outputAddress > inputAddress && outputAddress < inputAddress + count) {
        for (size_t index = count; index > 0; --index)
            output[index - 1] = input[index - 1];
    } else {
        copy(destination, source, count);
    }
    return destination;
}

void *fill(void *destination, unsigned char value, size_t count) {
    requirePointer(destination, count);
    auto *output = static_cast<unsigned char *>(destination);
    for (size_t index = 0; index < count; ++index)
        output[index] = value;
    return destination;
}

size_t length(const char *text) {
    if (text == nullptr)
        throw invalid_argument("text must not be null");
    size_t result = 0;
    while (text[result] != '\0')
        ++result;
    return result;
}

int compare(const char *lhs, const char *rhs) {
    if (lhs == nullptr || rhs == nullptr)
        throw invalid_argument("strings must not be null");
    while (*lhs != '\0' && *lhs == *rhs) {
        ++lhs;
        ++rhs;
    }
    return static_cast<unsigned char>(*lhs) - static_cast<unsigned char>(*rhs);
}

char *copyString(char *destination, const char *source) {
    copy(destination, source, length(source) + 1);
    return destination;
}

char *concatenate(char *destination, const char *source) {
    copy(destination + length(destination), source, length(source) + 1);
    return destination;
}
} // namespace cstringOps
