#include <algorithm>
#include <vector>

using namespace std;

template <class T> class CoordinateCompression {
  public:
    explicit CoordinateCompression(vector<T> values) : coordinates(std::move(values)) {
        sort(coordinates.begin(), coordinates.end());
        coordinates.erase(unique(coordinates.begin(), coordinates.end()), coordinates.end());
    }
    int index(const T &value) const {
        return lower_bound(coordinates.begin(), coordinates.end(), value) - coordinates.begin();
    }
    const T &value(int index) const {
        return coordinates[index];
    }
    int size() const {
        return coordinates.size();
    }

  private:
    vector<T> coordinates;
};
