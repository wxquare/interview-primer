#include <cstring>
#include <iostream>
using namespace std;

class CString {
  private:
    char *data;

  public:
    CString(const char *ptr = nullptr) {
        if (ptr == nullptr)
            data = nullptr;
        data = new char[strlen(ptr) + 1];
        strcpy(data, ptr);
    }
    CString(const CString &a) {
        if (a.data == nullptr)
            this->data = nullptr;
        this->data = new char[strlen(a.data) + 1];
        strcpy(this->data, a.data);
    }

    CString(CString &&a) {
        this->data = a.data;
        a.data = nullptr;
    }

    ~CString() {
        if (this->data) {
            delete[] this->data;
        }
    }

    CString &operator=(const CString &a) {
        if (this == &a)
            return *this;

        if (this->data)
            delete[] this->data;
        this->data = new char[strlen(a.data) + 1];
        strcpy(this->data, a.data);
        return *this;
    }

    CString operator+=(const CString &a) {
        if (a.data == nullptr) {
            return *this;
        } else if (this->data == nullptr) {
            return a;
        } else {
            char *tmp = this->data;
            this->data = new char[strlen(this->data) + strlen(a.data) + 1];
            strcpy(this->data, tmp);
            strcat(this->data, a.data);
            delete[] tmp;
            return *this;
        }
    }

    friend CString operator+(const CString &a, const CString &b) {
        char *res = new char[strlen(a.data) + strlen(b.data) + 1];
        strcpy(res, a.data);
        strcat(res, b.data);
        CString cs(res);
        delete[] res;
        return cs;
    }

    friend ostream &operator<<(ostream &os, const CString &a) {
        os << a.data;
        return os;
    }
};

int main() {

    CString a("abc");
    CString b(a);
    a = b;
    a += b;
    CString c = a + b;
    cout << c << endl;
    cout << a << endl;

    return 0;
}