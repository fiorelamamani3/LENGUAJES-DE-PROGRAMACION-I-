// Programa: Area de un Triangulo
// Funcion : Solicita la base y la altura de un triangulo y calcula su area con la formula (base * altura) / 2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    float var_base, var_altura, var_area;

    cout << "Sistema de calculo de area de un triangulo" << endl;
    cout << "Ingrese la base: ";
    cin >> var_base;
    cout << "Ingrese la altura: ";
    cin >> var_altura;

    var_area = (var_base * var_altura) / 2;

    cout << "El area del triangulo es: " << var_area << endl;

    return 0;
}
