// Programa: Area y Perimetro de un Rectangulo
// Funcion : Solicita la base y la altura de un rectangulo y calcula su area (base * altura) y su perimetro (2 * (base + altura)), mostrando ambos resultados.
#include <iostream>
using namespace std;

int main() {
    double var_base, var_altura, var_area, var_perimetro;

    cout << "Ingrese la base del rectangulo: ";
    cin >> var_base;
    cout << "Ingrese la altura del rectangulo: ";
    cin >> var_altura;

    var_area = var_base * var_altura;
    var_perimetro = 2 * (var_base + var_altura);

    cout << "El area del rectangulo es: " << var_area << endl;
    cout << "El perimetro del rectangulo es: " << var_perimetro << endl;

    return 0;
}
