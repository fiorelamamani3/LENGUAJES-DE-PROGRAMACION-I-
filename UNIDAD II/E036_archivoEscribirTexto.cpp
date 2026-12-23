#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream var_salida("datos.txt");
    if (!var_salida) {
        cout << "Error";
        return 1;
    }
    var_salida << "Hola mundo" << endl;
    var_salida.close();

    return 0;
}