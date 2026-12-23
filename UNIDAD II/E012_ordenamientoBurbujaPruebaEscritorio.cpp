#include <iostream>
using namespace std;

const int const_n = 5;

// Muestra el arreglo con el formato [a, b, c, d, e]
void mostrarArreglo(int var_numeros[], int var_n) {
    cout << "[";
    for (int k = 0; k < var_n; k++) {
        cout << var_numeros[k];
        if (k < var_n - 1) cout << ", ";
    }
    cout << "]";
}

// Intercambia dos elementos del arreglo
void intercambiar(int var_numeros[], int var_a, int var_b) {
    int var_aux = var_numeros[var_a];
    var_numeros[var_a] = var_numeros[var_b];
    var_numeros[var_b] = var_aux;
}

// Ordena el arreglo con el método burbuja (muestra cada paso como en la prueba de escritorio)
void ordenarBurbuja(int var_numeros[], int var_n) {
    for (int i = 0; i < var_n - 1; i++) {
        cout << "\nPasada " << i + 1 << " (cuando i=" << i << ") j varia 0 a " << var_n - 2 - i << endl;

        for (int j = 0; j < var_n - 1 - i; j++) {
            cout << "  j=" << j << ": " << var_numeros[j] << ">" << var_numeros[j + 1] << "? ";

            if (var_numeros[j] > var_numeros[j + 1]) {
                intercambiar(var_numeros, j, j + 1);
                cout << "Si, intercambio <-> ";
                mostrarArreglo(var_numeros, var_n);
                cout << endl;
            } else {
                cout << "No" << endl;
            }
        }

        cout << "  Resultado: ";
        mostrarArreglo(var_numeros, var_n);
        cout << endl;
    }
}

int main() {
    int var_numeros[const_n] = {64, 25, 12, 22, 11};

    cout << "Numeros originales: ";
    mostrarArreglo(var_numeros, const_n);
    cout << endl;

    ordenarBurbuja(var_numeros, const_n);

    cout << "\nResultado final: ";
    mostrarArreglo(var_numeros, const_n);
    cout << endl;

    return 0;
}