// Programa: Operaciones Basicas
// Funcion : Solicita dos numeros y realiza las cuatro operaciones basicas (suma, resta, multiplicacion y division), validando que no se divida entre cero.
#include <iostream>
using namespace std;

int main() {
    float var_num1, var_num2, var_suma, var_resta, var_multiplicacion, var_division;

    cout << "Sistema de operaciones basicas" << endl;
    cout << "Ingresa el primer numero: ";
    cin >> var_num1;
    cout << "Ingresa el segundo numero: ";
    cin >> var_num2;

    var_suma = var_num1 + var_num2;
    var_resta = var_num1 - var_num2;
    var_multiplicacion = var_num1 * var_num2;

    cout << "\nEl resultado de la suma es: " << var_suma << endl;
    cout << "El resultado de la resta es: " << var_resta << endl;
    cout << "El resultado de la multiplicacion es: " << var_multiplicacion << endl;

    if (var_num2 != 0) {
        var_division = var_num1 / var_num2;
        cout << "El resultado de la division es: " << var_division << endl;
    } else {
        cout << "El resultado de la division es: No se puede dividir entre cero" << endl;
    }

    return 0;
}
