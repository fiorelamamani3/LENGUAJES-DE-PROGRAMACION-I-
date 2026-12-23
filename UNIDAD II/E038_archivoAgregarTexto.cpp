#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream var_salida("datoswii.txt", ios::app);
    if (!var_salida) {
        cout << "Error";
        return 1;
    }
    var_salida << "Katerine Angela" << endl;
    var_salida.close();

    return 0;
}