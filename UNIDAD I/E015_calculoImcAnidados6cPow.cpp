// Programa: Calculo de IMC (version con if/else anidados y pow)
// Funcion : Solicita el peso y la estatura, calcula el IMC usando pow, y lo clasifica en 6 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I, II y III) mediante if/else anidados en cascada.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float var_peso, var_estatura, const_imc;

    cout << "Ingrese su peso (kg): ";
    cin >> var_peso;
    cout << "Ingrese su estatura (m): ";
    cin >> var_estatura;

    if (var_peso <= 0 || var_estatura <= 0) {
        cout << "\nLos datos no pueden tomar valores negativos o cero\n";
    }
    else {
        const_imc = var_peso / pow(var_estatura, 2);

        if (const_imc < 18.5) {
            cout << "\nEl sujeto pertenece a la categoria de bajo peso\n";
        }
        else {
            if (const_imc >= 18.5 && const_imc <= 24.9) {
                cout << "\nEl sujeto pertenece a la categoria de peso normal\n";
            }
            else {
                if (const_imc >= 25.0 && const_imc <= 29.9) {
                    cout << "\nEl sujeto pertenece a la categoria de sobrepeso\n";
                }
                else {
                    if (const_imc >= 30.0 && const_imc <= 34.9) {
                        cout << "\nEl sujeto pertenece a la categoria de Obesidad grado I\n";
                    }
                    else {
                        if (const_imc >= 35.0 && const_imc <= 39.9) {
                            cout << "\nEl sujeto pertenece a la categoria de Obesidad grado II\n";
                        }
                        else {
                            cout << "\nEl sujeto pertenece a la categoria de Obesidad grado III\n";
                        }
                    }
                }
            }
        }
    }

    return 0;
}
