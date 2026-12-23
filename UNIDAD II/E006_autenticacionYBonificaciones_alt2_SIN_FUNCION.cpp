// [CORREGIDO] variable 'porcentaje' no existe, se usa 'pct' (no compilaba)
#include <iostream>
#include <iomanip>

using namespace std;

int main() {
    float var_sueldo_base, var_bono, var_sueldo_neto, var_pct = 0.0;
    int var_antiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> var_sueldo_base;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> var_antiguedad;

    if (var_antiguedad >= 10) 
        var_pct = 0.15;
    else if (var_antiguedad >= 5)  
        var_pct = 0.10;
    else if (var_antiguedad >= 1) 
        var_pct = 0.05;
    else 
        var_pct = 0.0;

    var_bono = var_sueldo_base * var_pct;
    var_sueldo_neto = var_sueldo_base + var_bono;
    
    cout << fixed << setprecision(2);
    cout << endl;
    cout << "Sueldo base: S/ " << var_sueldo_base << endl;
    cout << "Bono asignado (" << (var_pct * 100) << "%): S/ " << var_bono << endl;
    cout << "Sueldo neto a cobrar: S/ " << var_sueldo_neto << endl;

    return 0;
}