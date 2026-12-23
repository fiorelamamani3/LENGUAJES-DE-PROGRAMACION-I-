#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    int var_cantidad;
    cout << "Cuantos nombres deseas ingresar?: ";
    cin >> var_cantidad;
    cin.ignore(); 

    ofstream var_salida("notas.txt");
    if (!var_salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    string var_nombre;
    for (int i = 1; i <= var_cantidad; i++) {
        cout << "Nombre " << i << ": ";
        getline(cin, var_nombre);
        var_salida << var_nombre << endl;
    }
    var_salida.close();

    ifstream var_entrada("notas.txt");
    if (!var_entrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string var_linea;
    int var_num_lin = 1;
    
    while (getline(var_entrada, var_linea)) {
        cout << "Linea " << var_num_lin << ": " << var_linea << endl;
        var_num_lin++;
    }
    var_entrada.close();

    return 0;
}