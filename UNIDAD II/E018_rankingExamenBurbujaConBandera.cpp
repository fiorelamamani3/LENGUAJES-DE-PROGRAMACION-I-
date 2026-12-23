#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Función auxiliar para imprimir el arreglo de forma bonita
string vectorToString(const vector<int>& var_v) {
    string var_s = "[ ";
    for (size_t i = 0; i < var_v.size(); ++i) {
        var_s += to_string(var_v[i]);
        if (i < var_v.size() - 1) var_s += ", ";
    }
    var_s += " ]";
    return var_s;
}

// Función que ejecuta el método de la burbuja con bandera y muestra la tabla
void ejecutarBurbuja(vector<int> var_notas, string var_nombre_escenario) {
    int var_n = var_notas.size();
    bool var_hubo_cambio;
    int var_comparaciones_totales = 0;
    int var_intercambios_totales = 0;
    int var_pasadas = 0;

    cout << "\n================================================================" << endl;
    cout << "  ESCENARIO: " << var_nombre_escenario << endl;
    cout << "  Arreglo Inicial: " << vectorToString(var_notas) << endl;
    cout << "================================================================" << endl;

    for (int i = 0; i < var_n - 1; i++) {
        var_hubo_cambio = false;
        var_pasadas++;
        
        // Imprimir cabecera de la pasada
        cout << "\n--- PASADA " << var_pasadas << " (i = " << i << ") ---" << endl;
        cout << "| J | Comparacion | ¿Cambio? | Arreglo Resultante                 | Interc. Acum. |" << endl;
        cout << "|---|-------------|----------|------------------------------------|---------------|" << endl;

        for (int j = 0; j < var_n - 1 - i; j++) {
            var_comparaciones_totales++;
            bool var_cambio_en_esta_comparacion = false;
            string var_texto_comparacion = to_string(var_notas[j]) + " vs " + to_string(var_notas[j+1]);
            
            // Condición: Ordenar de MAYOR a MENOR
            if (var_notas[j] < var_notas[j + 1]) {
                // Intercambio
                int var_temp = var_notas[j];
                var_notas[j] = var_notas[j + 1];
                var_notas[j + 1] = var_temp;
                var_hubo_cambio = true;
                var_cambio_en_esta_comparacion = true;
                var_intercambios_totales++;
            }

            // Imprimir fila de la tabla
            cout << "| " << j << " | " << setw(11) << left << var_texto_comparacion 
                 << " | " << (var_cambio_en_esta_comparacion ? "   SI   " : "   NO   ") 
                 << " | " << setw(34) << left << vectorToString(var_notas) 
                 << " | " << setw(13) << left << var_intercambios_totales << " |" << endl;
        }

        cout << "-------------------------------------------------------------------------------------------------" << endl;
        cout << "  Fin de Pasada " << var_pasadas << ". Arreglo: " << vectorToString(var_notas) << endl;

        // Verificación de la bandera
        if (!var_hubo_cambio) {
            cout << "  [!] BANDERA: No hubo cambios en esta pasada. El arreglo ya esta ordenado." << endl;
            cout << "  [!] El algoritmo se DETIENE aqui para ahorrar trabajo." << endl;
            break;
        } else {
            cout << "  [>] BANDERA: Hubo cambios. Continuamos a la siguiente pasada." << endl;
        }
    }

    // --- CÁLCULOS FINALES ---
    double var_suma = 0;
    int var_aprobados = 0;
    for (int var_nota : var_notas) {
        var_suma += var_nota;
        if (var_nota >= 11) var_aprobados++;
    }
    double var_promedio = var_suma / var_n;

    // --- MOSTRAR RESULTADOS ---
    cout << "\n================= RESULTADOS DEL RANKING =================" << endl;
    cout << " Ranking Final (Mayor a Menor): " << vectorToString(var_notas) << endl;
    cout << " Promedio del salon: " << fixed << setprecision(2) << var_promedio << endl;
    cout << " Cantidad de aprobados (>= 11): " << var_aprobados << endl;
    cout << "\n================= METRICAS DE TRABAJO ====================" << endl;
    cout << " Comparaciones totales: " << var_comparaciones_totales << endl;
    cout << " Intercambios totales : " << var_intercambios_totales << endl;
    cout << " Pasadas realizadas   : " << var_pasadas << endl;
    cout << "==========================================================\n" << endl;
}

int main() {
    // ESCENARIO 1: Caso Base (Desordenado)
    vector<int> var_notas_base = {12, 17, 9, 15, 20, 11, 14, 8};
    ejecutarBurbuja(var_notas_base, "CASO BASE (Desordenado)");

    // ESCENARIO 2: Mejor Caso (Ya ordenado de mayor a menor)
    vector<int> var_notas_mejor_caso = {20, 17, 15, 14, 12, 11, 9, 8};
    ejecutarBurbuja(var_notas_mejor_caso, "MEJOR CASO (Ya ordenado)");

    // ESCENARIO 3: Peor Caso (Ordenado al revés: de menor a mayor)
    vector<int> var_notas_peor_caso = {8, 9, 11, 12, 14, 15, 17, 20};
    ejecutarBurbuja(var_notas_peor_caso, "PEOR CASO (Al revés)");

    return 0;
}