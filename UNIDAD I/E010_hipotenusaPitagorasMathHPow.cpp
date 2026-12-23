// Programa: Hipotenusa de un Triangulo (version con math.h y pow)
// Funcion : Solicita los dos catetos de un triangulo rectangulo y calcula la hipotenusa usando la libreria math.h y la funcion pow para elevar al cuadrado, aplicando el Teorema de Pitagoras.
#include <iostream>
#include <math.h>
using namespace std;

int main() {
    float var_a, var_b, var_h;

    cout << "Sistema de calculo de hipotenusa de un triangulo rectangulo!" << endl;
    cout << "Ingrese el valor del cateto a: ";
    cin >> var_a;
    cout << "Ingrese el valor del cateto b: ";
    cin >> var_b;

    var_h = sqrt(pow(var_a, 2) + pow(var_b, 2));

    cout << "La Hipotenusa es: " << var_h << endl;

    return 0;
}
