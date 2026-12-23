#include <iostream>
using namespace std;

int calcularF(int var_n);

int main()
{
    cout << "SERIE FIBONACCI" << endl;
	calcularF(10);
    cout << "La serie Fibonacci de los primeros 10 numeros es: " << endl;
    
    return 0;
}

int calcularF(int var_n)
{
    int var_a = 0, var_b = 1, var_c;
    for (int i = 1; i <= var_n; i++){
        cout << var_a << " ";
        var_c = var_a + var_b;
        var_a = var_b;
        var_b = var_c;
    }
    return 0;
}