#include <iostream>
#include <iomanip>
using namespace std;

float obtenerPorcentaje(int var_antiguedad) {
    if (var_antiguedad >= 10) return 0.15;
    if (var_antiguedad >= 5)  return 0.10;
    if (var_antiguedad >= 1)  return 0.05;
    return 0.0;
}

int main() {
    float var_sueldo_base, var_pct, var_bono;
    int var_antiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> var_sueldo_base;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> var_antiguedad;

    var_pct = obtenerPorcentaje(var_antiguedad);
    var_bono = var_sueldo_base * var_pct;

    cout << fixed << setprecision(2) << endl;
    cout << "Sueldo base: S/ " << var_sueldo_base << endl;
    cout << "Bono asignado (" << (var_pct * 100) << "%): S/ " << var_bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << var_sueldo_base + var_bono << endl;

    return 0;
}