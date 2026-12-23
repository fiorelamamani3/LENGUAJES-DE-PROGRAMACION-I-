// Programa: Clasificador de Glucosa en Sangre (version por tipo de medicion)
// Funcion : Solicita el tipo de medicion (ayunas, aleatoria o postprandial) y el nivel de glucosa, y lo clasifica con rangos distintos para cada tipo usando switch externo e if/else if internos, mostrando el resultado al final.
#include <iostream>
#include <string>
using namespace std;

int main() {
    double var_glucosa;
    int var_opcion;
    string var_tipo_texto, var_resultado;

    cout << "=== Clasificador de Glucosa en Sangre ===\n\n";
    cout << "Tipo de medicion:\n";
    cout << "1. En ayunas\n";
    cout << "2. Aleatoria\n";
    cout << "3. Postprandial (2h despues de comer)\n";
    cout << "Seleccione una opcion: ";
    cin >> var_opcion;

    cout << "Ingrese el valor de glucosa (mg/dL): ";
    cin >> var_glucosa;

    switch (var_opcion) {
        case 1:
            var_tipo_texto = "Ayunas";
            if (var_glucosa < 70) var_resultado = "Hipoglucemia";
            else if (var_glucosa <= 99) var_resultado = "Normal";
            else if (var_glucosa >= 100 && var_glucosa <= 125) var_resultado = "Prediabetes (glucosa en ayunas alterada)";
            else var_resultado = "Diabetes";
            break;

        case 2:
            var_tipo_texto = "Aleatoria";
            if (var_glucosa < 70) var_resultado = "Hipoglucemia";
            else if (var_glucosa <= 139) var_resultado = "Normal";
            else if (var_glucosa >= 140 && var_glucosa <= 199) var_resultado = "Riesgo elevado / posible prediabetes";
            else var_resultado = "Diabetes (requiere confirmacion)";
            break;

        case 3:
            var_tipo_texto = "Postprandial";
            if (var_glucosa < 70) var_resultado = "Hipoglucemia";
            else if (var_glucosa <= 139) var_resultado = "Normal";
            else if (var_glucosa >= 140 && var_glucosa <= 199) var_resultado = "Prediabetes (intolerancia a la glucosa)";
            else var_resultado = "Diabetes";
            break;

        default:
            cout << "Opcion invalida.\n";
            return 1;
    }

    cout << "\n--- Resultado ---\n";
    cout << "Tipo de medicion: " << var_tipo_texto << "\n";
    cout << "Glucosa: " << var_glucosa << " mg/dL\n";
    cout << "Clasificacion: " << var_resultado << "\n";
    cout << "\nNota: Rangos de referencia generales, no sustituyen diagnostico medico.\n";

    return 0;
}
