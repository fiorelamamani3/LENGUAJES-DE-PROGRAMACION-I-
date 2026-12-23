#include <iostream>
#include <vector>
using namespace std;

// ---------- Utilidades ----------
void mostrar(const vector<int> &var_v) {
    cout << "[";
    for (size_t k = 0; k < var_v.size(); k++) {
        cout << var_v[k];
        if (k + 1 < var_v.size()) cout << ", ";
    }
    cout << "]";
}

void intercambiar(int &var_a, int &var_b) {
    int var_aux = var_a;
    var_a = var_b;
    var_b = var_aux;
}

vector<int> ingresarDatos() {
    int var_n;
    do {
        cout << "Cantidad de valores (minimo 2): ";
        cin >> var_n;
    } while (var_n < 2);
    vector<int> var_v(var_n);
    for (int i = 0; i < var_n; i++) {
        cout << "  Valor [" << i << "]: ";
        cin >> var_v[i];
    }
    return var_v;
}

// ---------- 1. Seleccion ----------
void seleccion(vector<int> var_d) {
    int var_n = var_d.size();
    cout << "\n=== ORDENAMIENTO POR SELECCION ===\n";
    cout << "Arreglo inicial: "; mostrar(var_d); cout << endl;
    for (int i = 0; i < var_n - 1; i++) {
        int var_menor = i;
        cout << "\nPasada " << i + 1 << ": posicion i = " << i
             << ", menor = datos[" << var_menor << "] = " << var_d[var_menor] << endl;
        for (int j = i + 1; j < var_n; j++) {
            cout << "   j = " << j << " : " << var_d[j] << " < " << var_d[var_menor] << "? ";
            if (var_d[j] < var_d[var_menor]) {
                var_menor = j;
                cout << "Si -> nuevo menor en posicion " << var_menor << endl;
            } else {
                cout << "No" << endl;
            }
        }
        if (var_menor != i) {
            cout << "   Intercambio datos[" << i << "] <-> datos[" << var_menor << "]: "
                 << var_d[i] << " <-> " << var_d[var_menor] << endl;
            intercambiar(var_d[i], var_d[var_menor]);
        } else {
            cout << "   El menor ya esta en su posicion, sin intercambio" << endl;
        }
        cout << "   Resultado: "; mostrar(var_d); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(var_d); cout << endl;
}

// ---------- 2. Burbuja ----------
void burbuja(vector<int> var_d) {
    int var_n = var_d.size();
    cout << "\n=== ORDENAMIENTO BURBUJA ===\n";
    cout << "Arreglo inicial: "; mostrar(var_d); cout << endl;
    for (int var_pasada = 1; var_pasada < var_n; var_pasada++) {
        cout << "\nPasada " << var_pasada << ":" << endl;
        bool var_hubo_cambio = false;
        for (int j = 0; j < var_n - var_pasada; j++) {
            cout << "   j = " << j << " : " << var_d[j] << " > " << var_d[j + 1] << "? ";
            if (var_d[j] > var_d[j + 1]) {
                cout << "Si -> intercambio datos[" << j << "] <-> datos[" << j + 1 << "]" << endl;
                intercambiar(var_d[j], var_d[j + 1]);
                var_hubo_cambio = true;
            } else {
                cout << "No" << endl;
            }
        }
        cout << "   Resultado: "; mostrar(var_d); cout << endl;
        if (!var_hubo_cambio) {
            cout << "   No hubo intercambios, el arreglo ya esta ordenado." << endl;
            break;
        }
    }
    cout << "\nArreglo ordenado: "; mostrar(var_d); cout << endl;
}

// ---------- 3. Insercion ----------
void insercion(vector<int> var_d) {
    int var_n = var_d.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION ===\n";
    cout << "Arreglo inicial: "; mostrar(var_d); cout << endl;
    for (int i = 1; i < var_n; i++) {
        int var_clave = var_d[i];
        int j = i - 1;
        cout << "\nPasada " << i << ": clave = datos[" << i << "] = " << var_clave << endl;
        while (j >= 0) {
            cout << "   j = " << j << " : " << var_d[j] << " > " << var_clave << "? ";
            if (var_d[j] > var_clave) {
                cout << "Si -> desplazo " << var_d[j] << " a la posicion " << j + 1 << endl;
                var_d[j + 1] = var_d[j];
                j--;
            } else {
                cout << "No" << endl;
                break;
            }
        }
        var_d[j + 1] = var_clave;
        cout << "   Inserto " << var_clave << " en la posicion " << j + 1 << endl;
        cout << "   Resultado: "; mostrar(var_d); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(var_d); cout << endl;
}

// ---------- 4. Insercion con incremento (Shell) ----------
void insercionIncremento(vector<int> var_d) {
    int var_n = var_d.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION CON INCREMENTO (SHELL) ===\n";
    cout << "Arreglo inicial: "; mostrar(var_d); cout << endl;
    int var_ronda = 0;
    for (int var_inc = var_n / 2; var_inc > 0; var_inc /= 2) {
        var_ronda++;
        cout << "\n--- Ronda " << var_ronda << ": incremento = " << var_inc << " ---" << endl;
        for (int i = var_inc; i < var_n; i++) {
            int var_clave = var_d[i];
            int j = i;
            cout << "  i = " << i << ": clave = " << var_clave << endl;
            while (j >= var_inc) {
                cout << "     comparo datos[" << j - var_inc << "] = " << var_d[j - var_inc]
                     << " > " << var_clave << "? ";
                if (var_d[j - var_inc] > var_clave) {
                    cout << "Si -> desplazo " << var_d[j - var_inc] << " a la posicion " << j << endl;
                    var_d[j] = var_d[j - var_inc];
                    j -= var_inc;
                } else {
                    cout << "No" << endl;
                    break;
                }
            }
            var_d[j] = var_clave;
            cout << "     Inserto " << var_clave << " en la posicion " << j << " -> ";
            mostrar(var_d); cout << endl;
        }
        cout << "  Resultado de la ronda: "; mostrar(var_d); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(var_d); cout << endl;
}

// ---------- 5. Quick sort ----------
int var_contador_particion = 0;

int particion(vector<int> &var_d, int var_inicio, int var_fin) {
    var_contador_particion++;
    int var_pivote = var_d[var_fin];
    int i = var_inicio - 1;
    cout << "\nParticion " << var_contador_particion << ": tramo [" << var_inicio << ".." << var_fin
         << "], pivote = " << var_pivote << ", i = " << i << endl;
    for (int j = var_inicio; j < var_fin; j++) {
        cout << "   j = " << j << " : " << var_d[j] << " <= " << var_pivote << "? ";
        if (var_d[j] <= var_pivote) {
            i++;
            intercambiar(var_d[i], var_d[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }
    int var_p = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << var_p
         << ", intercambio datos[" << var_p << "] <-> datos[" << var_fin << "]" << endl;
    cout << "   " << var_d[var_p] << " <-> " << var_d[var_fin] << endl;
    intercambiar(var_d[var_p], var_d[var_fin]);
    cout << "   Resultado: "; mostrar(var_d); cout << endl;
    return var_p;
}

void quickSort(vector<int> &var_d, int var_inicio, int var_fin) {
    if (var_inicio < var_fin) {
        int var_p = particion(var_d, var_inicio, var_fin);
        quickSort(var_d, var_inicio, var_p - 1);
        quickSort(var_d, var_p + 1, var_fin);
    }
}

void quick(vector<int> var_d) {
    cout << "\n=== ORDENAMIENTO RAPIDO (QUICK SORT) ===\n";
    cout << "Arreglo inicial: "; mostrar(var_d); cout << endl;
    var_contador_particion = 0;
    quickSort(var_d, 0, var_d.size() - 1);
    cout << "\nArreglo ordenado: "; mostrar(var_d); cout << endl;
}

// ---------- Menu ----------
int main() {
    vector<int> var_datos = ingresarDatos();
    int var_op;
    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "Datos actuales: "; mostrar(var_datos); cout << endl;
        cout << "1. Ordenamiento por seleccion\n";
        cout << "2. Ordenamiento burbuja\n";
        cout << "3. Ordenamiento por insercion\n";
        cout << "4. Ordenamiento por insercion con incremento\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "6. Ingresar nuevos valores\n";
        cout << "0. Salir\n";
        cout << "Elija una opcion: ";
        cin >> var_op;
        switch (var_op) {
            case 1: seleccion(var_datos); break;
            case 2: burbuja(var_datos); break;
            case 3: insercion(var_datos); break;
            case 4: insercionIncremento(var_datos); break;
            case 5: quick(var_datos); break;
            case 6: var_datos = ingresarDatos(); break;
            case 0: cout << "Fin del programa." << endl; break;
            default: cout << "Opcion no valida." << endl;
        }
    } while (var_op != 0);
    return 0;
}