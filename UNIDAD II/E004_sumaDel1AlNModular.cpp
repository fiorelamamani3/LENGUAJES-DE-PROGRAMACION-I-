#include <iostream>
using namespace std;

int calcularSuma(int var_n);

int main() {
    int var_total = calcularSuma(10);
    cout << "La suma total del 1 al 10 es : " << var_total << endl;

    return 0;
}

int calcularSuma(int var_n) {
    int var_suma = 0, i;
    for (int i = 1; i <= var_n; i++){
    	cout << i <<endl;
        var_suma += i;
	}
    return var_suma;
}