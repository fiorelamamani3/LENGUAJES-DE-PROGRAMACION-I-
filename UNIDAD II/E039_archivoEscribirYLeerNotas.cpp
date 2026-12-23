#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    ofstream var_salida("notas.txt");
    if (!var_salida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    var_salida << "Lidia 20" << endl;
    var_salida << "Juan Carlos 19" << endl;
    var_salida << "Leo 16" << endl;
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