// Programa: Area del Circulo
// Funcion : Solicita el radio de un circulo y calcula su area con la formula PI * radio^2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    const double const_pi = 3.14159265358979;
    double var_radio, var_area;

    cout << "Ingrese el radio del circulo: ";
    cin >> var_radio;

    var_area = const_pi * var_radio * var_radio;

    cout << "El area del circulo es: " << var_area << endl;

    return 0;
}
