#include <iostream>

using namespace std;

int main()
{
    int var_filas, var_columnas;
    float var_suma;

    cout << "Ingrese la cantidad de filas: ";
    cin >> var_filas;
    cout << "Ingrese la cantidad de columnas: ";
    cin >> var_columnas;
    
    int var_matriz[var_filas][var_columnas];

    for (int i = 0; i < var_filas; i++) {
        for (int j = 0; j < var_columnas; j++) {
            cout << "Ingrese el valor para [" << i << "][" << j << "]: ";
            cin >> var_matriz[i][j];                  
            var_suma+= var_matriz[i][j];
        }
    }
    
    cout << endl;
    
    cout << "ARREGLO BIDIMENSIONAL"<<endl;
                      
    cout << endl;
    
    for (int i = 0; i < var_filas; i++) {
        for (int j = 0; j < var_columnas; j++) {
            cout << var_matriz[i][j] << "\t ";
        }
        cout << endl;
    }
    
    cout << "La suma de todos los elementos es: " << var_suma << endl;
}