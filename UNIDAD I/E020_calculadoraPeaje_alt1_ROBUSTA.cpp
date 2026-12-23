// Programa: Calculadora de Peaje y Exceso de Carga
// Funcion : Solicita el peso del vehiculo, pase de telepeaje y categoria (auto, autobus, camion), calcula el costo base, aplica 15% de descuento con pase electronico y multa por exceso de peso (camion >= 12 toneladas), mostrando el desglose final.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double var_peso_v;
    int var_categoria;
    double var_costo_categoria = 0.0;
    double var_descuento_telepeaje = 0.0;
    double var_multa_peso = 0.0;
    int var_pase_telepeaje = 0;
    double var_total_pagar = 0.0;

    cout << "CALCULADORA DE PEAJE Y EXCESO DE CARGA" << endl;
    cout << "Ingrese el peso total del vehiculo en toneladas: ";
    cin >> var_peso_v;

    if (var_peso_v <= 0) {
        cout << "ERROR, el peso del vehiculo debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Cuenta con pase electronico de telepeaje (1 = Si, 0 = No): " << endl;
    cin >> var_pase_telepeaje;

    cout << "Seleccione la categoria del vehiculo" << endl;
    cout << "1: Auto / camioneta ($3.00)" << endl;
    cout << "2: Autobus ($6.00)" << endl;
    cout << "3: Camion de carga ($10.00)" << endl;
    cout << "OPCION: ";
    cin >> var_categoria;

    switch (var_categoria) {
        case 1: var_costo_categoria = 3.00; break;
        case 2: var_costo_categoria = 6.00; break;
        case 3: var_costo_categoria = 10.00; break;
        default: cout << "ERROR: Opcion de categoria no valida" << endl; return 1;
    }

    if (var_categoria == 3 && var_peso_v >= 12) {
        var_multa_peso = (var_peso_v - 12) * 2.5;
    }

    if (var_pase_telepeaje == 1) {
        var_descuento_telepeaje = var_costo_categoria * 0.15;
    }

    var_total_pagar = (var_costo_categoria - var_descuento_telepeaje) + var_multa_peso;

    cout << fixed << setprecision(2);
    cout << "--------------- Desglose ---------------" << endl;
    cout << "Costo base de la categoria: $" << var_costo_categoria << endl;
    cout << "Descuento aplicado por pase de Telepeaje: $" << var_descuento_telepeaje << endl;
    cout << "Penalizacion por exceso de peso: $" << var_multa_peso << endl;
    cout << "Monto final a pagar: $" << var_total_pagar << endl;

    return 0;
}
