#include <algorithm>
#include <array>
#include <cstddef>
#include <cstdint>
#include <limits>
#include <vector>

using namespace std;

namespace sortingAlgorithms {
void bubbleSort(vector<int> &values) {
    for (size_t end = values.size(); end > 1; --end) {
        bool changed = false;
        for (size_t index = 1; index < end; ++index) {
            if (values[index] < values[index - 1]) {
                swap(values[index], values[index - 1]);
                changed = true;
            }
        }
        if (!changed)
            break;
    }
}

void insertionSort(vector<int> &values) {
    for (size_t index = 1; index < values.size(); ++index) {
        const int current = values[index];
        size_t position = index;
        while (position > 0 && current < values[position - 1]) {
            values[position] = values[position - 1];
            --position;
        }
        values[position] = current;
    }
}

void selectionSort(vector<int> &values) {
    for (size_t index = 0; index < values.size(); ++index) {
        iter_swap(values.begin() + static_cast<ptrdiff_t>(index),
                  min_element(values.begin() + static_cast<ptrdiff_t>(index), values.end()));
    }
}

void shellSort(vector<int> &values) {
    for (size_t gap = values.size() / 2; gap > 0; gap /= 2) {
        for (size_t index = gap; index < values.size(); ++index) {
            const int current = values[index];
            size_t position = index;
            while (position >= gap && current < values[position - gap]) {
                values[position] = values[position - gap];
                position -= gap;
            }
            values[position] = current;
        }
    }
}

namespace {
void quickSortRange(vector<int> &values, ptrdiff_t left, ptrdiff_t right) {
    if (left >= right)
        return;
    const int pivot = values[static_cast<size_t>(left + (right - left) / 2)];
    ptrdiff_t first = left, second = right;
    while (first <= second) {
        while (values[static_cast<size_t>(first)] < pivot)
            ++first;
        while (values[static_cast<size_t>(second)] > pivot)
            --second;
        if (first <= second) {
            swap(values[static_cast<size_t>(first)], values[static_cast<size_t>(second)]);
            ++first;
            --second;
        }
    }
    if (left < second)
        quickSortRange(values, left, second);
    if (first < right)
        quickSortRange(values, first, right);
}

void mergeSortRange(vector<int> &values, vector<int> &temporary, size_t left, size_t right) {
    if (right - left < 2)
        return;
    const size_t middle = left + (right - left) / 2;
    mergeSortRange(values, temporary, left, middle);
    mergeSortRange(values, temporary, middle, right);
    merge(values.begin() + static_cast<ptrdiff_t>(left),
          values.begin() + static_cast<ptrdiff_t>(middle),
          values.begin() + static_cast<ptrdiff_t>(middle),
          values.begin() + static_cast<ptrdiff_t>(right),
          temporary.begin() + static_cast<ptrdiff_t>(left));
    copy(temporary.begin() + static_cast<ptrdiff_t>(left),
         temporary.begin() + static_cast<ptrdiff_t>(right),
         values.begin() + static_cast<ptrdiff_t>(left));
}
} // namespace

void quickSort(vector<int> &values) {
    if (!values.empty())
        quickSortRange(values, 0, static_cast<ptrdiff_t>(values.size() - 1));
}
void mergeSort(vector<int> &values) {
    vector<int> temporary(values.size());
    mergeSortRange(values, temporary, 0, values.size());
}

void countingSort(vector<int> &values) {
    if (values.empty())
        return;
    const auto [minimum, maximum] = minmax_element(values.begin(), values.end());
    const int minimumValue = *minimum;
    const int maximumValue = *maximum;
    const long long range = static_cast<long long>(maximumValue) - minimumValue + 1;
    if (range > 1'000'000) {
        sort(values.begin(), values.end());
        return;
    }
    vector<size_t> counts(static_cast<size_t>(range));
    for (int value : values)
        ++counts[static_cast<size_t>(value - minimumValue)];
    size_t output = 0;
    for (size_t offset = 0; offset < counts.size(); ++offset) {
        while (counts[offset] > 0) {
            values[output++] = minimumValue + static_cast<int>(offset);
            --counts[offset];
        }
    }
}

void radixSort(vector<int> &values) {
    vector<int> temporary(values.size());
    for (unsigned shift = 0; shift < numeric_limits<uint32_t>::digits; shift += 8) {
        array<size_t, 256> counts{};
        for (int value : values) {
            const auto key = static_cast<uint32_t>(value) ^ 0x80000000U;
            ++counts[(key >> shift) & 0xffU];
        }
        array<size_t, 256> positions{};
        for (size_t index = 1; index < positions.size(); ++index) {
            positions[index] = positions[index - 1] + counts[index - 1];
        }
        for (int value : values) {
            const auto key = static_cast<uint32_t>(value) ^ 0x80000000U;
            temporary[positions[(key >> shift) & 0xffU]++] = value;
        }
        values.swap(temporary);
    }
}

void bucketSort(vector<int> &values) {
    if (values.size() < 2)
        return;
    const auto [minimum, maximum] = minmax_element(values.begin(), values.end());
    const size_t bucket_count = values.size();
    const long long range = static_cast<long long>(*maximum) - *minimum + 1;
    vector<vector<int>> buckets(bucket_count);
    for (int value : values) {
        const auto scaled = static_cast<long long>(value) - *minimum;
        size_t index = static_cast<size_t>(scaled * static_cast<long long>(bucket_count) / range);
        if (index == bucket_count)
            --index;
        buckets[index].push_back(value);
    }
    size_t output = 0;
    for (auto &bucket : buckets) {
        sort(bucket.begin(), bucket.end());
        for (int value : bucket)
            values[output++] = value;
    }
}

void heapSort(vector<int> &values) {
    make_heap(values.begin(), values.end());
    sort_heap(values.begin(), values.end());
}
} // namespace sortingAlgorithms
