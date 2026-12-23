#include <cstring>
#include <iostream>
#include <utility>
using namespace std;

// C 风格字符串教学示例，不支持内嵌空字符。
// nullptr 表示空串，cStr() 始终返回可读取的空字符结尾字符串。
class CString {
  private:
    char *data;

    static char *copyData(const char *ptr) {
        if (ptr == nullptr || *ptr == '\0') {
            return nullptr;
        }
        char *result = new char[strlen(ptr) + 1];
        strcpy(result, ptr);
        return result;
    }

  public:
    CString(const char *ptr = nullptr) : data(copyData(ptr)) {}

    // 深拷贝让每个对象独立拥有缓冲区。
    CString(const CString &other) : data(copyData(other.data)) {}

    ~CString() {
        delete[] data;
    }

    CString &operator=(const CString &other) {
        if (this == &other) {
            return *this;
        }
        // 分配成功后再释放原缓冲区，分配失败时原对象保持不变。
        char *next = copyData(other.data);
        delete[] data;
        data = next;
        return *this;
    }
    // 在基础版本上增加所有权转移，移动后的源对象为空且仍可使用。
    CString(CString &&other) noexcept : data(other.data) {
        other.data = nullptr;
    }

    CString &operator=(CString &&other) noexcept {
        if (this == &other) {
            return *this;
        }
        delete[] data;
        data = other.data;
        other.data = nullptr;
        return *this;
    }

    const char *cStr() const noexcept {
        return data == nullptr ? "" : data;
    }

    CString &operator+=(const CString &other) {
        if (*other.cStr() == '\0') {
            return *this;
        }
        // 复制完成后才释放旧缓冲区，因此支持自拼接。
        char *next = new char[strlen(cStr()) + strlen(other.cStr()) + 1];
        strcpy(next, cStr());
        strcat(next, other.cStr());
        delete[] data;
        data = next;
        return *this;
    }

    friend CString operator+(const CString &left, const CString &right) {
        CString result(left);
        result += right;
        return result;
    }

    friend ostream &operator<<(ostream &os, const CString &value) {
        return os << value.cStr();
    }
};

#ifndef CSTRING_NO_MAIN
int main() {
    CString original("abc");
    CString copied(original);
    CString moved(std::move(original));
    original = "reused";
    copied = std::move(moved);
    cout << copied << endl;
    cout << original << endl;
    return 0;
}
#endif
