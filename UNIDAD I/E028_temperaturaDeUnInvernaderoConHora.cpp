// Programa: Registro de Clientes con bucle for (version con validacion)
// Funcion : Solicita el monto de pago de 8 clientes con validacion de montos positivos, calcula el total acumulado en caja, el promedio de consumo y cuenta cuantos clientes son preferenciales (pago > 100) usando un bucle for con acumulador y contador.
#include <iostream>
using namespace std;

int main() {
    double var_suma = 0, var_temp;
    int var_alerta_alta_temp = 0;

    cout << "TEMPERATURA DE UN INVERNADERO" << endl;
    cout << "Lecturas cada 3 horas (5 registros en total)" << endl;

    for (int i = 1; i <= 5; i++) {
        cout << "Ingrese la temperatura registrada " << i << ": " << endl;
        cin >> var_temp;

        var_suma = var_suma + var_temp;

        if (var_temp > 28) {
            var_alerta_alta_temp += 1;
        }
    }

    double var_prom = var_suma / 8;

    cout << "El promedio de temperatura es: " << var_prom << "C"<< endl;
    cout << "Cantidad total de alertas por calor extremo: " << var_alerta_alta_temp << endl;

    return 0;
}