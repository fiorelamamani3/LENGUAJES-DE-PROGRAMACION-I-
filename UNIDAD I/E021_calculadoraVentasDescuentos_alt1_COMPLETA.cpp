// Programa: Sistema de Ventas y Descuentos
// Funcion : Solicita el monto de compra y el tipo de cliente (Regular 5%, Miembro 10%, VIP 20%), aplica un 5% adicional si el monto supera 200, y muestra el desglose del descuento y el monto final a pagar.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double var_monto_original;
    int var_tipodecliente;
    double var_descuento_porcentaje = 0.0;
    double var_descuento_adicional = 0.0;
    double var_porcentaje_total = 0.0;
    double var_monto_descuento = 0.0;
    double var_monto_final = 0.0;

    cout << "Sistema de ventas y descuentos" << endl;
    cout << "Ingrese el monto total de la compra S/. ";
    cin >> var_monto_original;

    if (var_monto_original <= 0) {
        cout << "ERROR, el monto debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de cliente" << endl;
    cout << "1: Cliente regular" << endl;
    cout << "2: Cliente miembro" << endl;
    cout << "3: Cliente VIP" << endl;
    cout << "OPCION: ";
    cin >> var_tipodecliente;

    switch (var_tipodecliente) {
        case 1: var_descuento_porcentaje = 0.05; break;
        case 2: var_descuento_porcentaje = 0.10; break;
        case 3: var_descuento_porcentaje = 0.20; break;
        default: cout << "ERROR: Opcion del cliente no valida" << endl; return 1;
    }

    if (var_monto_original > 200.00) var_descuento_adicional = 0.05;

    var_porcentaje_total = var_descuento_porcentaje + var_descuento_adicional;
    var_monto_descuento = var_monto_original * var_porcentaje_total;
    var_monto_final = var_monto_original - var_monto_descuento;

    cout << fixed << setprecision(2);
    cout << "Monto original: S/. " << var_monto_original << endl;
    cout << "Descuento total aplicado: " << (var_porcentaje_total * 100) << "%" << endl;
    cout << "Monto de descuento: S/. " << var_monto_descuento << endl;
    cout << "Monto final a pagar: S/. " << var_monto_final << endl;

    return 0;
}
