#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ifstream var_entrada("datos.txt");
    string var_linea;
    if (!var_entrada) {
        cout << "Error";
        return 1;
    }
    while (getline(var_entrada, var_linea)) {
        cout << var_linea << endl;
    }
    var_entrada.close();

    return 0;
}