// Programa: Ecuacion de Segundo Grado (version completa)
// Funcion : Resuelve una ecuacion cuadratica ax^2 + bx + c = 0, cubriendo todos los casos: a=0 (lineal, infinitas o sin solucion), discriminante > 0 (raices reales distintas), = 0 (raiz doble) y < 0 (raices complejas conjugadas con complex<double>).
#include <iostream>
#include <complex>
#include <cmath>
using namespace std;

int main() {
    double var_a, var_b, var_c;

    cout << "=== Resolucion de ecuaciones de segundo grado (ax^2 + bx + c = 0) ===\n";
    cout << "Ingrese el coeficiente a: ";
    cin >> var_a;
    cout << "Ingrese el coeficiente b: ";
    cin >> var_b;
    cout << "Ingrese el coeficiente c: ";
    cin >> var_c;

    if (var_a == 0) {
        if (var_b == 0) {
            if (var_c == 0)
                cout << "\nCualquier valor de x es solucion (0 = 0).\n";
            else
                cout << "\nNo tiene solucion (ecuacion inconsistente).\n";
        } else {
            double var_x = -var_c / var_b;
            cout << "\nEs una ecuacion lineal. Solucion: x = " << var_x << "\n";
        }
        return 0;
    }

    double var_discriminante = var_b * var_b - 4 * var_a * var_c;

    cout << "\nDiscriminante: " << var_discriminante << "\n";

    if (var_discriminante > 0) {
        double var_x1 = (-var_b + sqrt(var_discriminante)) / (2 * var_a);
        double var_x2 = (-var_b - sqrt(var_discriminante)) / (2 * var_a);
        cout << "Raices reales y distintas:\n";
        cout << "x1 = " << var_x1 << "\n";
        cout << "x2 = " << var_x2 << "\n";
    } else if (var_discriminante == 0) {
        double var_x = -var_b / (2 * var_a);
        cout << "Raiz real doble:\n";
        cout << "x = " << var_x << "\n";
    } else {
        complex<double> var_x1((-var_b) / (2 * var_a),  sqrt(-var_discriminante) / (2 * var_a));
        complex<double> var_x2((-var_b) / (2 * var_a), -sqrt(-var_discriminante) / (2 * var_a));
        cout << "Raices complejas conjugadas:\n";
        cout << "x1 = " << var_x1.real() << " + " << var_x1.imag() << "i\n";
        cout << "x2 = " << var_x2.real() << " - " << abs(var_x2.imag()) << "i\n";
    }

    return 0;
}
