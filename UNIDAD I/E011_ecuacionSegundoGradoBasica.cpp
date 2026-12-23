// Programa: Ecuacion de Segundo Grado (version basica)
// Funcion : Solicita los coeficientes a, b y c de una ecuacion cuadratica, calcula el discriminante y muestra las raices reales (d > 0), raiz doble (d = 0) o complejas (d < 0).
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float var_a, var_b, var_c, var_d, var_x1, var_x2, var_pt_r, var_pt_i;

    cout << "Ingrese el valor de a: ";
    cin >> var_a;
    cout << "Ingrese el valor de b: ";
    cin >> var_b;
    cout << "Ingrese el valor de c: ";
    cin >> var_c;

    var_d = (var_b * var_b) - (4 * var_a * var_c);

    if (var_d > 0) {
        var_x1 = (-var_b + sqrt(var_d)) / (2 * var_a);
        var_x2 = (-var_b - sqrt(var_d)) / (2 * var_a);
        cout << "\nLas raices son reales y diferentes:" << endl;
        cout << "x1 = " << var_x1 << endl;
        cout << "x2 = " << var_x2 << endl;
    } else if (var_d == 0) {
        var_x1 = -var_b / (2 * var_a);
        cout << "\nLa raiz es real y doble (x1 = x2):" << endl;
        cout << "x1 = x2 = " << var_x1 << endl;
    } else {
        var_pt_r = -var_b / (2 * var_a);
        var_pt_i = sqrt(-var_d) / (2 * var_a);
        cout << "\nLas raices son complejas:" << endl;
        cout << "x1 = " << var_pt_r << " + " << var_pt_i << "i" << endl;
        cout << "x2 = " << var_pt_r << " - " << var_pt_i << "i" << endl;
    }

    return 0;
}
