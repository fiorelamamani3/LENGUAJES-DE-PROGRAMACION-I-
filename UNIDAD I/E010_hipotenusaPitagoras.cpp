// Programa: Teorema de Pitagoras
// Funcion : Solicita los dos catetos de un triangulo rectangulo y calcula la hipotenusa con la formula hip = sqrt(ca^2 + co^2), mostrando el resultado por pantalla.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    double var_ca, var_co, var_hip;

    cout << "Ingrese el cateto ca: ";
    cin >> var_ca;
    cout << "Ingrese el cateto co: ";
    cin >> var_co;

    var_hip = sqrt(var_ca * var_ca + var_co * var_co);

    cout << "La hipotenusa es: " << var_hip << endl;

    return 0;
}
