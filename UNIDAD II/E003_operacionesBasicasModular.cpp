#include <iostream>
using namespace std;

// Variables globales
int var_a, var_b;

// Prototipos de funciones
void sumar(int, int);
void restar(int, int);
void multiplicar(int, int);
void dividir(int, int);

int main(){
    cout << "Ingrese el numero a : ";
    cin >> var_a;
    
    cout << "Ingrese el numero b : ";
    cin >> var_b;

    sumar(var_a, var_b);
    restar(var_a, var_b);
    multiplicar(var_a, var_b);
    dividir(var_a, var_b);

    return 0;
}

void sumar(int var_a, int var_b){
    cout << "Suma: " << var_a + var_b << endl;
}

void restar(int var_a, int var_b){
    cout << "Resta: " << var_a - var_b << endl;
}

void multiplicar(int var_a, int var_b){
    cout << "Multiplicacion: " << var_a * var_b << endl;
}

void dividir(int var_a, int var_b){
    if (var_b == 0)
        cout << "Division:       Error: no se puede dividir entre cero." << endl;
    else
        cout << "Division:       " << (float)var_a / var_b << endl;
}