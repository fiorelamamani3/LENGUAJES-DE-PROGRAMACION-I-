#include <iostream>
#include <vector>

using namespace std;

void leerArreglo(int var_arreglo[], int var_n) {
    cout << "Ingreso de valores: " << endl;
    for (int i = 0; i < var_n; i++) {
        cout << "Elemento [" << i+1 << "]: ";
        cin >> var_arreglo[i];
    }
}
 
void mostrarArreglo(int var_arreglo[], int var_n) {
    cout << "Arreglo : " << endl;
    cout << "[ ";
    for (int i = 0; i < var_n; i++) {
        cout << var_arreglo[i] << " ";
    }
    cout << "]" << endl;
}

int busquedaSecuencial(int var_arreglo[], int var_n, int var_valor, int& var_iteracion) {
    int var_indice = -1;
    var_iteracion = 0;
    for (int i = 0; i < var_n; i++) {
        var_iteracion++;
        if (var_arreglo[i] == var_valor) {
            var_indice = i;
            break;
        }
    }
    return var_indice;
}

void mostrarResultado(int var_arreglo[], int var_valor, int var_indice, int var_iteracion) {
    if (var_indice != -1) {
        cout << "Valor buscado: " << var_valor << endl;
        cout << "Indice: " << var_indice << endl;
        cout << "Iteracion: " << var_iteracion << endl;
        cout << "Contenido:  arreglo[" << var_indice << "] = " << var_arreglo[var_indice] << endl;
    } else {
        cout << "El valor " << var_valor << " NO se encontro en el arreglo" << endl;
    }
}

int main() {
    int var_n, var_valor, var_iteracion;
    int var_arreglo[100];

    cout << "Ingrese la cantidad de elementos del arreglo: ";
    cin >> var_n;

    leerArreglo(var_arreglo, var_n);
    mostrarArreglo(var_arreglo, var_n);

    cout << "Que valor desea buscar? ";
    cin >> var_valor;

    int var_indice = busquedaSecuencial(var_arreglo, var_n, var_valor, var_iteracion);
    mostrarResultado(var_arreglo, var_valor, var_indice, var_iteracion);

    return 0;
}