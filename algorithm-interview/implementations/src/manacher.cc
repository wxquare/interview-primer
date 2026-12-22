#include <algorithm>
#include <string>
#include <vector>

using namespace std;

string longestPalindromicSubstring(const string &s) {
    string transformed = "^";
    for (char c : s)
        transformed += '#', transformed += c;
    transformed += "#$";
    vector<int> radius(transformed.size());
    int center = 0, right = 0, bestCenter = 0, bestRadius = 0;
    for (int i = 1; i + 1 < (int)transformed.size(); ++i) {
        if (i < right)
            radius[i] = min(right - i, radius[2 * center - i]);
        while (transformed[i + radius[i] + 1] == transformed[i - radius[i] - 1])
            ++radius[i];
        if (i + radius[i] > right)
            center = i, right = i + radius[i];
        if (radius[i] > bestRadius)
            bestRadius = radius[i], bestCenter = i;
    }
    return s.substr((bestCenter - bestRadius) / 2, bestRadius);
}
