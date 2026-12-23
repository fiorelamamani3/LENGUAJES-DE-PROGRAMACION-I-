// [CORREGIDO] habia una 't' suelta despues de la ultima llave (no compilaba)
#include <iostream>
using namespace std;

// Muestra el arreglo en pantalla
void mostrarArreglo(int var_arr[], int var_n) {
    for (int i = 0; i < var_n; i++) {
        cout << var_arr[i] << " ";
    }
    cout << endl;
}

// Ordena el arreglo con el método Shell (inserción con incremento)
void ordenacionShell(int var_arr[], int var_n) {
    int var_paso = 1;

    for (int var_gap = var_n / 2; var_gap > 0; var_gap /= 2) {
        cout << "\n--- Incremento (gap) = " << var_gap << " ---" << endl;

        for (int i = var_gap; i < var_n; i++) {
            int var_temp = var_arr[i];
            int j = i;

            while (j >= var_gap && var_arr[j - var_gap] > var_temp) {
                var_arr[j] = var_arr[j - var_gap];   // desplaza
                j -= var_gap;
            }
            var_arr[j] = var_temp;               // inserta

            cout << "Paso " << var_paso++ << " (i = " << i << "): ";
            mostrarArreglo(var_arr, var_n);
        }
    }
}

int main() {
    int var_arr[] = {64, 25, 12, 22, 11};
    int var_n = sizeof(var_arr) / sizeof(var_arr[0]);

    cout << "Arreglo original: ";
    mostrarArreglo(var_arr, var_n);

    ordenacionShell(var_arr, var_n);

    cout << "\nArreglo ordenado: ";
    mostrarArreglo(var_arr, var_n);

    return 0;
}
