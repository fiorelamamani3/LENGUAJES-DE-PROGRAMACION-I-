#include <iostream>
using namespace std;

// Muestra el arreglo
void imprimirArreglo(int var_arr[], int var_n) {
    for (int i = 0; i < var_n; i++)
        cout << var_arr[i] << " ";
    cout << endl;
}

// Ordenación por inserción con prueba de escritorio
void ordenacionInsercion(int var_arr[], int var_n) {
    int var_total_desplazamientos = 0;

    for (int i = 1; i < var_n; i++) {
        int var_clave = var_arr[i];
        int j = i - 1;
        int var_paso = 1;

        cout << "PASADA " << i << ": i = " << i
             << ", clave = " << var_clave << ", j = " << j << endl;

        // Desplaza los elementos mayores que la clave
        while (j >= 0 && var_arr[j] > var_clave) {
            cout << "  Paso " << var_paso << ": j = " << j << " -> "
                 << var_arr[j] << " > " << var_clave << " (verdadero) -> arr["
                 << j + 1 << "] = arr[" << j << "] -> ";
            var_arr[j + 1] = var_arr[j];
            j--;
            var_paso++;
            var_total_desplazamientos++;
            imprimirArreglo(var_arr, var_n);
        }

        // Motivo por el que terminó el while
        if (j >= 0)
            cout << "  Paso " << var_paso << ": j = " << j << " -> "
                 << var_arr[j] << " > " << var_clave << " (falso) -> sale del while" << endl;
        else
            cout << "  Paso " << var_paso << ": j = -1 -> sale del while" << endl;

        // Inserta la clave en su posición
        var_arr[j + 1] = var_clave;
        cout << "  Insercion: arr[" << j + 1 << "] = " << var_clave << endl;
        cout << "  Resultado: ";
        imprimirArreglo(var_arr, var_n);
        cout << endl;
    }

    cout << "Total de desplazamientos: " << var_total_desplazamientos << endl;
}

int main() {
    int var_datos[] = {64, 25, 12, 22, 11};
    int var_n = sizeof(var_datos) / sizeof(var_datos[0]);

    cout << "Arreglo original: ";
    imprimirArreglo(var_datos, var_n);
    cout << endl;

    ordenacionInsercion(var_datos, var_n);

    cout << "\nArreglo ordenado: ";
    imprimirArreglo(var_datos, var_n);

    return 0;
}