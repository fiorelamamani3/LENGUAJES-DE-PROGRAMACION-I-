// Programa: Mayor de Tres Numeros (version con operadores logicos)
// Funcion : Solicita tres numeros y determina cual es el mayor usando operadores logicos (&&) en una estructura if/else if/else.
#include <iostream>
using namespace std;

int main() {
    int var_a, var_b, var_c;

    cout << "Ingrese el valor de A: ";
    cin >> var_a;
    cout << "Ingrese el valor de B: ";
    cin >> var_b;
    cout << "Ingrese el valor de C: ";
    cin >> var_c;

    if (var_a >= var_b && var_a >= var_c)
        cout << "El numero mayor es: " << var_a << endl;
    else if (var_b >= var_a && var_b >= var_c)
        cout << "El numero mayor es: " << var_b << endl;
    else
        cout << "El numero mayor es: " << var_c << endl;

    return 0;
}
