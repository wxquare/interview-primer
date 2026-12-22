#include <algorithm>
#include <array>
#include <cstdint>

using namespace std;

class LinearBasis {
  public:
    bool insert(uint64_t value) {
        for (int bit = 63; bit >= 0; --bit)
            if ((value >> bit) & 1) {
                if (!basis[bit]) {
                    basis[bit] = value;
                    return true;
                }
                value ^= basis[bit];
            }
        return false;
    }
    uint64_t maxXor(uint64_t seed = 0) const {
        for (int bit = 63; bit >= 0; --bit)
            seed = max(seed, seed ^ basis[bit]);
        return seed;
    }
    bool representable(uint64_t value) const {
        for (int bit = 63; bit >= 0; --bit)
            if ((value >> bit) & 1) {
                if (!basis[bit])
                    return false;
                value ^= basis[bit];
            }
        return true;
    }

  private:
    array<uint64_t, 64> basis{};
};
