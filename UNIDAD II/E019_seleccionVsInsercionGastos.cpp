#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Variables globales para contar el trabajo de cada algoritmo
int var_comp_seleccion = 0, var_intc_seleccion = 0;
int var_comp_insercion = 0, var_intc_insercion = 0;

// Función auxiliar para imprimir vectores
void imprimirVector(const vector<int>& var_v) {
    cout << "[ ";
    for (int var_x : var_v) cout << var_x << " ";
    cout << "]";
}

// 1 y 4. ORDENAMIENTO POR SELECCIÓN (Mayor a Menor) + Métricas
vector<int> ordenamientoSeleccion(vector<int> var_gastos) {
    int var_n = var_gastos.size();
    var_comp_seleccion = 0; 
    var_intc_seleccion = 0;

    cout << "\n--- ORDENAMIENTO POR SELECCION ---" << endl;
    for (int i = 0; i < var_n - 1; i++) {
        int var_max_idx = i; // Suponemos que el actual es el máximo
        for (int j = i + 1; j < var_n; j++) {
            var_comp_seleccion++;
            if (var_gastos[j] > var_gastos[var_max_idx]) { // Buscamos el mayor
                var_max_idx = j;
            }
        }
        if (var_max_idx != i) {
            swap(var_gastos[i], var_gastos[var_max_idx]);
            var_intc_seleccion++;
            cout << "  Pasada " << i+1 << ": Intercambio -> ";
            imprimirVector(var_gastos);
            cout << endl;
        } else {
            cout << "  Pasada " << i+1 << ": Sin intercambio -> ";
            imprimirVector(var_gastos);
            cout << endl;
        }
    }
    return var_gastos;
}

// 4. ORDENAMIENTO POR INSERCIÓN (Mayor a Menor) + Métricas (Para comparar)
void ordenamientoInsercion(vector<int> var_gastos) {
    int var_n = var_gastos.size();
    var_comp_insercion = 0; 
    var_intc_insercion = 0;
    
    for (int i = 1; i < var_n; i++) {
        int var_key = var_gastos[i];
        int j = i - 1;
        var_comp_insercion++; // Comparación inicial del while
        while (j >= 0 && var_gastos[j] < var_key) {
            var_gastos[j + 1] = var_gastos[j];
            j--;
            var_intc_insercion++;
            if (j >= 0) var_comp_insercion++; // Siguiente comparación
        }
        var_gastos[j + 1] = var_key;
    }
}

// Función principal para procesar un escenario
void procesarEscenario(vector<int> var_gastos_originales, string var_nombre_escenario) {
    cout << "\n=======================================================" << endl;
    cout << "  ESCENARIO: " << var_nombre_escenario << endl;
    cout << "  Gastos Originales: "; imprimirVector(var_gastos_originales); cout << endl;
    cout << "=======================================================" << endl;

    vector<string> var_dias = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};
    
    // 3. Búsqueda Secuencial del gasto más alto en la lista ORIGINAL
    int var_max_gasto = var_gastos_originales[0];
    int var_pos_max = 0;
    for (int i = 1; i < var_gastos_originales.size(); i++) {
        if (var_gastos_originales[i] > var_max_gasto) {
            var_max_gasto = var_gastos_originales[i];
            var_pos_max = i;
        }
    }
    cout << "-> Busqueda Secuencial: El gasto mas alto fue " << var_max_gasto << " el dia " << var_dias[var_pos_max] << endl;

    // 1. Ordenamiento por Selección
    vector<int> var_gastos_ordenados = ordenamientoSeleccion(var_gastos_originales);
    
    cout << "\nRanking de Gastos (Mayor a Menor): "; imprimirVector(var_gastos_ordenados); cout << endl;

    // 2. Total, Promedio y días por encima del promedio
    double var_total = 0;
    for (int var_g : var_gastos_originales) var_total += var_g;
    double var_promedio = var_total / var_gastos_originales.size();
    
    int var_dias_por_encima = 0;
    for (int var_g : var_gastos_originales) {
        if (var_g > var_promedio) var_dias_por_encima++;
    }

    cout << "\n--- CALCULOS ---" << endl;
    cout << "  Total gastado: S/ " << var_total << endl;
    cout << "  Promedio diario: S/ " << fixed << setprecision(2) << var_promedio << endl;
    cout << "  Dias por encima del promedio: " << var_dias_por_encima << endl;

    // 4. Comparación de métricas
    ordenamientoInsercion(var_gastos_originales); // Solo ejecutamos para obtener sus contadores

    cout << "\n--- COMPARACION DE METRICAS ---" << endl;
    cout << "  SELECCION -> Comparaciones: " << var_comp_seleccion << " | Intercambios: " << var_intc_seleccion << endl;
    cout << "  INSERCION -> Comparaciones: " << var_comp_insercion << " | Intercambios: " << var_intc_insercion << endl;
    if (var_comp_seleccion < var_comp_insercion) cout << "  * Seleccion hizo menos comparaciones en este escenario." << endl;
    else cout << "  * Insercion hizo menos comparaciones en este escenario." << endl;
}

int main() {
    // Escenario Original
    vector<int> var_gastos = {12, 5, 20, 8, 15, 3, 10};
    procesarEscenario(var_gastos, "CASO BASE (Desordenado)");

    // Escenario Extra 1: Ya ordenado (Mayor a menor)
    vector<int> var_gastos_ordenados = {20, 15, 12, 10, 8, 5, 3};
    procesarEscenario(var_gastos_ordenados, "ESCENARIO EXTRA 1 (Ya ordenado)");

    // Escenario Extra 2: Invertido (Menor a mayor)
    vector<int> var_gastos_invertidos = {3, 5, 8, 10, 12, 15, 20};
    procesarEscenario(var_gastos_invertidos, "ESCENARIO EXTRA 2 (Invertido)");

    return 0;
}