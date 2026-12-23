#include <iostream>
using namespace std;

int var_contador = 0; // numero de particion

void mostrar(int var_datos[], int var_n) {
    cout << "[";
    for (int k = 0; k < var_n; k++) {
        cout << var_datos[k];
        if (k < var_n - 1) cout << ",";
    }
    cout << "]";
}

void intercambiar(int &var_a, int &var_b) {
    int var_aux = var_a;
    var_a = var_b;
    var_b = var_aux;
}

// Particion (Lomuto): el pivote es el ultimo elemento del tramo
int particion(int var_datos[], int var_n, int var_inicio, int var_fin) {
    var_contador++;
    int var_pivote = var_datos[var_fin];
    int i = var_inicio - 1;

    cout << "\nParticion " << var_contador << ": tramo [" << var_inicio << ".." << var_fin
         << "], pivote = " << var_pivote << ", i = " << i << endl;

    for (int j = var_inicio; j < var_fin; j++) {
        cout << "   j = " << j << " : " << var_datos[j] << " <= " << var_pivote << "? ";
        if (var_datos[j] <= var_pivote) {
            i++;
            intercambiar(var_datos[i], var_datos[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }

    int var_p = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << var_p
         << ", intercambio datos[" << var_p << "] <-> datos[" << var_fin << "]" << endl;
    cout << "   " << var_datos[var_p] << " <-> " << var_datos[var_fin] << endl;
    intercambiar(var_datos[var_p], var_datos[var_fin]);

    cout << "   Resultado : ";
    mostrar(var_datos, var_n);
    cout << endl;

    return var_p;
}

void quickSort(int var_datos[], int var_n, int var_inicio, int var_fin) {
    if (var_inicio < var_fin) {
        int var_p = particion(var_datos, var_n, var_inicio, var_fin);
        quickSort(var_datos, var_n, var_inicio, var_p - 1);  // sublista izquierda
        quickSort(var_datos, var_n, var_p + 1, var_fin);     // sublista derecha
    }
}

int main() {
    int var_datos[] = {64, 25, 12, 22, 11};
    int var_n = sizeof(var_datos) / sizeof(var_datos[0]);

    cout << "Arreglo original: ";
    mostrar(var_datos, var_n);
    cout << endl;

    quickSort(var_datos, var_n, 0, var_n - 1);

    cout << "\nArreglo ordenado: ";
    mostrar(var_datos, var_n);
    cout << endl;

    return 0;
}