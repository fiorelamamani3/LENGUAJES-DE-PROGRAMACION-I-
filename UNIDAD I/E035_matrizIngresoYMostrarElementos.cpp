#include <iostream>

using namespace std;

int main() {
    int var_filas, var_columnas;
    
    cout << "Ingrese el numero de filas: ";
    cin >> var_filas;
    cout << "Ingrese el numero de columnas: ";
    cin >> var_columnas;
    
    int var_matriz[50][50];
    
    cout << "Ingrese los elementos" << endl;
    for (int i = 0; i < var_filas; i++) {
        for (int j = 0; j < var_columnas; j++) {
            cout << "A [" << i << "][" << j << "]: ";
            cin >> var_matriz[i][j];
        }
    }
    
    for (int i = 0; i < var_filas; i++) {
        for (int j = 0; j <  var_columnas; j++) {
        
            cout << var_matriz[i][j] << "\t";
        }
        cout << endl; 
    }

    return 0;
}
