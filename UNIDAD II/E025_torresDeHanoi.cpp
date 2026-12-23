
#include <iostream>
using namespace std;

void Hanoi(int var_n, char var_a, char var_b, char var_c) {
    if (var_n == 1) {
        cout << "Mover disco 1 de " << var_a
             << " hacia " << var_c << endl;
    }
    else {
        Hanoi(var_n - 1, var_a, var_c, var_b);

        cout << "Mover disco " << var_n << " de "
             << var_a << " hacia " << var_c << endl;

        Hanoi(var_n - 1, var_b, var_a, var_c);
    }
}

int main() {
    int var_n;

    cout << "TORRES DE HANOI" << endl;
    cout << "Ingrese el numero de discos: ";
    cin >> var_n;

    Hanoi(var_n, 'A', 'B', 'C');

    cout << "Total de movimientos: "
         << (1 << var_n) - 1 << endl;

    return 0;
}
