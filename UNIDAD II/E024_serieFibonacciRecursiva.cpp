#include<iostream>
using namespace std;

int fibo(int var_n) {
    if (var_n <= 1) return var_n;
    return fibo(var_n - 1) + fibo(var_n - 2);
}

void imp(int var_n, int i = 0) {
    if (i > var_n) return;
    cout << fibo(i) << " ";
    imp(var_n, i + 1);
}
 
int main() {
    int var_numero = 10;
    imp(var_numero);
    return 0;
}