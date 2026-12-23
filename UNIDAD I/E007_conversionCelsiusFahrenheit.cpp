// Programa: Conversion Celsius a Fahrenheit
// Funcion : Solicita una temperatura en grados Celsius y la convierte a grados Fahrenheit con la formula F = (C * 1.8) + 32, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    float var_f, var_c;

    cout << "Sistema de conversion de grados Celsius a grados Fahrenheit" << endl;
    cout << "Ingrese grados Celsius: ";
    cin >> var_c;

    var_f = (var_c * 1.8) + 32;

    cout << "La conversion a grados Fahrenheit es: " << var_f;

    return 0;
}
