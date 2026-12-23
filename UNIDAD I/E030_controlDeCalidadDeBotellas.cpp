// Programa: Control de Calidad de Botellas
// Funcion : Solicita el peso de 8 botellas, valida que sean mayores a 0 (saltando los invalidos con continue), calcula la suma, el promedio (dividiendo entre los validos), el peso maximo, el peso minimo y cuenta cuantas botellas tienen bajo peso (< 490 gramos) usando un bucle for con acumulador, contador y max/min.
#include <iostream>
using namespace std;

int main() {
    double const_max = 0, const_min = 999, var_suma = 0, var_prom = 0, var_p = 0;
    int const_bajop = 0, var_validos = 0;

    cout << "CONTROL DE CALIDAD EN PLANTA INDUSTRIAL" << endl;

    for (int i = 1; i <= 8; i++) {
        cout << "Ingrese el peso de la botella " << i << ": ";
        cin >> var_p;

        if (var_p <= 0) {
            cout << "El peso ingresado debe ser mayor a 0" << endl;
            continue;
        }

        var_suma = var_suma + var_p;
        var_validos++;

        if (var_p > const_max) const_max = var_p;
        if (var_p < const_min) const_min = var_p;
        if (var_p < 490) const_bajop += 1;
    }

    if (var_validos > 0) {
        var_prom = var_suma / var_validos;
    } else {
        var_prom = 0;
    }

    cout << "Suma total de pesos: " << var_suma << endl;
    cout << "Promedio de pesos: " << var_prom << endl;
    cout << "Peso minimo: " << const_min << endl;
    cout << "Peso maximo: " << const_max << endl;
    cout << "Total de botellas con bajo peso: " << const_bajop << endl;

    return 0;
}