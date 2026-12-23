#include <iostream>
#include <vector>
#include <algorithm> // Necesario para usar swap()

using namespace std;

// Función para ordenar un vector usando Selection Sort
void selectionSort(vector<int>& var_arr) {
    int var_n = var_arr.size();
    
    for (int i = 0; i < var_n - 1; i++) {
        // Encontrar el índice del elemento mínimo en la porción no ordenada
        int var_min_index = i;
        for (int j = i + 1; j < var_n; j++) {
            if (var_arr[j] < var_arr[var_min_index]) {
                var_min_index = j;
            }
        }
        
        // Intercambiar el elemento mínimo encontrado con el primer elemento de la sección no ordenada
        if (var_min_index != i) {
            swap(var_arr[i], var_arr[var_min_index]);
        }
    }
}

// --- Código para probarlo ---
int main() {
    // Datos del ejemplo
    vector<int> var_numeros = {8, 3, 6, 2, 5};
    
    cout << "Vector original: ";
    for(int var_num : var_numeros) cout << var_num << " ";
    cout << endl;
    
    // Llamamos a la función
    selectionSort(var_numeros);
    
    cout << "Vector ordenado: ";
    for(int var_num : var_numeros) cout << var_num << " ";
    cout << endl;
    
    return 0;
}