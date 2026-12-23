// Programa: Conversion de Segundos a Horas, Minutos y Segundos
// Funcion : Solicita una cantidad de segundos y los convierte a horas, minutos y segundos restantes, mostrando el resultado desglosado.
#include <iostream>
using namespace std;

int main() {
    int var_segundos_totales, var_horas, var_minutos, var_segundos;

    cout << "Ingrese la cantidad de segundos: ";
    cin >> var_segundos_totales;

    var_horas = var_segundos_totales / 3600;
    var_minutos = (var_segundos_totales % 3600) / 60;
    var_segundos = var_segundos_totales % 60;

    cout << "Equivale a: " << var_horas << " horas, "
         << var_minutos << " minutos y "
         << var_segundos << " segundos" << endl;

    return 0;
}
