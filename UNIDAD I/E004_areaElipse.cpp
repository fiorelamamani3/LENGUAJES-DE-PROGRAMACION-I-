// Programa: Area de una Elipse
// Funcion : Solicita el semieje mayor y el semieje menor de una elipse y calcula su area con la formula A = PI * a * b, mostrando el resultado.
#include <iostream>
using namespace std;

int main() {
    const double const_pi = 3.14159265358979;
    double var_semieje_mayor, var_semieje_menor, var_area;

    cout << "Ingrese el semieje mayor: ";
    cin >> var_semieje_mayor;
    cout << "Ingrese el semieje menor: ";
    cin >> var_semieje_menor;

    var_area = const_pi * var_semieje_mayor * var_semieje_menor;

    cout << "El area de la elipse es: " << var_area << endl;

    return 0;
}
