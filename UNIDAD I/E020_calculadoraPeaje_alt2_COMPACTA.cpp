// Programa: Sistema de Cobro de Peaje (version compacta)
// Funcion : Calcula el cobro de peaje segun categoria del vehiculo (auto, autobus, camion), peso en toneladas y pase electronico de telepeaje, aplicando 15% de descuento con pase y multa por exceso de peso (camion >= 12 toneladas).
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int var_vehiculo, var_pase;
    float var_peso;
    double var_descuentop = 0.0;
    double var_multa = 0.0;
    double var_montoi;

    cout << "SISTEMA DE COBRO DE PEAJE" << endl;
    cout << "Ingrese la categoria del vehiculo " << endl;
    cout << "\n 1: Auto/Camioneta($3.00)" << endl;
    cout << "\n 2: Autobus($6.00)" << endl;
    cout << "\n 3: Camion de carga($10.00)" << endl;
    cin >> var_vehiculo;

    cout << "Ingrese el peso total del vehiculo en toneladas" << endl;
    cin >> var_peso;

    if (var_peso <= 0) {
        cout << "ERROR: El peso del vehiculo ingresado debe de ser mayor a cero ";
        return 1;
    }
    else {
        cout << "Cuenta con pase electronico (Telepeaje)? (1,si o 0,no)" << endl;
        cin >> var_pase;

        if (var_pase == 1) var_descuentop = 0.15;
        if (var_vehiculo == 3 && var_peso >= 12) var_multa = (var_peso - 12) * 2.5;

        switch (var_vehiculo) {
            case 1: var_montoi = 3; break;
            case 2: var_montoi = 6; break;
            case 3: var_montoi = 10; break;
            default: cout << "ERROR: Codigo del servicio no valido" << endl; return 1;
        }

        double var_descuentof = var_montoi * var_descuentop;
        double var_montof = var_montoi - var_descuentof + var_multa;

        cout << fixed << setprecision(2);
        cout << "\n Boleta de Peaje" << endl;
        cout << "Monto Original: " << var_montoi << endl;
        cout << "Descuento total: " << var_descuentof << endl;
        cout << "Multas por exceso de peso: " << var_multa << endl;
        cout << "Monto Final: " << var_montof << endl;
    }

    return 0;
}
