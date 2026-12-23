#include <iostream>
using namespace std;
void Fibonacci(int var_n);

int main() {
    int var_n;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> var_n;

    if (var_n > 0) {
        Fibonacci(var_n);
    } else {
        cout << "Por favor, ingrese un numero mayor a 0." << endl;
    }

    return 0;
}

void Fibonacci(int var_n) {
    int var_a = 0, var_b = 1, var_c;
    int i = 1;

    do {
        if (i == 1) {
            cout << var_a << " ";
        } else if (i == 2) {
            cout << var_b << " ";
        } else {
            var_c = var_a + var_b;
            var_a = var_b;
            var_b = var_c;
            cout << var_c << " ";
        }
        i++;
    } while (i <= var_n);

    cout << endl;
}