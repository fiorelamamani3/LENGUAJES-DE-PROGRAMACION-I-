// Programa: Registro de Clientes con bucle for (version con validacion)
// Funcion : Solicita el monto de pago de 8 clientes con validacion de montos positivos, calcula el total acumulado en caja, el promedio de consumo y cuenta cuantos clientes son preferenciales (pago > 100) usando un bucle for con acumulador y contador.
#include <iostream>
using namespace std;

int main() {
    double var_suma = 0, var_pago;
    int var_clientes_preferenciales = 0;

    cout << "REGISTRO DE CLIENTES" << endl;

    for (int i = 1; i <= 8; i++) {
        cout << "Ingrese el monto de pago " << i << ": " << endl;
        cin >> var_pago;

        var_suma = var_suma + var_pago;

        if (var_pago > 100) {
            var_clientes_preferenciales += 1;
        }
    }

    double var_prom = var_suma / 8;

    cout << "Total acumulado en caja: S/." << var_suma << endl;
    cout << "El promedio de consumo es: S/." << var_prom << endl;
    cout << "Cantidad total de clientes preferenciales: " << var_clientes_preferenciales << endl;

    return 0;
}