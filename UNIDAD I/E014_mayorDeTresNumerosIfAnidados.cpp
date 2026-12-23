// Programa: Mayor de Tres Numeros (version con if anidados y >=)
// Funcion : Solicita tres numeros y determina cual es el mayor usando if anidados con comparaciones >=, manejando correctamente los empates.
#include <iostream>
using namespace std;

int main() {
    int var_a, var_b, var_c;

    cout << "Ingrese el valor de A" << endl;
    cin >> var_a;
    cout << "Ingrese el valor de B" << endl;
    cin >> var_b;
    cout << "Ingrese el valor de C" << endl;
    cin >> var_c;

    if (var_a >= var_b) {
        if (var_a >= var_c) {
            cout << "El numero mayor es: " << var_a << endl;
        } else {
            cout << "El numero mayor es: " << var_c << endl;
        }
    }
    else if (var_b >= var_c) {
        cout << "El numero mayor es: " << var_b << endl;
    }
    else {
        cout << "El numero mayor es: " << var_c << endl;
    }

    return 0;
}
