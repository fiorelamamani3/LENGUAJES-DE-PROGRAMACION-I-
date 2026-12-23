#include <iostream>
using namespace std;

int var_a, var_b;

void calcular(int, int);

int main() {
    cout << "ingrese a: ";
    cin >> var_a;
    cout << "ingrese b: ";
    cin >> var_b;
    
    calcular(var_a, var_b);
    
    return 0;
}

void calcular(int var_a, int var_b){
    cout << "Suma: " << var_a + var_b << endl;
    cout << "Resta: " << var_a - var_b << endl;
    cout << "Multiplicacion: " << var_a * var_b << endl;
    cout << "Division: " << var_a / var_b << endl;
}