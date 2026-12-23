#include <iostream>
using namespace std;

int main() {
    int var_contador = 1;
    int var_suma = 0; 

    while(var_contador <= 10) {
        cout << "Numero: " << var_contador << endl;
        var_suma = var_suma + var_contador; 
        var_contador = var_contador + 1;
    }

    cout << "La suma total es: " << var_suma << endl;

    return 0;
}