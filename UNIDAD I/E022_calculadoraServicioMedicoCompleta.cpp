// Programa: Calculadora de Triaje y Costos de Consulta Medica (version completa)
// Funcion : Calcula el costo de una consulta segun el servicio (Medicina General, Pediatria, Cardiologia, Traumatologia), aplica 25% de descuento a mayores de 65 anios y 20% de recargo en horario nocturno, advirtiendo si un adulto intenta atenderse en Pediatria.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int var_edad, var_tipo_servicio, var_horario_nocturno = 0;
    double var_costo_servicio = 0.0;
    double var_descuento_adulto_mayor = 0.0;
    double var_recargo_nocturno = 0.0;
    double var_total_pagar = 0.0;

    cout << "CALCULADORA DE TRIAJE Y COSTOS DE CONSULTA MEDICA" << endl;
    cout << "Ingrese su edad: ";
    cin >> var_edad;

    cout << "Es horario de emergencia nocturna? (1 = Si, 0 = No): " << endl;
    cin >> var_horario_nocturno;

    if (var_edad <= 0) {
        cout << "ERROR, la edad debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de servicio" << endl;
    cout << "1: Medicina General ($30.00)" << endl;
    cout << "2: Pediatria ($45.00)" << endl;
    cout << "3: Cardiologia ($70.00)" << endl;
    cout << "4: Traumatologia ($60.00)" << endl;
    cout << "OPCION: ";
    cin >> var_tipo_servicio;

    switch (var_tipo_servicio) {
        case 1: var_costo_servicio = 30.00; break;
        case 2: var_costo_servicio = 45.00; break;
        case 3: var_costo_servicio = 70.00; break;
        case 4: var_costo_servicio = 60.00; break;
        default: cout << "ERROR: Opcion del servicio no valida" << endl; return 1;
    }

    if (var_tipo_servicio == 2 && var_edad >= 18) {
        cout << "El paciente tiene 18 anos o mas, debe ser atendido en Medicina General." << endl;
    }

    if (var_edad >= 65) var_descuento_adulto_mayor = var_costo_servicio * 0.25;
    if (var_horario_nocturno == 1) var_recargo_nocturno = var_costo_servicio * 0.20;

    var_total_pagar = (var_costo_servicio - var_descuento_adulto_mayor) + var_recargo_nocturno;

    cout << fixed << setprecision(2);
    cout << "Costo del servicio: $" << var_costo_servicio << endl;
    cout << "Descuento aplicado: $" << var_descuento_adulto_mayor << endl;
    cout << "Recargo nocturno: $" << var_recargo_nocturno << endl;
    cout << "Monto final a pagar: $" << var_total_pagar << endl;

    return 0;
}
