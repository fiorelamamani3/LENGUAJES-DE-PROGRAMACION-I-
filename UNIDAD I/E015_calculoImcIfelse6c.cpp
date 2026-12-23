// Programa: Calculo de IMC (version if/else if directo)
// Funcion : Solicita el peso y la altura, calcula el Indice de Masa Corporal y lo clasifica en 6 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I, II y III) usando if/else if encadenados.
#include <iostream>
using namespace std;

int main() {
    float var_peso, var_altura, var_imc;

    cout << "Ingrese su peso en kilogramos: ";
    cin >> var_peso;
    cout << "Ingrese su altura en metros: ";
    cin >> var_altura;

    if (var_peso <= 0 || var_altura <= 0) {
        cout << "Error: El peso y la altura deben ser mayores a cero." << endl;
    } else {
        var_imc = var_peso / (var_altura * var_altura);
        cout << "Su Indice de Masa Corporal (IMC) es: " << var_imc << endl;

        if (var_imc < 18.5) {
            cout << "Clasificacion: Bajo peso" << endl;
        }
        else if (var_imc >= 18.5 && var_imc <= 24.9) {
            cout << "Clasificacion: Peso normal" << endl;
        }
        else if (var_imc >= 25 && var_imc <= 29.9) {
            cout << "Clasificacion: Sobrepeso" << endl;
        }
        else if (var_imc >= 30 && var_imc <= 34.9) {
            cout << "Clasificacion: Obesidad Grado I" << endl;
        }
        else if (var_imc >= 35 && var_imc <= 39.9) {
            cout << "Clasificacion: Obesidad Grado II" << endl;
        }
        else {
            cout << "Clasificacion: Obesidad Grado III" << endl;
        }
    }

    return 0;
}
