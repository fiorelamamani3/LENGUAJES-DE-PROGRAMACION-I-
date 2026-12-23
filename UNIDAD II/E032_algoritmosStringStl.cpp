#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    string var_s = "banana";

    cout << count(var_s.begin(), var_s.end(), 'a') << endl;
    // 3

    reverse(var_s.begin(), var_s.end());
    cout << var_s << endl;
    // "ananab"

    transform(var_s.begin(), var_s.end(), var_s.begin(), ::toupper);
    cout << var_s << endl;
    // "ANANAB"

    sort(var_s.begin(), var_s.end());
    cout << var_s << endl;
    // "AAABNN"

    return 0;
}
