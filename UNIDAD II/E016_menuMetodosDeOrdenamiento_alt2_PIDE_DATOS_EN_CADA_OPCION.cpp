#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

void mostrar(vector<int> var_a) {
    cout << "[ ";
    for (int var_x : var_a) cout << var_x << " ";
    cout << "]\n";
}

void seleccion(vector<int>& var_a) {
    int var_n = var_a.size();

    for (int i = 0; i < var_n - 1; i++) {
        int var_m = i;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = i + 1; j < var_n; j++) {
            cout << var_a[j] << " < " << var_a[var_m] << "? ";
            if (var_a[j] < var_a[var_m]) {
                var_m = j;
                cout << "Si, nuevo menor\n";
            } else cout << "No\n";
        }

        if (var_m != i) {
            cout << "Intercambio datos[" << i << "] con datos[" << var_m << "]\n";
            swap(var_a[i], var_a[var_m]);
        }

        mostrar(var_a);
    }
}

void burbuja(vector<int>& var_a) {
    int var_n = var_a.size();

    for (int i = 0; i < var_n - 1; i++) {
        bool var_cambio = false;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = 0; j < var_n - 1 - i; j++) {
            cout << var_a[j] << " > " << var_a[j + 1] << "? ";

            if (var_a[j] > var_a[j + 1]) {
                swap(var_a[j], var_a[j + 1]);
                var_cambio = true;
                cout << "Si, intercambio\n";
            } else cout << "No\n";

            mostrar(var_a);
        }

        if (!var_cambio) break;
    }
}

void insercion(vector<int>& var_a) {
    for (int i = 1; i < (int)var_a.size(); i++) {
        int var_temp = var_a[i], j = i;

        cout << "\nPasada " << i << " (temp = " << var_temp << ")\n";

        while (j > 0 && var_a[j - 1] > var_temp) {
            cout << var_a[j - 1] << " > " << var_temp << ", desplaza\n";
            var_a[j] = var_a[j - 1];
            j--;
            mostrar(var_a);
        }

        var_a[j] = var_temp;
        cout << "Inserta en posicion " << j << ": ";
        mostrar(var_a);
    }
}

void shell(vector<int>& var_a) {
    int var_n = var_a.size();

    for (int var_gap = var_n / 2; var_gap > 0; var_gap /= 2) {
        cout << "\nIncremento = " << var_gap << endl;

        for (int i = var_gap; i < var_n; i++) {
            int var_temp = var_a[i], j = i;

            cout << "\ni = " << i << " (temp = " << var_temp << ")\n";

            while (j >= var_gap && var_a[j - var_gap] > var_temp) {
                cout << var_a[j - var_gap] << " > " << var_temp << ", desplaza\n";
                var_a[j] = var_a[j - var_gap];
                j -= var_gap;
                mostrar(var_a);
            }

            var_a[j] = var_temp;
            cout << "Inserta en posicion " << j << ": ";
            mostrar(var_a);
        }
    }
}

int particion(vector<int>& var_a, int var_inicio, int var_fin) {
    int var_pivote = var_a[var_fin], i = var_inicio - 1;

    cout << "\nTramo [" << var_inicio << ".." << var_fin
         << "], pivote = " << var_pivote << ", i = " << i << endl;

    for (int j = var_inicio; j < var_fin; j++) {
        cout << "j = " << j << ": " << var_a[j]
             << " <= " << var_pivote << "? ";

        if (var_a[j] <= var_pivote) {
            i++;
            if (i != j) {
                swap(var_a[i], var_a[j]);
                cout << "Si, intercambio\n";
            } else cout << "Si, sin intercambio\n";
        } else cout << "No\n";

        mostrar(var_a);
    }

    int var_p = i + 1;
    cout << "P = i + 1 = " << var_p << endl;

    swap(var_a[var_p], var_a[var_fin]);

    cout << "Pivote en posicion definitiva: ";
    mostrar(var_a);

    return var_p;
}

void quickSort(vector<int>& var_a, int var_inicio, int var_fin) {
    if (var_inicio < var_fin) {
        int var_p = particion(var_a, var_inicio, var_fin);
        quickSort(var_a, var_inicio, var_p - 1);
        quickSort(var_a, var_p + 1, var_fin);
    }
}

int main() {
    int var_op, var_n;

    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "1. Por seleccion\n";
        cout << "2. Burbuja\n";
        cout << "3. Por insercion\n";
        cout << "4. Por insercion con incremento (Shell)\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "0. Salir\n";
        cout << "==========================================\n";
        cout << "Elija el metodo: ";
        cin >> var_op;

        if (var_op == 0) {
            cout << "\nPrograma finalizado.\n";
            break;
        }

        if (var_op < 1 || var_op > 5) {
            cout << "\nOpcion incorrecta.\n";
            continue;
        }

        cout << "\nIngrese la cantidad de elementos: ";
        cin >> var_n;

        if (var_n <= 0) {
            cout << "Cantidad no valida.\n";
            continue;
        }

        vector<int> var_a(var_n);

        cout << "\nIngrese los datos del arreglo:\n";

        for (int i = 0; i < var_n; i++) {
            cout << "datos[" << i << "] = ";
            cin >> var_a[i];
        }

        cout << "\nArreglo inicial: ";
        mostrar(var_a);

        cout << "\nPRUEBA DE ESCRITORIO\n";

        switch (var_op) {
            case 1: seleccion(var_a); break;
            case 2: burbuja(var_a); break;
            case 3: insercion(var_a); break;
            case 4: shell(var_a); break;
            case 5: quickSort(var_a, 0, var_n - 1); break;
        }

        cout << "\n========== RESULTADO FINAL ==========\n";
        mostrar(var_a);

    } while (true);

    return 0;
}
