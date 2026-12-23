// [CORREGIDO] archivo mezclado con varias versiones; se rescato el programa completo (suma por filas y columnas)
#include <iostream>

using namespace std;

int main() {
    int var_filas, var_columnas;

    cout << "Ingrese el numero de filas: ";
    cin >> var_filas;
    cout << "Ingrese el numero de columnas: ";
    cin >> var_columnas;

    int var_matriz[50][50];
    int var_suma_col[50] = {0};

    cout << "Ingreso de elementos";
    for (int i = 0; i < var_filas; i++) {
        for (int j = 0; j < var_columnas; j++) {
            cout << "Elemento [" << i << "][" << j << "]: ";
            cin >> var_matriz[i][j];
            var_suma_col[j] += var_matriz[i][j];
        }
    }

    cout << "Matriz y suma por filas" << endl ;
    for (int i = 0; i < var_filas; i++) {
        int var_suma_fila = 0;
        for (int j = 0; j < var_columnas; j++) {
            cout << var_matriz[i][j] << "\t";
            var_suma_fila += var_matriz[i][j];
        }
        cout << "| Suma fila: " << var_suma_fila << endl;
    }

    cout << "Suma de cada columna:\n";	
    for (int j = 0; j < var_columnas; j++) {
        cout << var_suma_col[j] << "\t";
    }
    cout << endl;

    return 0;
}
