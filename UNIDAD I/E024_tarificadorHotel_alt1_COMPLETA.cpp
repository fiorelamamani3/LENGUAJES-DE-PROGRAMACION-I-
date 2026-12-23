// Programa: Tarificador de Reservas de Hotel
// Funcion : Calcula el costo total de una reserva segun noches de estadia, numero de huespedes, plan de alimentacion y tipo de habitacion, aplicando recargo por huespedes adicionales y 12% de descuento por estadias mayores a 5 noches, mostrando un desglose detallado.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int var_noches = 0, var_hues = 0, var_tipohabitacion = 0, var_plan = 0;
    double var_costo_categoria = 0.0, var_descuento = 0.0, var_multahues = 0.0, var_plancom = 0.0;
    double var_total_pagar = 0.0, var_totalfinal = 0.0;

    cout << "TARIFICADOR DE RESERVAS DE HOTEL" << endl;
    cout << "Ingrese el numero de noches de estadia: ";
    cin >> var_noches;

    if (var_noches <= 0) {
        cout << "ERROR, el numero de noches debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Ingrese el numero de huespedes: ";
    cin >> var_hues;

    if (var_hues < 1) {
        cout << "ERROR, el numero de huespedes debe ser al menos 1" << endl;
        return 1;
    }

    cout << "Plan de alimentacion (1 = Solo desayuno, 2 = Pension Completa): " << endl;
    cin >> var_plan;

    if (var_plan != 1 && var_plan != 2) {
        cout << "ERROR: plan de alimentacion no valido" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de habitacion" << endl;
    cout << "1: Habitacion Estandar (S/.50.00 por noche)" << endl;
    cout << "2: Habitacion Doble (S/.80.00 por noche)" << endl;
    cout << "3: Suite Ejecutiva (S/.140.00 por noche)" << endl;
    cout << "OPCION: ";
    cin >> var_tipohabitacion;

    switch (var_tipohabitacion) {
        case 1: var_costo_categoria = 50.00; break;
        case 2: var_costo_categoria = 80.00; break;
        case 3: var_costo_categoria = 140.00; break;
        default: cout << "ERROR: tipo de habitacion no valida" << endl; return 1;
    }

    if (var_tipohabitacion == 1 && var_hues > 1) var_multahues = (var_hues - 1) * 15;
    if (var_tipohabitacion == 2 && var_hues > 2) var_multahues = (var_hues - 2) * 15;
    if (var_tipohabitacion == 3 && var_hues > 3) var_multahues = (var_hues - 3) * 15;

    if (var_plan == 2) var_plancom = 25 * var_hues;

    var_total_pagar = ((var_costo_categoria + var_plancom) + var_multahues) * var_noches;

    if (var_noches > 5) var_descuento = var_total_pagar * 0.12;

    var_totalfinal = var_total_pagar - var_descuento;

    cout << fixed << setprecision(2);
    cout << "--------------- Desglose ---------------" << endl;

    if (var_tipohabitacion == 1) cout << "Tipo de habitacion : Habitacion Estandar " << endl;
    if (var_tipohabitacion == 2) cout << "Tipo de habitacion : Habitacion Doble " << endl;
    if (var_tipohabitacion == 3) cout << "Tipo de habitacion : Suite Ejecutiva " << endl;

    cout << "Subtotal de alojamiento: S/." << var_costo_categoria * var_noches << endl;

    if (var_tipohabitacion == 1 && var_hues > 1) cout << "Recargo por huespedes adicionales: S/." << var_multahues * var_noches << endl;
    if (var_tipohabitacion == 2 && var_hues > 2) cout << "Recargo por huespedes adicionales: S/." << var_multahues * var_noches << endl;
    if (var_tipohabitacion == 3 && var_hues > 3) cout << "Recargo por huespedes adicionales: S/." << var_multahues * var_noches << endl;

    cout << "Costo de alimentacion: S/." << var_plancom * var_noches << endl;

    if (var_noches > 5) {
        cout << "Descuento por estadia larga: S/." << var_descuento << endl;
        cout << "Monto total a pagar: S/." << var_totalfinal << endl;
    } else {
        cout << "Monto total a pagar: S/." << var_total_pagar << endl;
    }

    return 0;
}
