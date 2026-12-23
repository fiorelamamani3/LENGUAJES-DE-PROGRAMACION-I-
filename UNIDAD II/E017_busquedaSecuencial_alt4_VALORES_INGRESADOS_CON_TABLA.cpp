#include <iostream>

using namespace std;
int main() {
    int var_n, var_buscar;
    int var_arreglo[100]; 
    cout << "Ingrese la cantidad de numeros a ingresar: ";
    cin >> var_n;
    cout << "Ingrese los " << var_n << " numeros:" << endl;
    for (int i = 0; i < var_n; i++) {
        cout << "Numero [" << i<< "]: ";
        cin >> var_arreglo[i];
    }
    cout << "\nIngrese el numero que va a buscar: ";
    cin >> var_buscar;
    cout << "Arreglo ingresado: [";
    for (int i = 0; i < var_n; i++) {
        cout << var_arreglo[i];
        if (i < var_n - 1)
            cout << ", ";
    }
    cout << "]" << endl;
    cout << "Buscar: " << var_buscar << endl << endl;
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int var_encontrado = 0;
    for (int i = 0; i < var_n; i++) {
        int var_iteracion = i + 1;
        if (var_arreglo[i] == var_buscar) {
            cout << var_iteracion << "\t\t " << i << "\t " << var_arreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << var_iteracion << endl;
            cout << "contenido: " << var_arreglo[i] << endl;
            var_encontrado = 1;
            break;
        } else 
            cout << var_iteracion << "\t\t " << i << "\t " << var_arreglo[i] << "\t\t No" << endl;
    }
    if (var_encontrado == 0)
        cout << endl << "El numero " << var_buscar << " no se encuentra en el arreglo." << endl;
    return 0;
}