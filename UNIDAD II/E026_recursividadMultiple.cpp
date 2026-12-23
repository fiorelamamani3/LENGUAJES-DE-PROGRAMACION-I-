#include <iostream>

using namespace std;

long long esc(int var_n) {
    if (var_n == 1) {
        return 1;
    }
    if (var_n == 2) {
        return 2;
    }
    return esc(var_n - 1) + esc(var_n - 2);
}

int main() {
    int var_n;
    cout << "Ingresa el valor de n: ";
    cin >> var_n;

    if (var_n <= 0) {
        cout << "Por favor, ingresa un numero entero positivo." << endl;
        return 1;
    }

    cout << "Resultado: " << esc(var_n) << endl;
    return 0;
}