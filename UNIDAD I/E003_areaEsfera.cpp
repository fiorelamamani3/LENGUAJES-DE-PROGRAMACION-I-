// Programa: Area de una Esfera
// Funcion : Solicita el radio de una esfera y calcula su area superficial con la formula A = 4 * PI * r^2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    const double const_pi = 3.14159265358979;
    double var_radio, var_area;

    cout << "Ingrese el radio de la esfera: ";
    cin >> var_radio;

    var_area = 4 * const_pi * var_radio * var_radio;

    cout << "El area de la esfera es: " << var_area << endl;

    return 0;
}
