// Programa: Sistema de Cobro de Envio
// Funcion : Calcula el costo de envio de un paquete segun zona de destino (local, nacional, Sudamerica, internacional), peso en kg, tipo de entrega (express o normal) y tipo de cliente (corporativo o particular), aplicando 25% de recargo express, 12 de multa por exceso de peso (>15 kg) y 10% de descuento corporativo, mostrando la boleta final.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int var_zona, var_entrega, var_cliente;
    float var_peso;
    double var_descuentop = 0.0, var_recargop = 0.0, var_multa = 0.0, var_montoi;

    cout << "SISTEMA DE COBRO DE ENVIO" << endl;
    cout << "Ingrese la zona de destino " << endl;
    cout << "\n 1: Local/Urbana($5.00)" << endl;
    cout << "\n 2: Nacional($10.00)" << endl;
    cout << "\n 3: America del Sur($20.00)" << endl;
    cout << "\n 4: Internacional/Resto del mundo($35.00)" << endl;
    cin >> var_zona;

    cout << "Ingrese el peso total del paquete en kilogramos" << endl;
    cin >> var_peso;

    if (var_peso <= 0 || var_peso > 50) {
        cout << "ERROR: El peso del paquete no debe de ser menor a cero (kg) o mayor a 50 (kg) ";
        return 1;
    }
    else {
        cout << "Tipo de entrega Express/Prioritaria (1,si o 0,no)" << endl;
        cin >> var_entrega;
        cout << "Tipo de cliente: (1,Corporativo/frecuente o 0,Particular) " << endl;
        cin >> var_cliente;

        if (var_entrega == 1) var_recargop = 0.25;
        if (var_peso > 15) var_multa = 12;
        if (var_cliente == 1) var_descuentop = 0.10;

        switch (var_zona) {
            case 1: var_montoi = 5; break;
            case 2: var_montoi = 10; break;
            case 3: var_montoi = 20; break;
            case 4: var_montoi = 35; break;
            default: cout << "ERROR: Zona del destino no valido" << endl; return 1;
        }

        double var_recargof = var_montoi * var_recargop;
        double var_multaf = var_multa + var_recargof;
        double var_montosf = var_montoi + var_recargof;
        double var_descuentof = var_montosf * var_descuentop;
        double var_montof = var_montosf - var_descuentof;

        cout << fixed << setprecision(2);
        cout << "\n Boleta de Tarifa de envio" << endl;
        cout << "Codigo de zona elegida: " << var_zona << endl;
        cout << "Costo base por peso: " << var_montoi << endl;
        cout << "Multas por exceso de peso: " << var_multa << endl;
        cout << "Recargo express: " << var_recargof << endl;
        cout << "Descuento corporativo: " << var_descuentof << endl;
        cout << "Monto Final: " << var_montof << endl;
    }

    return 0;
}
