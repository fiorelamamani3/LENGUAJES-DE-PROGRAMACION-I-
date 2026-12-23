#include <iostream>
using namespace std;

int main() {
    int var_contador = 1;
    int var_sumapar = 0; 
    int var_sumaimpar = 0;
    int var_suma = 0;

    while(var_contador <= 10) {
        cout << "Numero: " << var_contador << endl;
        if (var_contador%2 != 0)
		var_sumaimpar = var_sumaimpar + var_contador; 
		if (var_contador%2 == 0)
		var_sumapar = var_sumapar + var_contador;
		var_suma = var_suma + var_contador;
        var_contador = var_contador + 1;
    }

    cout << "La suma total  de los numeros pares es: " << var_sumapar << endl;
    cout << "La suma total  de los numeros impares es: " << var_sumaimpar << endl;
    cout << "La suma total  de los numeros es: " << var_suma << endl;

    return 0;
}