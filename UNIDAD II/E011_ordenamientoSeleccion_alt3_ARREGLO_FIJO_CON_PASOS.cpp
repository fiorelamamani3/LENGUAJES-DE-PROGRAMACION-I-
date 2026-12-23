#include <iostream>

using namespace std;

int main() {
    int var_arr[] = {8, 3, 6, 2, 5};
    int var_n = sizeof(var_arr) / sizeof(var_arr[0]);

    cout << "ORDENAMIENTO POR SELECCION (SELECTION SORT) " << endl;
    cout << "Arreglo original: ";
    for (int i = 0; i < var_n; i++) {
        cout << var_arr[i] << " ";
    }

    for (int i = 0; i < var_n - 1; i++) {
        int var_min_index = i;
        for (int j = i + 1; j < var_n; j++) {
            if (var_arr[j] < var_arr[var_min_index]) {
                var_min_index = j;
            }
        }

        if (var_min_index != i) {
            int var_aux = var_arr[i];
            var_arr[i] = var_arr[var_min_index];
            var_arr[var_min_index] = var_aux;
        }

        cout << "\nPaso " << (i + 1) << ": ";
        for (int k = 0; k < var_n; k++) {
            cout << var_arr[k] << " ";
        }
        cout << endl;
    }

    cout << "Arreglo ordenado: ";
    for (int i = 0; i < var_n; i++) {
        cout << var_arr[i] << " ";
    }
    cout << endl;

    return 0;
}