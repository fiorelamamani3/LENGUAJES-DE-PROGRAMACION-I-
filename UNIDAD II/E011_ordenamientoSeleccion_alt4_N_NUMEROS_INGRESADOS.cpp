#include <iostream>

using namespace std;

int main() {
    int var_n;
	int var_arr[100];
    cout << "Cuantos numeros quieres ordenar:  ";
    cin >> var_n;

    cout << "Ingresa los numeros:\n";
    for (int i = 0; i < var_n; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> var_arr[i];
    }
    for (int i = 0; i < var_n - 1; i++) {
        int var_pos_menor = i;

        for (int j = i + 1; j < var_n; j++) {
            if (var_arr[j] < var_arr[var_pos_menor]) {
                var_pos_menor = j;
            }
        }

        if (var_pos_menor != i) {
            int var_aux = var_arr[i];
            var_arr[i] = var_arr[var_pos_menor];
            var_arr[var_pos_menor] = var_aux;
        }
    }
    cout << "\nEl arreglo ordenado es: ";
    for (int i = 0; i < var_n; i++) {
        cout << var_arr[i] << " ";
    }
    return 0;
}